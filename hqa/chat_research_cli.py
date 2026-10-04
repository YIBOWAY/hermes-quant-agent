"""Strict stdin entrypoint for one same-chat research coordination request."""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path
from typing import Any, Mapping, Optional

from hqa.chat_research_workflow import (
    ChatResearchCoordinator,
    ChatResearchError,
    PlatformResearchPort,
    SubprocessPlatformResearchPort,
)

_CONTRACT = "hqa.chat_research/v1"
_MATERIAL_CONTRACT = "hqa.chat_research_material/v1"
_STDIN_LIMIT = 64_000
_SELECTOR_ENV = {
    "command_id": "HERMES_PLATFORM_COMMAND_ID",
    "platform_session_id": "HERMES_PLATFORM_SESSION_ID",
    "hermes_session_id": "HERMES_PLATFORM_MANAGED_SESSION_ID",
    "hermes_run_id": "HERMES_PLATFORM_RUN_ID",
}


class _InputError(ValueError):
    pass


def _unique_object(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    document: dict[str, Any] = {}
    for key, value in pairs:
        if key in document:
            raise _InputError("duplicate JSON field")
        document[key] = value
    return document


def _reject_constant(_value: str) -> None:
    raise _InputError("non-finite JSON number")


def _read_request() -> dict[str, Any]:
    stream = getattr(sys.stdin, "buffer", sys.stdin)
    raw = stream.read(_STDIN_LIMIT + 1)
    if isinstance(raw, str):
        try:
            raw = raw.encode("utf-8", errors="strict")
        except UnicodeEncodeError as exc:
            raise _InputError("invalid JSON stdin") from exc
    if not raw or len(raw) > _STDIN_LIMIT:
        raise _InputError("empty or oversized JSON stdin")
    try:
        document = json.loads(
            raw.decode("utf-8", errors="strict"),
            object_pairs_hook=_unique_object,
            parse_constant=_reject_constant,
        )
    except _InputError:
        raise
    except (UnicodeError, json.JSONDecodeError, ValueError, RecursionError) as exc:
        raise _InputError("invalid JSON stdin") from exc
    if not isinstance(document, dict):
        raise _InputError("JSON stdin must be an object")
    if set(document) != {
        "contract",
        "status",
        "note",
        "formula",
        "universe",
        "missing_fields",
    }:
        raise _InputError("managed material fields are invalid")
    if document.get("contract") != _MATERIAL_CONTRACT:
        raise _InputError("managed material contract is invalid")
    status = document.get("status")
    note = document.get("note")
    formula = document.get("formula")
    universe = document.get("universe")
    missing_fields = document.get("missing_fields")
    if (
        status not in {"needs_input", "material_ready"}
        or type(note) is not str
        or type(formula) is not str
        or type(universe) is not list
        or any(type(item) is not str or not item.strip() for item in universe)
        or type(missing_fields) is not list
        or any(
            type(item) is not str
            or item not in {"note", "formula", "universe"}
            for item in missing_fields
        )
        or len(set(missing_fields)) != len(missing_fields)
    ):
        raise _InputError("managed material is invalid")
    if status == "material_ready" and (
        not note.strip() or not formula.strip() or not universe or missing_fields
    ):
        raise _InputError("ready material is incomplete")
    observed_missing = [
        name
        for name, missing in (
            ("note", not note.strip()),
            ("formula", not formula.strip()),
            ("universe", not universe),
        )
        if missing
    ]
    if status == "needs_input":
        if set(missing_fields) != set(observed_missing):
            raise _InputError("missing material fields do not match the material")
        document["missing_fields"] = observed_missing
    return document


def _runtime_selectors() -> dict[str, str]:
    selectors = {key: os.environ.get(name, "") for key, name in _SELECTOR_ENV.items()}
    if any(not value for value in selectors.values()):
        raise ChatResearchError(
            "chat_research_selector_unavailable", "runtime selectors are unavailable"
        )
    return selectors


def _platform_port() -> SubprocessPlatformResearchPort:
    platform_dir = Path(os.environ.get("HQA_AIQP_DIR", ""))
    platform_python = Path(sys.executable)
    if (
        not platform_dir.is_absolute()
        or not (platform_dir / "src/quant_system").is_dir()
        or not platform_python.is_absolute()
    ):
        raise ChatResearchError(
            "chat_research_platform_unavailable",
            "Platform research runtime is unavailable",
        )
    child_env = dict(os.environ)
    child_env["PYTHONPATH"] = str(platform_dir / "src")
    return SubprocessPlatformResearchPort(
        command_prefix=[
            str(platform_python),
            "-m",
            "quant_system.assistant_remote_cli",
        ],
        cwd=platform_dir,
        env=child_env,
    )


def _emit(document: Mapping[str, Any]) -> None:
    sys.stdout.write(
        json.dumps(
            document,
            ensure_ascii=False,
            allow_nan=False,
            sort_keys=True,
            separators=(",", ":"),
        )
        + "\n"
    )


def main(
    argv: Optional[list[str]] = None,
    *,
    platform: PlatformResearchPort | None = None,
    selectors: Mapping[str, str] | None = None,
) -> int:
    effective_argv = sys.argv[1:] if argv is None else argv
    if effective_argv:
        _emit(
            {
                "contract": _CONTRACT,
                "ok": False,
                "status": "error",
                "error": {
                    "code": "chat_research_invalid_request",
                    "message": "chat research accepts one JSON object on stdin only",
                },
            }
        )
        return 2
    try:
        material = _read_request()
        active_selectors = dict(selectors or _runtime_selectors())
        document = dict(active_selectors)
        if material["status"] == "material_ready":
            document.update(
                {
                    "note": material["note"],
                    "formula": material["formula"],
                    "universe": material["universe"],
                }
            )
        else:
            document.update(
                {
                    "note": material["note"],
                    "formula": material["formula"],
                    "universe": material["universe"],
                    "missing_fields": material["missing_fields"],
                }
            )

        class _NoPlatformCall:
            def enqueue(self, _request):
                raise AssertionError("incomplete material must not call Platform")

        coordinator = ChatResearchCoordinator(
            platform=(
                platform
                or (
                    _platform_port()
                    if material["status"] == "material_ready"
                    else _NoPlatformCall()
                )
            ),
            selectors=active_selectors,
        )
        result = coordinator.coordinate(document)
    except _InputError:
        result = {
            "contract": _CONTRACT,
            "ok": False,
            "status": "error",
            "error": {
                "code": "chat_research_invalid_request",
                "message": "chat research requires one strict JSON object",
            },
        }
        _emit(result)
        return 2
    except ChatResearchError as exc:
        result = {
            "contract": _CONTRACT,
            "ok": False,
            "status": "error",
            "error": {"code": exc.code, "message": exc.message},
        }
        _emit(result)
        return (
            2
            if exc.code
            in {
                "chat_research_invalid_request",
                "chat_research_selector_mismatch",
                "chat_research_selector_unavailable",
            }
            else 1
        )
    _emit(result)
    return (
        0
        if result["status"]
        in {"needs_input", "queued", "running", "verified_candidate"}
        else 1
    )


if __name__ == "__main__":
    raise SystemExit(main())
