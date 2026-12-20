"""Regression tests for the dependency-free, read-only DFIR prototype."""
import csv
import importlib.util
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "scripts" / "run_evidence_locked_agent.py"
spec = importlib.util.spec_from_file_location("evidence_agent", SOURCE)
agent = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = agent
spec.loader.exec_module(agent)


class EvidenceLockTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.case = Path(self.temp.name) / "case_data"
        shutil.copytree(ROOT / "case_data", self.case)
        self.original = agent.CASE_DIR
        self.addCleanup(setattr, agent, "CASE_DIR", self.original)
        agent.CASE_DIR = self.case

    def claims(self):
        return {claim.claim_id: claim for claim in agent.build_claims()}

    def replace(self, file, old, new):
        path = self.case / file
        source = path.read_text()
        self.assertIn(old, source)
        path.write_text(source.replace(old, new), encoding="utf-8")

    def test_packaged_case_and_manifest(self):
        before = agent.source_manifest()
        claims = list(self.claims().values())
        score = agent.score_claims(claims)
        self.assertEqual(score["claims_correct"], 5)
        self.assertEqual(score["false_confident_supported_claims"], 0)
        self.assertEqual(score["unsupported_claims_blocked"], 1)
        self.assertEqual(before, agent.source_manifest())
        self.assertEqual(len(before), 6)

    def test_benign_word_does_not_prove_malware(self):
        with (self.case / "endpoint_processes.csv").open("a", newline="") as handle:
            csv.writer(handle).writerow(["ev-benign-word", "2026-05-19T12:07:20Z", "synthetic-host", "test-user", "1001", "Microsoft Word", "launchd", "Word", "Unrelated editor; no suspicious execution evidence"])
        self.assertEqual(self.claims()["claim-malware-executed"].status, "not_supported_by_current_evidence")

    def test_opening_attachment_does_not_prove_malware(self):
        with (self.case / "endpoint_processes.csv").open("a", newline="") as handle:
            csv.writer(handle).writerow(["ev-open-doc", "2026-05-19T12:07:20Z", "synthetic-host", "test-user", "1002", "Microsoft Word", "launchd", "Word Direct_Deposit_Update.docm", "Document opening only"])
        self.assertEqual(self.claims()["claim-malware-executed"].status, "not_supported_by_current_evidence")

    def test_reputation_mismatch_blocks_suspicious_claim(self):
        self.replace("attachment_hashes.csv", "suspicious_macro_document", "benign")
        claims = self.claims()
        self.assertEqual(claims["claim-suspicious-attachment"].status, "not_supported_by_current_evidence")
        self.assertEqual(claims["claim-browser-download"].status, "not_supported_by_current_evidence")

    def test_hash_mismatch_blocks_claim(self):
        self.replace("attachment_hashes.csv", "5f70bf18", "00000000")
        self.assertEqual(self.claims()["claim-suspicious-attachment"].status, "not_supported_by_current_evidence")

    def test_download_started_is_not_completed(self):
        self.replace("browser_timeline.csv", "file_saved", "download_started")
        self.assertEqual(self.claims()["claim-browser-download"].status, "not_supported_by_current_evidence")

    def test_unrelated_download_is_not_attributed_to_attachment(self):
        self.replace("browser_timeline.csv", "/Downloads/Direct_Deposit_Update.docm", "/Downloads/other.docm")
        self.assertEqual(self.claims()["claim-browser-download"].status, "not_supported_by_current_evidence")

    def test_no_failed_authentication_means_no_phishing_claim(self):
        self.replace("email_headers.txt", "spf=fail", "spf=pass")
        self.replace("email_headers.txt", "dmarc=fail", "dmarc=pass")
        self.assertEqual(self.claims()["claim-phishing-email"].status, "not_supported_by_current_evidence")

    def test_duplicate_id_is_rejected(self):
        self.replace("attachment_hashes.csv", "ev-hash-001", "ev-email-001")
        with self.assertRaisesRegex(ValueError, "duplicate evidence ID"):
            self.claims()

    def test_missing_id_is_rejected(self):
        self.replace("attachment_hashes.csv", "ev-hash-001", "")
        with self.assertRaisesRegex(ValueError, "missing or invalid evidence ID"):
            self.claims()

    def test_no_fabricated_network_or_approval_reference(self):
        claims = self.claims()
        self.assertEqual(claims["claim-phishing-email"].evidence_ids, ["ev-email-001"])
        self.assertEqual(claims["claim-endpoint-isolation"].status, "human_review_required")
        self.assertEqual(claims["claim-endpoint-isolation"].evidence_ids, [])

    def test_unknown_network_fixture_fails_closed(self):
        (self.case / "network_observations.json").write_text(json.dumps({"status": "provided", "observations": [{"evidence_id":"ev-not-validated"}]}))
        with self.assertRaisesRegex(ValueError, "absent network-evidence fixture"):
            self.claims()

    def test_cli_on_clean_copy_writes_only_derived_outputs(self):
        root = Path(self.temp.name) / "fresh"
        (root / "scripts").mkdir(parents=True)
        shutil.copy2(SOURCE, root / "scripts" / SOURCE.name)
        shutil.copytree(self.case, root / "case_data")
        before = {p.name: p.read_bytes() for p in (root / "case_data").iterdir() if p.is_file()}
        result = subprocess.run([sys.executable, str(root / "scripts" / SOURCE.name)], capture_output=True, text=True, check=True)
        after = {p.name: p.read_bytes() for p in (root / "case_data").iterdir() if p.is_file()}
        self.assertEqual(before, after)
        self.assertIn("exact_status_accuracy=1.0", result.stdout)
        score = json.loads((root / "reports" / "accuracy-report.json").read_text())
        self.assertEqual(score["false_confident_supported_claims"], 0)


if __name__ == "__main__":
    unittest.main()
