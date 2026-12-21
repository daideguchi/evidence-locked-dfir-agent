# Changelog

## 0.2.0 — 2026-12-21

- Add a dependency-free reusable Python evidence-link validator and JSON CLI.
- Separate operator policy from untrusted claims; enforce evidence kinds,
  distinct observed references and mandatory human review.
- Reject malformed JSON, ambiguous IDs and unsupported certainty; never
  automatically approve an action.
- Include a synthetic software release example and documented JSON format.
- Add 27 reusable-validator and 13 DFIR regression cases and an offline
  verification command.
- Restore reproducibility of the original DFIR case, explicitly represent
  unavailable network observations and correct the execution-evidence boundary.
- Add contribution and vulnerability-reporting guidance and a hosted
  regression workflow.

The independently maintained validator complements the original case-specific
DFIR demonstration. No real incident data, paid API or model dependency is
required. This source version is not a production security product.
