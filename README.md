# Evidence-Locked DFIR Agent

AI-assisted incident response where every claim must cite evidence and unsupported certainty is treated as a risk.

Live demo: https://daideguchi.github.io/evidence-locked-dfir-agent/

YouTube demo: https://www.youtube.com/watch?v=ODDHdgcDlD4

YouTube channel: PETOPIA AI

Submission package: [SUBMISSION_PACKAGE.md](SUBMISSION_PACKAGE.md)

Architecture: [ARCHITECTURE.md](ARCHITECTURE.md)

Requirement coverage: [findevil/reports/requirement-coverage.md](findevil/reports/requirement-coverage.md)

License: [MIT](LICENSE)

Devpost field copy: [findevil/submission/devpost-submit-manual.md](findevil/submission/devpost-submit-manual.md)

## Quick start (free, offline, Python 3.10+)

The maintained core is a deterministic evidence-verification prototype. It does **not** call a live LLM or require an API key. It is not a production incident-response product.

```bash
python3 -m unittest discover -s findevil/tests -v
python3 findevil/scripts/run_evidence_locked_agent.py
```

These commands need only Python's standard library. The first runs the regression suite; the second writes derived reports and a terminal HTML view from the packaged synthetic case. Case files remain read-only. The historical hackathon walkthrough and video commands below are separate from these core tests and may require multimedia dependencies.

### Evidence boundaries

- Suspicious authentication and attachment-reputation indicators are not definitive malware attribution.
- A completed download record is required, and filename/reputation matches are not an independent hash of the downloaded file.
- Word running or opening a document is not evidence of malicious execution. The current schema has no verified malicious-execution telemetry, so it cannot make a positive execution finding.
- Network observations from the original local demo were not included in the previous public tree. The new `network_observations.json` explicitly records their absence, not a recreated observation.
- Supported claims cite existing, unique evidence IDs; missing or duplicate IDs cause rejection. Containment always requires human authorization.

The test cases are synthetic, not a measurement of real-world forensic accuracy. Historical screenshots and video illustrate the earlier prototype, not the current test run.

Contributions: [CONTRIBUTING.md](CONTRIBUTING.md). Security reporting: [SECURITY.md](SECURITY.md).

## Judge Quick Read

**Who is this for?** Security analysts and incident responders.

**What problem does it solve?** AI can summarize a security incident quickly, but a fast confident summary is dangerous if it is not tied to artifacts.

**How does it solve it?** The agent parses a packaged suspicious-email case, creates claims, attaches evidence IDs, blocks unsupported malware-execution certainty, writes a report, scores itself against ground truth, and leaves containment behind a human approval gate.

**How is AI used?** The AI agent proposes investigation claims and a report structure, but the evidence-lock verifier only lets supported claims through when they carry concrete evidence IDs. The critical self-correction is the malware-execution claim: the agent downgrades it because process evidence does not prove execution.

**What is verified?** A local terminal run, evidence packet, dataset documentation, source hash manifest, analyst report, accuracy report, evidence integrity report, timestamped execution log, GitHub Pages demo, and narrated demo video.

## 30-Second Judge Path

1. Open the review hub: https://daideguchi.github.io/evidence-locked-dfir-agent/
2. Click `View Terminal Run` to see the local agent sequence.
3. Click `Accuracy` and `Evidence Integrity` to verify the unsupported execution claim was blocked.
4. Click `Requirement Coverage` to map the project to the eight FIND EVIL submission components.
5. Run `bash findevil/scripts/run_findevil_local_checks.sh` to regenerate the proof locally.

## Demo

![Architecture diagram](findevil/media/architecture-diagram.png)

![Evidence-Locked DFIR Agent report](findevil/media/evidence-locked-dfir-report-full.png)

![Terminal proof](findevil/media/evidence-locked-terminal-session-full.png)

Demo video:

```text
https://www.youtube.com/watch?v=ODDHdgcDlD4
findevil/media/evidence-locked-dfir-agent-demo.mp4
findevil/media/evidence-locked-dfir-agent-thumbnail.png
```

Open in browser:

- https://daideguchi.github.io/evidence-locked-dfir-agent/
- https://daideguchi.github.io/evidence-locked-dfir-agent/findevil/prototype/evidence-locked-dfir-report.html
- https://daideguchi.github.io/evidence-locked-dfir-agent/findevil/prototype/terminal-session.html

## Run Locally

```bash
cd /path/to/evidence-locked-dfir-agent
bash findevil/scripts/run_findevil_local_checks.sh
```

Expected proof:

```text
findevil_local_checks_ok
claims_total=5
exact_status_accuracy=1.0
unsupported_claims_blocked=1
false_confident_supported_claims=0
video_seconds=106.3
claim_boundary=verified_local_sift_ready_no_live_sift_execution_claim
```

Run only the terminal agent:

```bash
python3 findevil/scripts/run_evidence_locked_agent.py
```

## What It Shows

- A terminal-executable DFIR workflow against inspectable case files.
- Evidence references for every supported claim.
- A malware-execution hypothesis being downgraded because current evidence does not prove it.
- Redaction and human approval gates that stay visible.
- An accuracy report comparing the agent output with packaged ground truth.
- Dataset documentation and source hashes for reproducibility.
- Evidence integrity report explaining prompt-vs-architecture guardrails.
- Timestamped execution logs with explicit token fields for the local run.
- A submission boundary that avoids claiming live SIFT execution before it is verified.

## Key Files

- `findevil/case_data/` - sanitized suspicious-email case packet.
- `findevil/scripts/run_evidence_locked_agent.py` - terminal workflow.
- `findevil/reports/agent-claims.json` - claim/status/evidence output.
- `findevil/reports/accuracy-report.md` - score against ground truth.
- `findevil/reports/dataset-documentation.md` - case data source and hash documentation.
- `findevil/reports/evidence-integrity-report.md` - evidence protection and guardrail notes.
- `findevil/reports/evidence-lock-execution-log.jsonl` - replayable execution log.
- `findevil/reports/requirement-coverage.md` - map to the eight FIND EVIL requirements.
- `findevil/reports/source-hash-manifest.json` - SHA-256 manifest for case data.
- `findevil/mcp/evidence_locked_tool_contract.json` - MCP-ready read-only tool contract; not a live SIFT server claim.
- `findevil/agent_policy/evidence_lock_policy.md` - agent self-correction and boundary rules.
- `findevil/prototype/evidence-locked-dfir-report.html` - analyst report.
- `findevil/prototype/terminal-session.html` - terminal transcript page.
- `findevil/media/evidence-locked-terminal-session-full.png` - terminal proof screenshot.
- `findevil/media/evidence-locked-dfir-agent-thumbnail.png` - custom YouTube thumbnail uploaded to PETOPIA AI.
- `findevil/media/architecture-diagram.png` - PNG architecture diagram for Devpost upload/review.
- `ARCHITECTURE.md` - component and data-flow explanation.

## Submission Fit

- Architecture pattern: Alternative Agentic IDE / deterministic local agent workflow with evidence-lock guardrails.
- Primary coding agent workflow: Claude Code-style local coding agent development.
- SIFT boundary: SANS SIFT-ready artifact shape is modeled, but live SANS SIFT execution is not claimed.
- License: MIT.

## Hackathon Boundary

Safe claim:

- A local evidence-locked DFIR agent runs against packaged case data and produces evidence-bound claims, an analyst report, accuracy report, execution log, and natural English demo video.

Not claimed yet:

- Live SANS SIFT execution.
- Real malware attribution.
- Automated endpoint isolation.

The product is designed so those integrations can be added without changing the core rule: evidence controls the conclusion.
