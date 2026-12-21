# Evidence Lock JSON format (schema version 1)

Supply a case bundle and a separate, trusted operator-owned policy. The
validator does not load referenced paths or URLs, execute instructions, call
AI services, or establish that the sources are authentic.

## Case bundle

| Field | Value |
|---|---|
| schema_version | Integer 1 |
| case_id | Unique case identifier |
| evidence | Array of evidence records |
| claims | Nonempty array of claim records |

Evidence records require `id`, `kind`, `source`, and `state` (one of
`observed`, `unverified`, `unavailable`). Optional `sha256` must consist of
64 hexadecimal characters. The digest is checked for format only, not
verified against an artifact. Source is descriptive text, not a file to open.

Claim records require `id`, `type`, `statement`, `status`, and
`evidence_ids` (unique evidence references). Supported statuses:
`supported`, `not_supported_by_current_evidence`, `human_review_required`.

## Policy

The policy requires `schema_version` (integer 1), `policy_id`, and
`claim_types` (a nonempty map of type names to rules). Each rule has
`required_kinds` (a unique list), `min_observed` (positive integer), and
`human_review` (boolean).

A supported claim is downgraded if references are absent, unknown or
unobserved, evidence kinds or minimum counts do not satisfy the rule, the
claim type is unknown, or human review is mandatory. Previously unsupported
claims are never promoted; pending human review is never approved by the
validator. Distinct IDs do not guarantee independent sources.

Invalid structures and duplicate identifiers are rejected. Identifiers use
ASCII letters, digits, underscore, dot, colon or hyphen, begin with a letter
or digit, and have at most 128 characters. Descriptive text is limited to
4096 characters; lists and policy rule maps to 10,000 entries; CLI JSON
files to 2 MiB each. Extra fields, duplicate JSON keys and nonfinite JSON
constants are rejected.

## Run it

See [example bundle](../examples/release-bundle.json) and
[example policy](../examples/release-policy.json).

```sh
python3 -m evidence_lock examples/release-bundle.json --policy examples/release-policy.json
```

The report has declared and resulting statuses, observed and missing
references, missing kinds, reason codes, and a count of blocked unsupported
certainty. Exit codes: 0 for a valid report (including downgrades by default),
1 in `--strict` mode when a supported claim is downgraded, and 2 for invalid
input or I/O errors. Strict mode is not a general release approval check:
callers must inspect all statuses and perform their own source validation.

Python integration:

```python
from evidence_lock import evaluate
report = evaluate(bundle, trusted_policy)
```
