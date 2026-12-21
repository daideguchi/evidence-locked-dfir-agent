"""Safe, local JSON validation CLI."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from .validator import ValidationError, evaluate

MAX_BYTES = 2 * 1024 * 1024


def _unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValidationError("duplicate JSON object key")
        result[key] = value
    return result


def _reject_constant(value):
    raise ValidationError(f"invalid JSON constant: {value}")


def _read_json(path):
    with Path(path).open("rb") as file:
        raw = file.read(MAX_BYTES + 1)
    if len(raw) > MAX_BYTES:
        raise ValidationError("JSON file exceeds 2 MiB")
    return json.loads(raw.decode("utf-8"), object_pairs_hook=_unique_object, parse_constant=_reject_constant)


def main(argv=None):
    parser = argparse.ArgumentParser(description="Validate evidence-linked claims against a separate operator policy. No network or API credentials required.")
    parser.add_argument("bundle", help="JSON claim/evidence bundle")
    parser.add_argument("--policy", required=True, help="Trusted local operator policy JSON")
    parser.add_argument("--strict", action="store_true", help="Exit 1 if a supported claim is downgraded")
    args = parser.parse_args(argv)
    try:
        report = evaluate(_read_json(args.bundle), _read_json(args.policy))
    except (OSError, UnicodeError, ValueError, RecursionError) as exc:
        print(f"Evidence lock rejected input: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 1 if args.strict and report["unsupported_certainty_blocked"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
