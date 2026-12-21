"""Pure validation of declared evidence links and operator-selected claim policy.

This checks traceability and declared policy, not the truth or provenance of the
evidence itself. Input is data: no source paths are opened or commands executed.
"""
from __future__ import annotations

import re
from typing import Any

STATUSES = {"supported", "not_supported_by_current_evidence", "human_review_required"}
STATES = {"observed", "unverified", "unavailable"}
ID = re.compile(r"[A-Za-z0-9][A-Za-z0-9_.:-]{0,127}\Z")
DIGEST = re.compile(r"[0-9a-fA-F]{64}\Z")
MAX_ITEMS = 10_000


class ValidationError(ValueError):
    """Malformed or ambiguous input. No validation result should be trusted."""


def _object(value: Any, label: str, required: set[str], optional: set[str] = frozenset()) -> dict:
    if not isinstance(value, dict) or not required.issubset(value) or set(value) - required - optional:
        raise ValidationError(f"{label}: missing required or unexpected fields")
    return value


def _list(value: Any, label: str) -> list:
    if not isinstance(value, list) or len(value) > MAX_ITEMS:
        raise ValidationError(f"{label}: expected list with at most {MAX_ITEMS} items")
    return value


def _text(value: Any, label: str) -> str:
    if not isinstance(value, str) or not value.strip() or len(value) > 4096:
        raise ValidationError(f"{label}: expected non-empty text up to 4096 characters")
    return value


def _identifier(value: Any, label: str) -> str:
    if not isinstance(value, str) or not ID.fullmatch(value):
        raise ValidationError(f"{label}: invalid identifier")
    return value


def _only_unique_ids(value: Any, label: str) -> list[str]:
    ids = [_identifier(item, label) for item in _list(value, label)]
    if len(ids) != len(set(ids)):
        raise ValidationError(f"{label}: duplicate identifier")
    return ids


def _version(value: Any, label: str) -> None:
    if type(value) is not int or value != 1:
        raise ValidationError(f"{label}: schema_version must be 1")


def evaluate(bundle: Any, policy: Any) -> dict:
    """Return a deterministic report; never promote an unsupported claim.

    The operator supplies policy separately from the case bundle. A policy may
    require evidence kinds, a minimum number of distinct observed evidence
    records, and a mandatory human review. Unknown types are not accepted.
    """
    bundle = _object(bundle, "bundle", {"schema_version", "case_id", "evidence", "claims"})
    policy = _object(policy, "policy", {"schema_version", "policy_id", "claim_types"})
    _version(bundle["schema_version"], "bundle")
    _version(policy["schema_version"], "policy")
    case_id = _identifier(bundle["case_id"], "case_id")
    policy_id = _identifier(policy["policy_id"], "policy_id")

    kinds = policy["claim_types"]
    if not isinstance(kinds, dict) or not kinds or len(kinds) > MAX_ITEMS:
        raise ValidationError("claim_types: expected non-empty object")
    rules = {}
    for name, rule in kinds.items():
        name = _identifier(name, "claim_type")
        rule = _object(rule, name, {"required_kinds", "min_observed", "human_review"})
        required = _only_unique_ids(rule["required_kinds"], "required_kinds")
        minimum = rule["min_observed"]
        if type(minimum) is not int or not 1 <= minimum <= MAX_ITEMS:
            raise ValidationError("min_observed: expected positive integer")
        if type(rule["human_review"]) is not bool:
            raise ValidationError("human_review: expected boolean")
        rules[name] = (set(required), minimum, rule["human_review"])

    evidence = {}
    for record in _list(bundle["evidence"], "evidence"):
        rec = _object(record, "evidence record", {"id", "kind", "source", "state"}, {"sha256"})
        identifier = _identifier(rec["id"], "evidence.id")
        if identifier in evidence:
            raise ValidationError("duplicate evidence ID")
        _identifier(rec["kind"], "evidence.kind")
        _text(rec["source"], "evidence.source")
        if not isinstance(rec["state"], str) or rec["state"] not in STATES:
            raise ValidationError("invalid evidence.state")
        if "sha256" in rec and (not isinstance(rec["sha256"], str) or not DIGEST.fullmatch(rec["sha256"])):
            raise ValidationError("invalid supplied sha256")
        evidence[identifier] = rec

    results = []
    seen = set()
    blocked = 0
    claim_records = _list(bundle["claims"], "claims")
    if not claim_records:
        raise ValidationError("claims: at least one claim is required")
    for record in claim_records:
        claim = _object(record, "claim", {"id", "type", "statement", "status", "evidence_ids"})
        identifier = _identifier(claim["id"], "claim.id")
        if identifier in seen:
            raise ValidationError("duplicate claim ID")
        seen.add(identifier)
        claim_type = _identifier(claim["type"], "claim.type")
        _text(claim["statement"], "claim.statement")
        declared = claim["status"]
        if not isinstance(declared, str) or declared not in STATUSES:
            raise ValidationError("invalid claim.status")
        refs = _only_unique_ids(claim["evidence_ids"], "claim.evidence_ids")
        missing_ids = sorted(set(refs) - evidence.keys())
        observed = [r for r in refs if r in evidence and evidence[r]["state"] == "observed"]
        reasons = []
        missing_kinds = []
        rule = rules.get(claim_type)
        if missing_ids:
            reasons.append("unknown_evidence_id")
        if rule is None:
            reasons.append("unknown_claim_type")
        else:
            needed, minimum, human_review = rule
            missing_kinds = sorted(needed - {evidence[ref]["kind"] for ref in observed})
            if missing_kinds:
                reasons.append("required_evidence_kind_missing")
            if len(observed) < minimum:
                reasons.append("insufficient_observed_evidence")
            if any(r in evidence and evidence[r]["state"] != "observed" for r in refs):
                reasons.append("unobserved_evidence_reference")
            if human_review:
                reasons.append("human_review_required")
        status = declared
        if declared == "supported":
            if rule and rule[2]:
                status = "human_review_required"
            elif reasons:
                status = "not_supported_by_current_evidence"
        elif declared == "human_review_required":
            # Human-review requests remain pending rather than being changed by evidence.
            reasons.append("no_automatic_approval")
        changed = declared == "supported" and status != "supported"
        blocked += int(changed)
        results.append({
            "claim_id": identifier,
            "claim_type": claim_type,
            "declared_status": declared,
            "status": status,
            "observed_evidence_ids": observed,
            "unknown_evidence_ids": missing_ids,
            "missing_required_kinds": missing_kinds,
            "reason_codes": reasons,
            "unsupported_certainty_blocked": changed,
        })
    return {
        "schema_version": 1,
        "case_id": case_id,
        "policy_id": policy_id,
        "claims_total": len(results),
        "unsupported_certainty_blocked": blocked,
        "claims": results,
        "boundary": "Checks declared evidence links and operator policy; does not establish factual truth, authenticate artifacts, or authorize actions.",
    }
