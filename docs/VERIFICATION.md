# Verification record

2026-12-21, source version 0.2.0.

Offline verification on Python 3.12.16 and 3.13.5: 40 regression cases passed
on each interpreter (27 reusable-validator cases plus 13 DFIR cases). The
verification command also checks the release example, strict-mode exit
status, DFIR report generation and unchanged case input hashes.

```bash
python3 scripts/verify.py
```

GitHub-hosted Actions did not start on the earlier PR run:
https://github.com/daideguchi/evidence-locked-dfir-agent/actions/runs/50679519408 .
The hosted result is not a passing CI result. The hosted workflow remains
enabled in the repository; Python 3.10 hosted validation remains unverified.
These local results are regression tests on synthetic fixtures, not evidence
of real-world adoption, production security assurance or forensic accuracy.
