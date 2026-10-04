#!/usr/bin/env python3
"""Read-only input audit; emits a NEW blocked manifest, never edits source data.

Run with the Platform Python environment (pandas/pyarrow). No provider, account,
trial ledger or model calls. Outputs are exclusive-create so receipts cannot be
silently replaced. Nominal roster intersections are upper bounds, not eligibility.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import statistics
from pathlib import Path


def sha(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def audit(hqa: Path, platform: Path) -> tuple[dict, dict]:
    evidence = hqa / "evidence/phase2-t24-2026-09-20"
    panel = platform / "artifacts/t13-tiingo-panel-2026-09-17"
    membership = platform / "artifacts/t14-sp500-membership-2026-09-16/month_end_membership.csv"
    v4_path = evidence / "manifest_panel_v4.json"
    v2_path = evidence / "manifest_panel_v2.json"
    v4 = json.loads(v4_path.read_text())
    v2 = json.loads(v2_path.read_text())
    universe_path = panel / "universe_tiingo.json"
    universe = json.loads(universe_path.read_text())
    symbols = universe["universe_need_tiingo"]
    if len(symbols) != len(set(symbols)):
        raise ValueError("duplicate_backfill_symbol")
    full = set(v4["full_covered_symbols"])
    strict = (full | {"BHGE"}) - {"PARA", "KORS", "BMS", "FOSL", "MBC", "YHOO"}
    loose = strict | {"ANDV", "SCG", "DWDP", "LLL", "TWTR"}
    with membership.open() as stream:
        grid = [r for r in csv.DictReader(stream) if "2016-01" <= r["month_end"][:7] <= "2026-08"]
    monthly: dict[str, set[str]] = {}
    for row in grid:
        monthly.setdefault(row["month_end"], set()).add(row["ticker_as_of"])

    def width(codes):
        counts = {d: len(roster & codes) for d, roster in sorted(monthly.items())}
        values = list(counts.values())
        return {"nominal_symbols": len(codes), "monthly": counts,
                "min": min(values), "median": statistics.median(values), "max": max(values),
                "months_at_least_300": sum(n >= 300 for n in values)}

    files = sorted(panel.glob("*.parquet"))
    prior_hashes = {}
    for line in (evidence / "panel-parquet-digests-2026-09-20.txt").read_text().splitlines():
        if line.strip():
            digest, name = line.split(maxsplit=1)
            prior_hashes[Path(name.lstrip("*")).name] = digest
    current_hashes = {p.name: sha(p) for p in files}
    required_inputs = [v4_path, v2_path, membership, universe_path, panel / "rename_rekey.json"]
    input_hashes = {str(p.relative_to(hqa) if p.is_relative_to(hqa) else p.relative_to(platform)): sha(p)
                    for p in required_inputs}
    raw_roster = set().union(*monthly.values())
    counts = {"requested": len(symbols),
              "parquet": sum((panel / f"{s}.parquet").is_file() for s in symbols),
              "tombstone": sum((panel / f"{s}.absent").is_file() for s in symbols)}
    counts["unresolved"] = sum(not (panel / f"{s}.parquet").is_file() and
                               not (panel / f"{s}.absent").is_file() for s in symbols)
    report = {"contract": "qs.alpha_reset_input_audit/v1", "authority": "diagnostic_only",
              "data_modified": False, "input_sha256": input_hashes, "backfill": counts,
              "manifest_claimed_full_month_coverage": len(full),
              "month_grid": {"months": len(monthly), "rows": len(grid), "tickers": len(raw_roster),
                             "old_codes": len(raw_roster & set(symbols))},
              "nominal_strict": width(strict), "nominal_loose": width(loose),
              "v4_has_usage_restrictions": "usage_restrictions" in v4,
              "unresolved_ccep_in_nominal_strict": "CCEP" in strict,
              "previous_seal": {"entries": len(prior_hashes),
                                "mismatches": [n for n, d in prior_hashes.items() if current_hashes.get(n) != d],
                                "unsealed_files": sorted(set(current_hashes) - set(prior_hashes))},
              "price_file_count": len(files)}
    restrictions = v2["usage_restrictions"]
    if len(restrictions) != 9:
        raise ValueError("historical_restriction_contract_changed")
    fixed = {**v4, "contract": "qs.tiingo_panel_manifest/v5-audit",
             "generated_at": "2026-09-20-independent-audit", "status": "blocked",
             "ready_for_scorecard": False, "authority": "diagnostic_only",
             "supersedes_sha256": sha(v4_path), "usage_restrictions": restrictions,
             "restriction_source_sha256": sha(v2_path),
             "price_file_sha256": current_hashes, "input_sha256": input_hashes,
             "blocking_reasons": ["incomplete_full_membership_price_panel", "entity_identity_not_closed",
                                  "membership_trading_day_semantics_not_frozen", "terminal_returns_unverified"],
             "restriction_clarifications": [
                 "Historical restrictions are retained, not certified as sufficient cleaning.",
                 "Use consistently adjusted OHLC for open-to-open labels; adjClose alone is insufficient.",
                 "Dropping volume-zero rows is not a substitute for accounting for terminal delisting returns.",
                 "CCE remained a listed European business after its 2010 reorganization; resolve security eras before substitution.",
                 "Index membership dates are not IPO/delisting dates; do not backdate SATS membership to its listing.",
             ],
             "note": "Preserves v4 historical counts as claims only. This audit manifest restores missing restrictions and hashes all current files; it grants no research or admission readiness."}
    return report, fixed


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--platform-root", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, required=True)
    args = parser.parse_args()
    hqa = Path(__file__).resolve().parents[1]
    report, fixed = audit(hqa, args.platform_root.resolve())
    report["script_sha256"] = sha(Path(__file__))
    args.output_dir.mkdir(parents=True, exist_ok=True)
    for name, value in [("input-audit.json", report), ("manifest_panel_v5-audit.json", fixed)]:
        with (args.output_dir / name).open("x") as stream:
            json.dump(value, stream, indent=2, sort_keys=True, ensure_ascii=False)
            stream.write("\n")
    print(json.dumps({"backfill": report["backfill"], "months": report["month_grid"]["months"],
                      "strict_median": report["nominal_strict"]["median"],
                      "strict_max": report["nominal_strict"]["max"], "ready_for_scorecard": False}))


if __name__ == "__main__":
    main()
