"""Bounded research delivery, all-attempt accounting and compute-only planning.

This module never executes archive code, extracts files, submits a research job,
touches a paper account, or treats portfolio returns as stock-level evidence.
"""

from __future__ import annotations

import csv
from dataclasses import dataclass
from datetime import datetime
import hashlib
import io
import json
import math
import os
from pathlib import Path, PurePosixPath
import re
import stat
import subprocess
from typing import Any
import zipfile

CARD_FIELDS = (
    "mechanism",
    "who_loses",
    "falsifiable_prediction",
    "required_fields",
    "test_protocol",
    "prior_evidence",
    "expressibility",
    "data_need_ids",
    "adaptation_diff",
)
ATTEMPT_STATES = {"success", "failed", "not_evaluated"}
LOCAL_EVIDENCE_KINDS = {
    "stock_panel_factor_validation",
    "bounded_local_factor_validation",
}
SHA = re.compile(r"^[0-9a-f]{64}$")
PUBLIC_PILOT_METHODS = ("Mom12m", "STreversal", "generic_monthly_realized_volatility")
# One evidence-bound `continue` direction spends this fixed pilot quota; the
# archive/data_build directions spend zero. The budget accepted by
# plan_verified_public_pilot must equal that deterministic default, so a caller
# cannot widen the allocation by supplying larger numbers.
PUBLIC_PILOT_CONTINUE_BACKTESTS = 2
# A trusted receipt may one day bind the quota itself; any of these keys, when
# present as a mapping, must then equal the caller's budget verbatim.
PILOT_RECEIPT_BUDGET_KEYS = ("compute_budget", "budget")
# The local-evidence digest body: every top-level field except the digest itself
# and the coordinator's transport block.
LOCAL_EVIDENCE_DIGEST_EXCLUDED = ("evidence_digest", "transport")

PUBLIC_PILOT_POLICY = {
    "version": "public_price_compute_allocation/v1",
    "minimum_observed_months": 60,
    "continue": "both recomputed mean RankIC and Q5-Q1 positive; NW estimates available",
    "archive": "measurable but fixed-direction means do not both agree positively",
    "data_build": "unsupported, unverified, or insufficient observations/statistics",
    "ranking": "descending minimum of recomputed RankIC and Q5-Q1 NW t; stable method name ties",
    "scope": "next bounded research computations, not alpha or admission qualification",
}


class DeliveryError(ValueError):
    pass


@dataclass(frozen=True)
class ArchiveLimits:
    archive_bytes: int = 64 * 1024 * 1024
    entries: int = 1024
    entry_bytes: int = 32 * 1024 * 1024
    expanded_bytes: int = 128 * 1024 * 1024
    compression_ratio: float = 200.0


def digest(value: Any) -> str:
    return hashlib.sha256(
        json.dumps(
            value,
            ensure_ascii=False,
            sort_keys=True,
            separators=(",", ":"),
            allow_nan=False,
        ).encode()
    ).hexdigest()


def _bytes_digest(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()


def local_evidence_digest_body(evidence: dict) -> dict:
    """The signed body rule for a local-evidence receipt, used on both sides.

    `evidence_digest` covers every top-level field except itself and the
    coordinator's `transport` mapping. The trusted verifier signs the receipt
    before this process appends `transport`, so transport is coordinator-local
    routing metadata and is deliberately outside the signature; consumers must
    not read it as verifier evidence. Receipts published before this rule carry
    no `transport` key and still match; published bundles are not rewritten.
    """
    return {
        key: value
        for key, value in evidence.items()
        if key not in LOCAL_EVIDENCE_DIGEST_EXCLUDED
    }


def _object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise DeliveryError("duplicate_json_key:" + key)
        result[key] = value
    return result


def read_json_bytes(raw: bytes) -> Any:
    try:
        return json.loads(
            raw,
            object_pairs_hook=_object,
            parse_constant=lambda value: (_ for _ in ()).throw(
                DeliveryError("nonfinite_json")
            ),
        )
    except (UnicodeError, json.JSONDecodeError) as exc:
        raise DeliveryError("invalid_json") from exc


def _sha(value, name):
    if not isinstance(value, str) or not SHA.fullmatch(value):
        raise DeliveryError("invalid_digest:" + name)
    return value


def _safe_name(name: str) -> str:
    if (
        not isinstance(name, str)
        or not name
        or "\\" in name
        or "\x00" in name
        or ":" in name
    ):
        raise DeliveryError("unsafe_archive_path")
    path = PurePosixPath(name)
    if path.is_absolute() or any(p in {"..", "."} for p in name.split("/")):
        raise DeliveryError("unsafe_archive_path")
    if len(path.parts) > 20:
        raise DeliveryError("archive_path_too_deep")
    return str(path)


def _csv(raw: bytes) -> list[dict[str, str]]:
    text = raw.decode("utf-8-sig")
    return list(
        csv.DictReader(line for line in text.splitlines() if not line.startswith("#"))
    )


def validate_hypothesis_card(card: dict) -> dict:
    if not isinstance(card, dict):
        raise DeliveryError("card_must_be_object")
    missing = [key for key in CARD_FIELDS if key not in card]
    if missing:
        raise DeliveryError("card_fields_missing:" + ",".join(missing))
    normalized = {}
    for key in CARD_FIELDS:
        value = card[key]
        if key in {"required_fields", "data_need_ids"}:
            if not isinstance(value, list) or (not value and key == "required_fields"):
                raise DeliveryError("card_list_required:" + key)
            if any(not isinstance(x, str) or not x.strip() for x in value) or len(
                set(value)
            ) != len(value):
                raise DeliveryError("invalid_card_list:" + key)
            normalized[key] = list(value)
        else:
            if not isinstance(value, str) or not value.strip() or len(value) > 16000:
                raise DeliveryError("invalid_card_text:" + key)
            normalized[key] = value.strip()
    return {
        "schema_version": "hqa.hypothesis_card/v2",
        **normalized,
        "hypothesis_digest": digest(normalized),
    }


def parse_markdown_card(text: str) -> dict:
    sections = {}
    current = None
    for line in text.splitlines():
        match = re.fullmatch(r"##\s+(\w+)\s*", line)
        if match:
            current = match.group(1)
            if current in sections:
                raise DeliveryError("duplicate_card_section:" + current)
            sections[current] = []
        elif current:
            sections[current].append(line)
    card = {
        key: "\n".join(value).strip()
        for key, value in sections.items()
        if key in CARD_FIELDS
    }
    for key in ("expressibility", "data_need_ids"):
        matches = re.findall(r"^\|\s*" + key + r"\s*\|([^\n]+)\|\s*$", text, re.M)
        if len(matches) != 1:
            raise DeliveryError("card_table_field_missing_or_duplicate:" + key)
        card[key] = matches[0].replace("`", "").strip()
    for key in ("required_fields", "data_need_ids"):
        if key in card:
            card[key] = [
                x.strip().strip("`") for x in card[key].split(",") if x.strip()
            ]
    return validate_hypothesis_card(card)


def inspect_delivery_zip(
    path: str | Path,
    *,
    expected_sha256: str | None = None,
    limits: ArchiveLimits = ArchiveLimits(),
) -> dict:
    """Validate in-memory archive bytes and adapt this documented pilot format.

    Parquet contents are deliberately not decoded by a dependency-free HQA
    process. Explicit NOT_COMPUTED + empty CSV/manifest evidence never grants a
    data-ready state. An independently bound local validation is required later.
    """
    path = Path(path)
    if path.stat().st_size > limits.archive_bytes:
        raise DeliveryError("archive_size_limit")
    raw_zip = path.read_bytes()
    zip_sha = _bytes_digest(raw_zip)
    if expected_sha256 is not None and zip_sha != _sha(expected_sha256, "archive"):
        raise DeliveryError("archive_digest_mismatch")
    payloads = {}
    try:
        with zipfile.ZipFile(io.BytesIO(raw_zip)) as archive:
            infos = archive.infolist()
            if (
                len(infos) > limits.entries
                or sum(i.file_size for i in infos) > limits.expanded_bytes
            ):
                raise DeliveryError("archive_expansion_limit")
            seen = set()
            for info in infos:
                name = _safe_name(info.filename)
                if name in seen:
                    raise DeliveryError("duplicate_archive_name")
                seen.add(name)
                if stat.S_ISLNK(info.external_attr >> 16):
                    raise DeliveryError("archive_symlink")
                if info.flag_bits & 1:
                    raise DeliveryError("encrypted_archive_unsupported")
                if (
                    info.file_size > limits.entry_bytes
                    or info.file_size / max(1, info.compress_size)
                    > limits.compression_ratio
                ):
                    raise DeliveryError("archive_entry_limit")
                if info.is_dir():
                    continue
                with archive.open(info) as member:
                    content = member.read(limits.entry_bytes + 1)
                if len(content) != info.file_size or len(content) > limits.entry_bytes:
                    raise DeliveryError("archive_expanded_size_mismatch")
                payloads[name] = content
    except (zipfile.BadZipFile, RuntimeError, OSError) as exc:
        raise DeliveryError("archive_read_failed") from exc
    manifests = [
        n
        for n in payloads
        if n.endswith("/meta/manifest.json") or n == "meta/manifest.json"
    ]
    if len(manifests) != 1:
        raise DeliveryError("unique_manifest_required")
    manifest_name = manifests[0]
    prefix = manifest_name[: -len("meta/manifest.json")]
    manifest = read_json_bytes(payloads[manifest_name])
    if not isinstance(manifest, dict):
        raise DeliveryError("manifest_must_be_object")
    entries = manifest.get("files")
    if not isinstance(entries, list):
        raise DeliveryError("manifest_files_required")
    listed = set()
    for entry in entries:
        if not isinstance(entry, dict) or not {"path", "sha256", "bytes"}.issubset(
            entry
        ):
            raise DeliveryError("invalid_manifest_entry")
        rel = _safe_name(entry["path"])
        name = prefix + rel
        if name in listed:
            raise DeliveryError("duplicate_manifest_path")
        listed.add(name)
        data = payloads.get(name)
        if data is None or _bytes_digest(data) != _sha(entry.get("sha256"), rel):
            raise DeliveryError("manifest_digest_mismatch:" + rel)
        if isinstance(entry.get("bytes"), bool) or entry.get("bytes") != len(data):
            raise DeliveryError("manifest_size_mismatch:" + rel)
    detached_name = prefix + "meta/manifest.sha256"
    detached = payloads.get(detached_name, b"").decode().strip()
    if detached != _bytes_digest(payloads[manifest_name]):
        raise DeliveryError("detached_manifest_digest_mismatch")
    if set(payloads) != listed | {manifest_name, detached_name}:
        raise DeliveryError("unlisted_archive_entry")

    def content(name):
        try:
            return payloads[prefix + name]
        except KeyError as exc:
            raise DeliveryError("package_file_missing:" + name) from exc

    frozen = read_json_bytes(content("meta/freeze_config.json"))
    if not isinstance(frozen, dict):
        raise DeliveryError("frozen_config_must_be_object")
    features = frozen.get("features")
    if not isinstance(features, list) or not features:
        raise DeliveryError("frozen_features_required")
    cards, definitions = {}, {}
    for feature in features:
        if not isinstance(feature, dict):
            raise DeliveryError("invalid_frozen_feature")
        name = feature.get("name")
        if (
            not isinstance(name, str)
            or not re.fullmatch(r"[A-Za-z0-9_-]{1,80}", name)
            or name in cards
        ):
            raise DeliveryError("invalid_or_duplicate_feature")
        if type(feature.get("sign")) is not int or feature["sign"] not in {-1, 1}:
            raise DeliveryError("invalid_frozen_direction")
        cards[name] = parse_markdown_card(content("cards/" + name + ".md").decode())
        definitions[name] = digest(
            {
                "feature": feature,
                "frequency": frozen.get("frequency"),
                "window_target": frozen.get("window_target"),
            }
        )
    stock = _csv(content("results/stock_rankic_quintiles.csv"))
    not_computed = bool(stock) and all(
        row.get("status") == "NOT_COMPUTED" for row in stock
    )
    coverage = read_json_bytes(content("meta/coverage.json"))
    if not isinstance(coverage, dict):
        raise DeliveryError("coverage_must_be_object")
    missing_data = (
        not_computed
        or manifest.get("stock_panel_rows") == 0
        or not coverage.get("stock_panel_available")
        or not coverage.get("stock_returns_available")
    )
    attempts = _csv(content("attempts_failures.csv"))
    raw_sync = read_json_bytes(content("reconciliation/sync_report_raw.txt"))
    cloud_sync = read_json_bytes(
        content("reconciliation/cloud-local-reconciliation.json")
    )
    warnings = []
    try:
        created = datetime.strptime(manifest["created_at_utc8"], "%Y-%m-%d %H:%M:%S %z")
        retrieval = read_json_bytes(content("meta/retrieval.json"))
        retrieved = datetime.strptime(
            retrieval["retrieved_at_utc8"], "%Y-%m-%d %H:%M:%S %z"
        )
        if created < retrieved:
            warnings.append("sealed_timestamp_precedes_retrieval")
    except (KeyError, ValueError):
        warnings.append("package_timestamp_unverified")
    report = {
        "schema_version": "hqa.research_delivery/v1",
        "archive_sha256": zip_sha,
        "manifest_sha256": _bytes_digest(payloads[manifest_name]),
        "entries": len(payloads),
        "verified_files": len(entries),
        "integrity_status": "verified",
        "source_code_executed": False,
        "parquet_rows_independently_decoded": False,
        "data_status": "not_computed" if missing_data else "requires_local_validation",
        "stock_rankic_status": "NOT_COMPUTED" if not_computed else "unverified",
        "cards": cards,
        "definition_digests": definitions,
        "frozen_config": frozen,
        "raw_attempts": attempts,
        "scope": "delivered_package_only_not_full_historical_inventory",
        "warnings": warnings,
        "reconciliation": reconcile_snapshots(raw_sync, cloud_sync),
        "raw_sync_content_sha256": raw_sync.get("content_sha256"),
        "raw_sync_file_sha256": _bytes_digest(
            content("reconciliation/sync_report_raw.txt")
        ),
    }
    report["delivery_digest"] = digest(report)
    return report


def reconcile_snapshots(local: dict, acknowledgement: dict) -> dict:
    """Compare supplied snapshots; never infer cloud adoption or current runtime."""
    if not isinstance(local, dict) or not isinstance(acknowledgement, dict):
        raise DeliveryError("sync_snapshots_must_be_objects")
    items = local.get("items")
    if not isinstance(items, list) or "policy" not in local:
        raise DeliveryError("invalid_local_sync_snapshot")
    calculated = digest({"policy": local["policy"], "items": items})
    if calculated != local.get("content_sha256"):
        raise DeliveryError("local_sync_content_digest_mismatch")
    by_id = {}
    for item in items:
        if not isinstance(item, dict):
            raise DeliveryError("invalid_local_sync_item")
        key = item.get("job_id")
        if not isinstance(key, str) or not key or key in by_id:
            raise DeliveryError("duplicate_or_invalid_local_job")
        _sha(item.get("record_sha256"), "local_record")
        by_id[key] = item
    received = acknowledgement.get("items", acknowledgement.get("mac_jobs"))
    claimed = acknowledgement.get(
        "content_sha256", acknowledgement.get("sync_report", {}).get("content_sha256")
    )
    if not isinstance(received, list):
        raise DeliveryError("acknowledgement_items_required")
    if "policy" in acknowledgement:
        if digest({"policy": acknowledgement["policy"], "items": received}) != claimed:
            raise DeliveryError("acknowledgement_content_digest_mismatch")
    ack = {}
    for row in received:
        if not isinstance(row, dict):
            raise DeliveryError("invalid_acknowledgement_item")
        key = row.get("job_id")
        if not isinstance(key, str) or not key or key in ack:
            raise DeliveryError("duplicate_or_invalid_acknowledgement_job")
        ack[key] = row
    differences = []
    if claimed != calculated:
        differences.append({"kind": "content_digest_mismatch"})
    for job_id in sorted(set(by_id) | set(ack)):
        if job_id not in by_id or job_id not in ack:
            differences.append({"kind": "job_set_mismatch", "job_id": job_id})
            continue
        left, right = by_id[job_id], ack[job_id]
        if not right.get("record_sha256"):
            differences.append({"kind": "record_digest_missing", "job_id": job_id})
        elif right["record_sha256"] != left["record_sha256"]:
            differences.append({"kind": "record_digest_mismatch", "job_id": job_id})
        for field in (
            "proposal_id",
            "status",
            "outcome",
            "evaluation_id",
            "updated_at",
        ):
            if left.get(field) != right.get(field):
                differences.append(
                    {"kind": "field_mismatch", "job_id": job_id, "field": field}
                )
    return {
        "schema_version": "hqa.research_reconciliation/v1",
        "status": "matched" if not differences else "mismatch",
        "scope": "supplied_snapshot_identity_only",
        "cloud_adoption_verified": False,
        "local_content_sha256": calculated,
        "acknowledged_content_sha256": claimed,
        "local_jobs": len(by_id),
        "acknowledged_jobs": len(ack),
        "differences": differences,
    }


def build_attempt_manifest(records: list[dict], *, source_scope: str) -> dict:
    rows, ids = [], set()
    for record in records:
        row = dict(record)
        for key in ("hypothesis_digest", "definition_digest", "input_digest"):
            _sha(row.get(key), key)
        if row.get("status") not in ATTEMPT_STATES:
            raise DeliveryError("invalid_attempt_status")
        if not isinstance(row.get("source_ref"), str) or not row["source_ref"]:
            raise DeliveryError("attempt_source_ref_required")
        identity = {
            k: row.get(k)
            for k in (
                "hypothesis_digest",
                "definition_digest",
                "input_digest",
                "source_ref",
                "stage",
                "scope",
            )
        }
        actual_id = "attempt-" + digest(identity)
        if row.get("attempt_id", actual_id) != actual_id or actual_id in ids:
            raise DeliveryError("duplicate_or_unbound_attempt_id")
        ids.add(actual_id)
        rows.append({**row, "attempt_id": actual_id})
    counts = {s: sum(r["status"] == s for r in rows) for s in sorted(ATTEMPT_STATES)}
    result = {
        "schema_version": "hqa.all_attempts/v1",
        "source_scope": source_scope,
        "attempts": rows,
        "counts": counts,
        "total": len(rows),
        "historical_complete": False,
    }
    result["manifest_digest"] = digest(result)
    return result


def attempts_from_delivery(delivery: dict) -> dict:
    """Retain every logged pipeline row plus clearly labelled uncomputed outcomes."""
    cards = delivery["cards"]
    aggregate_hypothesis = digest(
        sorted(c["hypothesis_digest"] for c in cards.values())
    )
    aggregate_definition = digest(delivery["definition_digests"])
    rows = []
    for index, raw in enumerate(delivery["raw_attempts"]):
        value = str(raw.get("ok", "")).lower()
        if value not in {"true", "false"}:
            raise DeliveryError("invalid_logged_attempt_outcome")
        rows.append(
            {
                "hypothesis_digest": aggregate_hypothesis,
                "definition_digest": aggregate_definition,
                "input_digest": delivery["archive_sha256"],
                "status": "success" if value == "true" else "failed",
                "stage": raw.get("step", ""),
                "scope": "package_pipeline_step_not_a_new_backtest",
                "source_ref": f"attempts_failures.csv:row-{index + 1}",
                "original": raw,
            }
        )
    for direction, card in cards.items():
        rows.append(
            {
                "hypothesis_digest": card["hypothesis_digest"],
                "definition_digest": delivery["definition_digests"][direction],
                "input_digest": delivery["archive_sha256"],
                "status": "not_evaluated",
                "direction": direction,
                "stage": "stock_factor_evaluation",
                "scope": "derived_delivery_outcome_not_a_new_execution",
                "reason": "stock_data_missing"
                if delivery["data_status"] == "not_computed"
                else "bound_local_validation_required",
                "source_ref": f"cards/{direction}.md + results/stock_rankic_quintiles.csv",
            }
        )
    return build_attempt_manifest(rows, source_scope=delivery["scope"])


def freeze_research_budget(
    directions: dict[str, int], *, total_backtests: int, week: str
) -> dict:
    if not re.fullmatch(r"\d{4}-W\d{2}", week):
        raise DeliveryError("invalid_budget_week")
    try:
        datetime.fromisocalendar(int(week[:4]), int(week[-2:]), 1)
    except ValueError as exc:
        raise DeliveryError("invalid_budget_week") from exc
    if type(total_backtests) is not int or not 0 <= total_backtests <= 100:
        raise DeliveryError("invalid_research_budget")
    if not directions or any(
        not isinstance(k, str) or not k or type(v) is not int or not 0 <= v <= 100
        for k, v in directions.items()
    ):
        raise DeliveryError("invalid_direction_budget")
    result = {
        "schema_version": "hqa.research_budget/v1",
        "week": week,
        "direction_caps": dict(sorted(directions.items())),
        "total_backtests": total_backtests,
        "scope": "research_compute_only",
        "capital_authority": False,
        "execution_authorized": False,
        "policy": "deterministic_ucb1_heuristic_not_a_financial_allocation",
    }
    result["budget_digest"] = digest(result)
    return result


def plan_weekly_convergence(
    delivery: dict,
    attempts: dict,
    budget: dict,
    *,
    local_evidence: dict[str, dict] | None = None,
) -> dict:
    """Draft a compute plan from identity-bound claims, never authorize execution.

    This legacy cloud-claim path does not invoke the finite public-pilot verifier.
    A matching digest identifies a claim, not its status, reward or trial count.
    """
    if digest(
        {k: v for k, v in delivery.items() if k != "delivery_digest"}
    ) != delivery.get("delivery_digest"):
        raise DeliveryError("delivery_digest_mismatch")
    if digest(
        {k: v for k, v in attempts.items() if k != "manifest_digest"}
    ) != attempts.get("manifest_digest"):
        raise DeliveryError("attempt_manifest_digest_mismatch")
    if digest({k: v for k, v in budget.items() if k != "budget_digest"}) != budget.get(
        "budget_digest"
    ):
        raise DeliveryError("budget_digest_mismatch")
    if budget != freeze_research_budget(
        budget["direction_caps"],
        total_backtests=budget["total_backtests"],
        week=budget["week"],
    ):
        raise DeliveryError("unsupported_budget_contract")
    if set(budget["direction_caps"]) != set(delivery["cards"]):
        raise DeliveryError("budget_direction_set_mismatch")
    local_evidence = local_evidence or {}
    if not isinstance(local_evidence, dict) or set(local_evidence) - set(
        delivery["cards"]
    ):
        raise DeliveryError("invalid_local_evidence_directions")
    for evidence in local_evidence.values():
        if (
            not isinstance(evidence, dict)
            or type(evidence.get("completed_attempts")) is not int
            or evidence["completed_attempts"] < 0
        ):
            raise DeliveryError("invalid_local_evidence_count")
    decisions = []
    total_observations = sum(
        int(e.get("completed_attempts", 0)) for e in local_evidence.values()
    )
    for direction, card in sorted(delivery["cards"].items()):
        evidence = local_evidence.get(direction)
        row = {
            "direction": direction,
            "hypothesis_digest": card["hypothesis_digest"],
            "definition_digest": delivery["definition_digests"][direction],
            "input_digest": delivery["archive_sha256"],
            "backtest_budget": 0,
            "proposed_backtest_budget": 0,
            "execution_authorized": False,
            "evidence_scope": "identity_binding_only",
            "action": "data_build",
            "reason": "bound_local_validation_required",
        }
        if delivery["data_status"] == "not_computed":
            row["reason"] = "stock_data_missing_no_empty_panel_retry"
        elif evidence:
            if any(
                evidence.get(k) != row[k]
                for k in ("hypothesis_digest", "definition_digest", "input_digest")
            ):
                raise DeliveryError("local_evidence_identity_mismatch:" + direction)
            if evidence.get("evidence_kind") not in LOCAL_EVIDENCE_KINDS:
                row["reason"] = "unsupported_evidence_kind"
            elif evidence.get("status") == "failed":
                row.update(
                    action="needs_local_receipt_validation",
                    proposed_action="archive",
                    reason="claimed_failure_needs_local_receipt_validation",
                )
            elif evidence.get("status") == "success":
                reward = evidence.get("quality_score")
                count = evidence.get("completed_attempts")
                if (
                    isinstance(reward, bool)
                    or not isinstance(reward, (float, int))
                    or not math.isfinite(reward)
                    or not 0 <= reward <= 1
                    or type(count) is not int
                    or count < 1
                ):
                    raise DeliveryError("invalid_heuristic_evidence:" + direction)
                row.update(
                    action="needs_local_receipt_validation",
                    proposed_action="continue",
                    reason="claimed_success_needs_local_receipt_validation",
                    heuristic_input_status="unverified_claims",
                    heuristic_score=float(reward)
                    + math.sqrt(2 * math.log(total_observations + 1) / count),
                )
            else:
                row["reason"] = "bound_validation_not_evaluated"
            row["evidence_digest"] = digest(evidence)
        decisions.append(row)
    remaining = budget["total_backtests"]
    candidates = sorted(
        (r for r in decisions if r.get("proposed_action") == "continue"),
        key=lambda r: (-r["heuristic_score"], r["direction"]),
    )
    for row in candidates:
        row["proposed_backtest_budget"] = min(
            remaining, budget["direction_caps"][row["direction"]]
        )
        remaining -= row["proposed_backtest_budget"]
    result = {
        "schema_version": "hqa.weekly_research_plan/v1",
        "week": budget["week"],
        "delivery_digest": delivery["delivery_digest"],
        "attempt_manifest_digest": attempts["manifest_digest"],
        "budget_digest": budget["budget_digest"],
        "decisions": decisions,
        "allocated_backtests": 0,
        "proposed_backtests": budget["total_backtests"] - remaining,
        "unspent_backtests": budget["total_backtests"],
        "all_attempt_count": attempts["total"],
        "source_scope": attempts["source_scope"],
        "research_only": True,
        "authority": "advisory_compute_plan",
        "evidence_scope": "identity_binding_only",
        "execution_authorized": False,
        "local_receipt_validation": "not_implemented",
        "capital_authority": False,
        "jobs_submitted": 0,
        "reconciliation_status": delivery["reconciliation"]["status"],
    }
    result["plan_digest"] = digest(result)
    return result


def _verify_public_pilot_via_platform(
    bundle: Path, expected_manifest_sha256: str
) -> dict:
    """Only the configured local Platform verifier may produce trusted evidence.

    No caller-supplied executable, Python source, or saved receipt is accepted.
    HQA never imports the quantitative backend in its process.
    """
    from hqa import config

    root = config.AIQP_DIR.resolve()
    python = root / ".venv/bin/python"
    module = root / "src/quant_system/research/public_pilot_evidence.py"
    if not python.is_file() or not module.is_file():
        raise DeliveryError("configured_public_pilot_verifier_unavailable")
    before = _bytes_digest(module.read_bytes())
    command = [
        str(python),
        "-m",
        "quant_system.research.public_pilot_evidence",
        "--bundle",
        str(bundle.resolve()),
        "--expected-manifest-sha256",
        expected_manifest_sha256,
    ]
    environment = dict(os.environ)
    environment["PYTHONPATH"] = str(root / "src")
    environment["PYTHONNOUSERSITE"] = "1"
    try:
        completed = subprocess.run(
            command,
            cwd=str(root),
            env=environment,
            capture_output=True,
            text=True,
            timeout=600,
            check=False,
        )
    except (OSError, subprocess.TimeoutExpired) as exc:
        raise DeliveryError(
            "public_pilot_verification_transport_failed:" + type(exc).__name__
        ) from exc
    if len(completed.stdout.encode()) > 2 * 1024 * 1024:
        raise DeliveryError("public_pilot_verifier_output_limit")
    evidence = read_json_bytes(completed.stdout.encode())
    if (
        not isinstance(evidence, dict)
        or evidence.get("schema_version") != "qs.public_pilot_local_evidence/v1"
    ):
        raise DeliveryError("unsupported_local_verifier_receipt")
    if _bytes_digest(module.read_bytes()) != before:
        raise DeliveryError("public_pilot_verifier_changed")
    if evidence.get("status") == "verified":
        if (
            completed.returncode != 0
            or evidence.get("bundle_manifest_sha256") != expected_manifest_sha256
            or evidence.get("trusted_sources", {}).get("verifier_sha256") != before
            or evidence.get("local_trusted_functions_executed") is not True
            or evidence.get("source_code_executed") is not False
            or evidence.get("capital_authority") is not False
            or evidence.get("admission_authority") is not False
            or evidence.get("jobs_submitted") != 0
        ):
            raise DeliveryError("unbound_local_verifier_receipt")
        if digest(local_evidence_digest_body(evidence)) != evidence.get(
            "evidence_digest"
        ):
            raise DeliveryError("local_verifier_receipt_digest_mismatch")
    evidence["transport"] = {
        "configured_platform_root": str(root),
        "verifier_sha256": before,
        "return_code": completed.returncode,
        "command_digest": digest(command),
    }
    # The document that gets published must satisfy the same digest rule it is
    # checked by; transport is additive and stays outside the signed body.
    if evidence.get("evidence_digest") is not None and digest(
        local_evidence_digest_body(evidence)
    ) != evidence["evidence_digest"]:
        raise DeliveryError("local_verifier_receipt_digest_mismatch")
    return evidence


def _default_pilot_budget(decisions: list[dict], *, week: str) -> dict:
    """The quota implied by the evidence-bound actions of this week's plan.

    One `continue` direction spends PUBLIC_PILOT_CONTINUE_BACKTESTS, every
    archive/data_build direction spends nothing, and the total is their sum.
    """
    caps = {
        row["direction"]: PUBLIC_PILOT_CONTINUE_BACKTESTS
        if row["action"] == "continue"
        else 0
        for row in decisions
    }
    return freeze_research_budget(caps, total_backtests=sum(caps.values()), week=week)


def plan_verified_public_pilot(
    bundle: str | Path, *, expected_manifest_sha256: str, budget: dict
) -> dict:
    """Allocate bounded compute only after actually invoking the trusted verifier.

    This entrypoint cannot consume --local-evidence JSON. The old cloud-claim
    path remains advisory, including unchanged OSAP data_build / zero budgets.
    Quota is bound to the evidence: it must equal the deterministic default
    derived from the verified actions, or the budget embedded in the receipt when
    the trusted verifier supplies one. Self-consistent caller numbers are not
    accepted on their own.
    """
    _sha(expected_manifest_sha256, "public_pilot_manifest")
    if budget != freeze_research_budget(
        budget["direction_caps"],
        total_backtests=budget["total_backtests"],
        week=budget["week"],
    ):
        raise DeliveryError("unsupported_budget_contract")
    if set(budget["direction_caps"]) != set(PUBLIC_PILOT_METHODS):
        raise DeliveryError("public_pilot_budget_direction_mismatch")
    evidence = _verify_public_pilot_via_platform(Path(bundle), expected_manifest_sha256)
    verified = evidence.get("status") == "verified"
    methods = evidence.get("methods", [])
    if verified and (
        len(methods) != 3
        or {m.get("factor") for m in methods} != set(PUBLIC_PILOT_METHODS)
    ):
        raise DeliveryError("public_pilot_method_set_mismatch")
    method_map = {m.get("factor"): m for m in methods}
    decisions, records = [], []
    for method in PUBLIC_PILOT_METHODS:
        result = method_map.get(method, {})
        definition = result.get(
            "definition_digest", digest({"unsupported_method": method})
        )
        input_digest = evidence.get("input_manifest_sha256", expected_manifest_sha256)
        row = {
            "direction": method,
            "definition_digest": definition,
            "input_digest": input_digest,
            "action": "data_build",
            "reason": evidence.get("reason", "local_recomputation_unverified"),
            "backtest_budget": 0,
            "scope": "independent_public_price_method",
            "evidence_status": result.get("status", "not_evaluated"),
            "capital_authority": False,
            "execution_authorized": False,
        }
        rank, spread = result.get("rank_ic", {}), result.get("q5_q1", {})
        metrics = [
            rank.get("mean"),
            spread.get("mean"),
            rank.get("newey_west", {}).get("t_stat"),
            spread.get("newey_west", {}).get("t_stat"),
        ]
        measurable = (
            verified
            and result.get("status") == "verified"
            and all(type(x) in {int, float} and math.isfinite(x) for x in metrics)
            and all(
                type(m.get("observed_months")) is int
                and m["observed_months"]
                >= PUBLIC_PILOT_POLICY["minimum_observed_months"]
                for m in (rank, spread)
            )
        )
        if measurable:
            positive = metrics[0] > 0 and metrics[1] > 0
            row.update(
                action="continue" if positive else "archive",
                reason="positive_fixed_direction_diagnostics"
                if positive
                else "fixed_direction_diagnostics_not_both_positive",
                priority=min(metrics[2], metrics[3]),
                measurements={
                    "rank_ic_mean": metrics[0],
                    "q5_q1_mean": metrics[1],
                    "rank_ic_nw_t": metrics[2],
                    "q5_q1_nw_t": metrics[3],
                    "coverage": result.get("coverage", {}),
                },
            )
        elif verified:
            row["reason"] = "insufficient_observations_or_statistical_estimates"
        decisions.append(row)
        hypothesis = digest({"scope": "public_price_pilot/v1", "method": method})
        content_identity = {
            "hypothesis_digest": hypothesis,
            "definition_digest": definition,
            "input_digest": input_digest,
        }
        records.append(
            {
                "hypothesis_digest": hypothesis,
                "definition_digest": definition,
                "input_digest": input_digest,
                "status": "success"
                if measurable
                else (
                    "failed" if result.get("status") == "failed" else "not_evaluated"
                ),
                "direction": method,
                "stage": "trusted_local_reproduction",
                "scope": "same_definition_engineering_replay_not_new_backtest",
                "source_ref": "public-pilot-content:" + digest(content_identity),
                "source_provenance": {
                    "bundle_path": str(Path(bundle).resolve()),
                    "bundle_manifest_sha256": expected_manifest_sha256,
                },
                "reason": row["reason"],
            }
        )
    embedded = next(
        (
            evidence[key]
            for key in PILOT_RECEIPT_BUDGET_KEYS
            if isinstance(evidence.get(key), dict)
        ),
        None,
    )
    if embedded is not None:
        if embedded != budget:
            raise DeliveryError("public_pilot_budget_not_receipt_bound")
    elif budget != _default_pilot_budget(decisions, week=budget["week"]):
        raise DeliveryError("public_pilot_budget_not_evidence_bound")
    remaining = budget["total_backtests"]
    for row in sorted(
        (r for r in decisions if r["action"] == "continue"),
        key=lambda r: (-r["priority"], r["direction"]),
    ):
        row["backtest_budget"] = min(
            remaining, budget["direction_caps"][row["direction"]]
        )
        remaining -= row["backtest_budget"]
    attempts = build_attempt_manifest(
        records, source_scope="independent_public_price_method_only"
    )
    plan = {
        "schema_version": "hqa.verified_weekly_research_plan/v1",
        "week": budget["week"],
        "authority": "validated_bounded_compute_plan"
        if verified
        else "unverified_data_build_plan",
        "compute_allocation_validated": verified,
        "queue_authority": False,
        "execution_authorized": False,
        "capital_authority": False,
        "standing_research_authority": False,
        "jobs_submitted": 0,
        "original_osap_completed": False,
        "decisions": decisions,
        "allocated_backtests": budget["total_backtests"] - remaining,
        "unspent_backtests": remaining,
        "budget_digest": budget["budget_digest"],
        "policy": PUBLIC_PILOT_POLICY,
        "policy_digest": digest(PUBLIC_PILOT_POLICY),
        "planner_sha256": _bytes_digest(Path(__file__).read_bytes()),
        "input_limitations": evidence.get("input_limitations", []),
        "evidence_digest": evidence.get("evidence_digest"),
        "attempt_manifest_digest": attempts["manifest_digest"],
        "limitations": [
            "Historical gross price diagnostics, not alpha qualification or net executable strategy returns.",
            "Archived directions and missing evidence remain in the attempt manifest.",
            "OSAP stock-panel gaps are separate and remain data_build with zero budget.",
        ],
    }
    plan["plan_digest"] = digest(plan)
    return {
        "weekly-plan.json": plan,
        "all-attempts.json": attempts,
        "local-evidence.json": evidence,
        "budget.json": budget,
    }


def write_public_pilot_week(output: str | Path, documents: dict[str, dict]) -> dict:
    """Publish the verified plan as JSON plus a complete, human-readable weekly CSV."""
    receipt = write_new_bundle(output, documents)
    path = Path(receipt["output"]) / "weekly-plan.csv"
    fields = [
        "week",
        "direction",
        "action",
        "backtest_budget",
        "evidence_status",
        "rank_ic_mean",
        "rank_ic_nw_t",
        "q5_q1_mean",
        "q5_q1_nw_t",
        "paired_fraction",
        "reason",
        "definition_digest",
        "input_digest",
    ]
    plan = documents["weekly-plan.json"]
    with path.open("x", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        for decision in plan["decisions"]:
            measures = decision.get("measurements", {})
            row = {key: decision.get(key) for key in fields}
            row.update(
                week=plan["week"],
                **{
                    key: measures.get(key)
                    for key in (
                        "rank_ic_mean",
                        "rank_ic_nw_t",
                        "q5_q1_mean",
                        "q5_q1_nw_t",
                    )
                },
                paired_fraction=measures.get("coverage", {}).get("paired_fraction"),
            )
            writer.writerow(row)
    receipt["files"][path.name] = _bytes_digest(path.read_bytes())
    return receipt


def write_new_bundle(output: str | Path, documents: dict[str, dict]) -> dict:
    output = Path(output).resolve()
    protected = (
        Path("/Users/sunyibo/programs/Hermes-quant-agent/data"),
        Path("/Users/sunyibo/programs/ai-quant-platform/data"),
    )
    if any(output.is_relative_to(root) for root in protected):
        raise DeliveryError("output_may_not_touch_canonical_data")
    if any(not re.fullmatch(r"[a-z0-9_-]+\.json", name) for name in documents):
        raise DeliveryError("invalid_output_filename")
    encoded = {
        name: json.dumps(
            doc, ensure_ascii=False, sort_keys=True, indent=2, allow_nan=False
        ).encode()
        for name, doc in documents.items()
    }
    output.mkdir(parents=True, exist_ok=False)
    hashes = {}
    for name, raw in encoded.items():
        with (output / name).open("xb") as handle:
            handle.write(raw)
        hashes[name] = _bytes_digest(raw)
    return {"output": str(output), "files": hashes, "canonical_writes": False}
