# Architecture — Evidence-Locked DFIR Agent

## One Sentence

Evidence-Locked DFIR Agent is a local, SIFT-ready investigation workflow that
lets AI organize a DFIR case while forcing every supported conclusion to cite a
concrete evidence artifact.

## Data Flow

```text
Sanitized case data
  email headers
  hash lookup
  browser timeline
  process list
  network evidence availability marker (no observations supplied)
        |
        v
Local evidence parser
        |
        v
Read-only typed tool contract
        |
        v
Claim builder + evidence lock
        |
        +--> supported claim only when evidence IDs exist
        +--> unsupported claim downgraded instead of promoted
        +--> containment action held for human approval
        |
        v
Outputs
  terminal transcript
  analyst report
  accuracy report
  dataset documentation
  source hash manifest
  evidence integrity report
  execution log
  public demo page
```

## Components

- `findevil/case_data/` - packaged sanitized case artifacts.
- `findevil/scripts/run_evidence_locked_agent.py` - terminal demo and local
  deterministic agent run.
- `findevil/scripts/build_dfir_case_report.py` - HTML analyst report builder.
- `findevil/mcp/evidence_locked_tool_contract.json` - MCP-ready read-only tool
  contract. This is a contract, not a live Protocol SIFT server claim.
- `findevil/agent_policy/evidence_lock_policy.md` - self-correction rules and
  claim boundary.
- `findevil/reports/agent-claims.json` - claim/status/evidence output.
- `findevil/reports/accuracy-report.md` - ground-truth comparison.
- `findevil/reports/dataset-documentation.md` - case data and source hashes.
- `findevil/reports/evidence-integrity-report.md` - evidence protection notes.
- `findevil/reports/source-hash-manifest.json` - SHA-256 manifest for source
  case data.
- `findevil/reports/evidence-lock-execution-log.jsonl` - replayable execution
  record with timestamps and token fields.
- `findevil/prototype/evidence-locked-dfir-report.html` - analyst review UI.
- `findevil/prototype/terminal-session.html` - terminal transcript UI.

## Human-AI Boundary

The AI can:

- parse case artifacts
- propose claims
- bind claims to evidence IDs
- downgrade unsupported hypotheses
- draft an analyst report

The AI cannot:

- present unsupported execution as fact
- approve endpoint isolation
- hide redactions or low confidence
- claim live SIFT execution unless it was actually run

## Prompt vs Architecture Boundary

The current prototype is intentionally stricter than a prompt-only demo. A
future model can draft claims, but the verifier still requires evidence IDs and
checks each claim against packaged ground truth. If a draft says malware
executed without execution-chain evidence, the evidence lock rewrites that claim
as `not_supported_by_current_evidence`.

The MCP-ready tool contract keeps source reads typed and read-only. It does not
expose destructive tools such as host isolation or file deletion. Endpoint
isolation is represented only as a human approval decision.

## Submission Boundary

This repository demonstrates a verified local prototype with SIFT-shaped
artifacts and a terminal workflow. It does not claim live SANS SIFT execution or
real malware attribution.
