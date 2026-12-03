"""Regression guard for the deliberately small public Actions surface.

All source-specific investigation scripts remain runnable locally where supported.
Removing an old YAML file must not silently restore a third-party media job.
"""

from __future__ import annotations

import unittest
from pathlib import Path

WORKFLOWS = Path(__file__).resolve().parents[1] / ".github" / "workflows"
EXPECTED = {
    "ci.yml",
    "download-manga.yml",
    "bulk-manga.yml",
    "publication-metadata.yml",
    "mangakatana-private-bulk.yml",
}


class ActiveWorkflowInventoryTests(unittest.TestCase):
    def test_only_supported_workflows_remain(self):
        actual = {p.name for p in WORKFLOWS.glob("*.yml")}
        actual.update(p.name for p in WORKFLOWS.glob("*.yaml"))
        self.assertEqual(actual, EXPECTED)

    def test_no_automatic_historical_media_retry_triggers(self):
        for path in WORKFLOWS.glob("*.yml"):
            with self.subTest(workflow=path.name):
                self.assertNotIn("workflow_run:", path.read_text(encoding="utf-8"))

    def test_approved_licensed_jobs_are_not_disabled(self):
        for name in ("download-manga.yml", "bulk-manga.yml"):
            with self.subTest(workflow=name):
                content = (WORKFLOWS / name).read_text(encoding="utf-8")
                self.assertIn("peppercarrot", content.lower())
                self.assertNotIn("if: ${{ false }}", content)

    def test_private_bulk_is_manual_and_never_publishes_media(self):
        content = (WORKFLOWS / "mangakatana-private-bulk.yml").read_text(encoding="utf-8")
        self.assertIn("  workflow_dispatch:", content)
        self.assertIn("github.event.repository.private == true", content)
        self.assertIn("runs-on: [self-hosted, Windows, manga-private]", content)
        self.assertIn("needs: preflight", content)
        self.assertIn("persist-credentials: false", content)
        self.assertIn("scripts.local_url_manga_bulk", content)
        for forbidden in ("upload-artifact", "contents: write", "  pull_request:", "  push:", "  schedule:"):
            self.assertNotIn(forbidden, content)

    def test_ci_runs_on_main_and_pr_not_every_feature_push(self):
        content = (WORKFLOWS / "ci.yml").read_text(encoding="utf-8")
        self.assertIn("branches: [main]", content)
        self.assertIn("  pull_request:", content)
        self.assertNotIn("'feature/**'", content)
        self.assertNotIn("feature/m3-peppercarrot-licensed-episode", content)
        self.assertNotIn("feature/m5-allowlisted-bulk-registry", content)


if __name__ == "__main__":
    unittest.main()
