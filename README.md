# Evidence-Locked DFIR Agent

Evidence-linked claim validation for AI-assisted workflows. Keep unsupported
certainty out of reports, CI triage and incident-response analysis by requiring
observable evidence and a separate operator-defined policy.

**Version 0.2.0** · [MIT license](LICENSE) · Python 3.10+ · No dependencies or API keys.

## Quick start

From the repository root, run the synthetic software release example:

```bash
python3 -m evidence_lock examples/release-bundle.json --policy examples/release-policy.json
python3 scripts/verify.py
```

The example reports three claims: one supported, one not supported by current
evidence, and one requiring human review. Two initially supported claims are
downgraded. Add `--strict` to the first command to exit 1 on such downgrades.

The independent reusable `evidence_lock` module can validate structured
claims produced by any agent or conventional application. No live LLM is
required. See [JSON format and integration](docs/FORMAT.md) and
[changelog](CHANGELOG.md).

## What it checks

- Unique evidence and claim IDs, known claim types and traceable references.
- Required evidence kinds and distinct observed records.
- Unverified or unavailable evidence and mandatory human review.
- Malformed input, duplicate JSON keys, invalid schemas and ambiguous IDs.
- Unsupported claims are never automatically upgraded.

This is a structural policy validator, not a truth detector, artifact
authenticator or authorization mechanism. An operator must supply a trusted
policy and verify artifact provenance separately. It never executes embedded
instructions or opens cited sources. It is not a production security product.

## Original DFIR demonstration

The included suspicious-email case and its case-specific verifier are a
separate deterministic demonstration. Run:

```bash
python3 -m unittest discover -s findevil/tests -v
python3 findevil/scripts/run_evidence_locked_agent.py
```

Case files remain read-only; the second command writes derived reports and a
terminal HTML view. Suspicious authentication and attachment reputation are
not definitive malware attribution. A filename/reputation match is not an
independent hash of the downloaded file. Word running is not evidence of
malicious execution. Network observations were unavailable in the prior
public tree; the fixture explicitly records their absence. Containment
requires human authorization.

The synthetic tests do not measure real-world forensic accuracy. Historical
screenshots and video illustrate the earlier prototype, not current test
results.

## Verification and maintenance

- Offline: `python3 scripts/verify.py` runs both regression suites, the example,
  strict-mode exit check, report generation and case input integrity check.
- [Verification record](docs/VERIFICATION.md)
- [Contributing](CONTRIBUTING.md) · [Security reporting](SECURITY.md)
- [Architecture of original DFIR demo](ARCHITECTURE.md)

## Historical hackathon material

The following links and walkthrough describe the earlier prototype. Video
and multimedia validation are optional and not part of the maintained core.

- [Live demo](https://daideguchi.github.io/evidence-locked-dfir-agent/)
- [Video](https://www.youtube.com/watch?v=ODDHdgcDlD4)
- [Submission package](SUBMISSION_PACKAGE.md)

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
