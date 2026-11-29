# GitHub Actions: maintained workflows

**Current inventory (29 November 2026): four workflows.** Keep Actions for repeatable engineering tasks, not one-time title investigations.

| Workflow | Purpose | Trigger |
| --- | --- | --- |
| [CI and Security Verification](../.github/workflows/ci.yml) | Synthetic Python 3.12 Windows/Linux tests, lint, dependency audit and Retriever-to-Controller candidate contract | Pull requests, pushes to `main`, optional manual dispatch |
| [Single Manga Download](../.github/workflows/download-manga.yml) | Licensed Pepper&Carrot Episode 26 verified export | Manual dispatch |
| [Bulk Manga Download](../.github/workflows/bulk-manga.yml) | Allowlisted licensed download planner, per-job verification and metadata receipts | Manual dispatch |
| [English Manga Publication Metadata Audit](../.github/workflows/publication-metadata.yml) | Metadata-only 11-title source/cover-reference reports, no third-party artwork download | Manual dispatch; historical feature branch trigger |

## 29 November 2026 cleanup

- Removed 31 one-off, retired or quarantined workflow definitions, including 10 historical third-party media/retry workflows which were already disabled. Their earlier code and execution records remain in Git history.
- Removed two defunct branch-specific PR-only CI jobs. CI no longer duplicates feature-branch push and pull-request runs. Superseded in-progress PR revisions are cancelled by concurrency grouping.
- Replaced the quarantine check that expected disabled legacy files with an exact supported-workflow inventory regression test.
- Retained locally runnable acquisition/import, recovery and integrity-checking modules, tests, Windows launchers, source reports and Controller handoff artefacts. Removing a YAML file never means deleting private owner data or verifying a manga as complete.
- At the audit, GitHub reported 488 historical Actions runs. Removing workflow YAML **does not delete run history or artefacts**. Old runs may still appear in Actions until explicitly deleted/expired; keep recent Horimiya evidence and any irreplaceable recovery receipts until transferred and verified.
- Old feature branches are historical worktrees, not live workflows on `main`; they have not been force-pushed or deleted. Do not automatically prune the recent `ops/horimiya-owner-encrypted-20261129` branch without independently validating its handoff.

## Operational rules

Do not add one workflow for every title, source experiment or one-off batch. Use an existing generic manual workflow or a local CLI. New public media publication requires independent licence review. Preserve reproducible tests in CI rather than branch-specific jobs. A workflow badge alone does not establish full media acquisition, English language, upload or rights. Source-specific findings belong in relevant docs or issues, not permanent Actions YAML.

For the historical quarantine and its retired workflow names, see [the preserved audit record](LEGACY_MEDIA_WORKFLOW_QUARANTINE.md).
