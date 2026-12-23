#!/usr/bin/env python3
"""Verify Takamimusuhi experiment dispositions, directory coverage, and SHA-256 evidence hashes."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path, PurePosixPath
import sys

ROOT = Path(__file__).resolve().parent.parent
CATALOG_PATH = ROOT / "knowledge" / "experiment-dispositions.json"
EXPERIMENTS_DIR = ROOT / "experiments"
VALID_DISPOSITIONS = {"production_candidate", "continue", "freeze", "reject"}
VALID_RUNTIME_MODES = {"shadow", "excluded"}


def sha256_digest(path: Path) -> str:
    return "sha256:" + hashlib.sha256(path.read_bytes()).hexdigest()


def verify() -> None:
    catalog = json.loads(CATALOG_PATH.read_text(encoding="utf-8"))
    if catalog.get("schema_version") != 1:
        raise AssertionError(f"unexpected schema_version: {catalog.get('schema_version')!r}")

    rows = catalog.get("experiments")
    if not isinstance(rows, list) or not rows:
        raise AssertionError("experiments list is missing or empty")

    folders = [row["folder"] for row in rows]
    if len(set(folders)) != len(folders):
        raise AssertionError("duplicate research directory in experiment-dispositions.json")

    actual = {
        entry.name
        for entry in EXPERIMENTS_DIR.iterdir()
        if entry.is_dir() and entry.name != "__pycache__" and not entry.name.startswith(".")
    }
    expected = set(folders)
    if expected != actual:
        missing = sorted(actual - expected)
        extra = sorted(expected - actual)
        raise AssertionError(
            f"experiment directory mismatch: missing_in_catalog={missing}, missing_on_disk={extra}"
        )

    resolved_root = ROOT.resolve()
    evidence_checked = 0

    for row in rows:
        exp_id = row["id"]
        disposition = row.get("disposition")
        if disposition not in VALID_DISPOSITIONS:
            raise AssertionError(f"{exp_id}: invalid disposition {disposition!r}")
        if not row.get("reason"):
            raise AssertionError(f"{exp_id}: empty reason")
        if not row.get("next_gate"):
            raise AssertionError(f"{exp_id}: empty next_gate")
        if row.get("production_approved") is not False:
            raise AssertionError(f"{exp_id}: production_approved must be false without a new audit")

        runtime_mode = row.get("runtime_mode")
        runtime_key = row.get("runtime_key")
        if runtime_mode not in VALID_RUNTIME_MODES:
            raise AssertionError(f"{exp_id}: invalid runtime_mode {runtime_mode!r}")
        if runtime_mode == "excluded" and runtime_key is not None:
            raise AssertionError(f"{exp_id}: excluded experiment must not declare runtime_key")
        if runtime_mode == "shadow" and not isinstance(runtime_key, str):
            raise AssertionError(f"{exp_id}: shadow experiment must declare runtime_key")

        evidence = row.get("evidence")
        if not isinstance(evidence, list) or not evidence:
            raise AssertionError(f"{exp_id}: evidence list is empty")

        for source in evidence:
            rel_str = source["path"]
            rel = PurePosixPath(rel_str)
            if rel.is_absolute() or any(part in ("", ".", "..") for part in rel.parts):
                raise AssertionError(f"{exp_id}: unsafe evidence path {rel_str!r}")
            file_path = ROOT.joinpath(*rel.parts)
            if not file_path.exists():
                if source.get("required_in_checkout", True):
                    raise AssertionError(f"{exp_id}: missing required evidence {rel_str}")
                continue
            resolved_file = file_path.resolve()
            if not resolved_file.is_relative_to(resolved_root):
                raise AssertionError(f"{exp_id}: evidence escapes repo root {rel_str}")
            actual_digest = sha256_digest(resolved_file)
            if source["sha256"] != actual_digest:
                raise AssertionError(
                    f"{exp_id}: evidence drift for {rel_str} "
                    f"(expected {source['sha256']}, got {actual_digest})"
                )
            evidence_checked += 1

        if disposition == "production_candidate":
            if not any(source.get("kind") == "report" for source in evidence):
                raise AssertionError(
                    f"{exp_id}: production_candidate requires at least one report evidence"
                )

    g0v6 = next((row for row in rows if row["folder"] == "g0_v6"), None)
    if g0v6 is None:
        raise AssertionError("g0_v6 entry missing")
    if g0v6["disposition"] != "continue":
        raise AssertionError(f"g0_v6 disposition expected 'continue', got {g0v6['disposition']!r}")
    if any("r1_invalid" in source["path"] for source in g0v6["evidence"]):
        raise AssertionError("g0_v6 must not cite bug-invalidated r1_invalid artifacts")

    print(
        f"PASS: verified {len(rows)} research directories and {evidence_checked} pinned evidence files."
    )


if __name__ == "__main__":
    try:
        verify()
    except AssertionError as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        sys.exit(1)
