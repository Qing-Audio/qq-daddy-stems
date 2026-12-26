#!/usr/bin/env python3
"""Validate manifest.json structure and optionally verify local stem asset SHA-256 digests."""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--manifest",
        type=Path,
        default=Path(__file__).resolve().parent.parent / "manifest.json",
    )
    parser.add_argument(
        "--dir",
        type=Path,
        default=None,
        help="Optional directory containing downloaded release assets to verify.",
    )
    args = parser.parse_args()

    data = json.loads(args.manifest.read_text(encoding="utf-8"))
    components = data.get("components", [])
    if not isinstance(components, list) or not components:
        print("ERROR: manifest components list is empty or invalid", file=sys.stderr)
        return 1

    errors = 0
    for item in components:
        cid = item.get("id")
        fname = item.get("filename")
        expected_sha = item.get("sha256")
        expected_bytes = item.get("bytes")
        if not cid or not fname:
            print(f"ERROR: component missing id or filename: {item}", file=sys.stderr)
            errors += 1
            continue

        if args.dir is None:
            status = "pinned" if expected_sha else "sha256-pending"
            print(f"[ok] {cid}: {fname} ({status})")
            continue

        target = args.dir / fname
        if not target.exists():
            print(f"[missing] {cid}: {target}")
            continue

        actual_bytes = target.stat().st_size
        if expected_bytes is not None and actual_bytes != expected_bytes:
            print(f"[mismatch] {cid}: size {actual_bytes} != {expected_bytes}", file=sys.stderr)
            errors += 1
            continue

        if expected_sha:
            actual_sha = sha256_file(target)
            if actual_sha != expected_sha:
                print(f"[mismatch] {cid}: sha256 {actual_sha} != {expected_sha}", file=sys.stderr)
                errors += 1
                continue
        print(f"[verified] {cid}: {fname}")

    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
