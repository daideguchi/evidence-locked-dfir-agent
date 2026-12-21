"""Reproduce the maintained core offline using Python's standard library."""
from pathlib import Path
import hashlib
import json
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]

def run(*args, expected=0, capture=False):
    result = subprocess.run([sys.executable, *args], cwd=ROOT,
                            capture_output=capture, text=True, check=False)
    if result.returncode != expected:
        raise SystemExit(f"Unexpected exit {result.returncode}: {args}\n{result.stderr or ''}")
    return result.stdout

def input_hashes():
    return {str(path.relative_to(ROOT)): hashlib.sha256(path.read_bytes()).hexdigest()
            for path in sorted((ROOT / "findevil/case_data").rglob("*")) if path.is_file()}

before = input_hashes()
run("-m", "unittest", "discover", "-s", "tests", "-v")
run("-m", "unittest", "discover", "-s", "findevil/tests", "-v")
example = ("-m", "evidence_lock", "examples/release-bundle.json",
           "--policy", "examples/release-policy.json")
report = json.loads(run(*example, capture=True))
if report["claims_total"] != 3 or report["unsupported_certainty_blocked"] != 2:
    raise SystemExit("Unexpected release example report")
run(*example, "--strict", expected=1, capture=True)
run("findevil/scripts/run_evidence_locked_agent.py")
if input_hashes() != before:
    raise SystemExit("Case inputs changed during verification")
print("PASS: regression suites, CLI example, strict-mode exit, DFIR report, input integrity")
