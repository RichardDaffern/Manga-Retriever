# GitHub Actions: maintained workflows

**Current inventory: five workflows (four public-safe workflows and one private-only dispatch template).** Keep Actions for repeatable engineering tasks, not one-time title investigations.

| Workflow | Purpose | Trigger |
| --- | --- | --- |
| [CI and Security Verification](../.github/workflows/ci.yml) | Synthetic Python 3.12 Windows/Linux tests, lint, dependency audit and Retriever-to-Controller candidate contract | Pull requests, pushes to `main`, optional manual dispatch |
| [Single Manga Download](../.github/workflows/download-manga.yml) | Licensed Pepper&Carrot Episode 26 verified export | Manual dispatch |
| [Bulk Manga Download](../.github/workflows/bulk-manga.yml) | Allowlisted licensed download planner, per-job verification and metadata receipts | Manual dispatch |
| [English Manga Publication Metadata Audit](../.github/workflows/publication-metadata.yml) | Metadata-only 11-title source/cover-reference reports, no third-party artwork download | Manual dispatch; historical feature branch trigger |

| [MangaKatana Bulk Download (private runner)](../.github/workflows/mangakatana-private-bulk.yml) | Owner-authorised numbered chapter batches, private disk only | Manual dispatch in private repository copy |

## Private bulk runner setup

The owner reports receiving bulk-download approval. Keep the permission evidence outside Git; verify it covers the selected English artwork and retention. This workflow refuses execution in a public repository. Import the code into an owner-controlled **private repository** (not a public fork), register a dedicated Windows self-hosted runner labelled `manga-private`, install Python 3.12 and the reviewed pinned `manga-downloader` v25.3.0 executable on its PATH. Create a private output folder outside the checkout and set repository Actions variable `MANGA_OUTPUT_ROOT` to its absolute path. Never attach this runner to the public repository. Restrict access to the private repository and runner.

Dispatch on the default branch with the selected supported slugs and rights acknowledgement. Start with `pilot`, review English pages, then select `full` and confirm English review. Two workers process numbered chapters in batches of 20; validated existing batches are reused on reruns. Chapter zero, fractional extras and completeness require separate reconciliation. The workflow publishes no media artefacts, does not commit anything and never writes to Hugging Face. A public dispatch fails preflight before allocating the private runner. No live downloads are required for CI.

## 29 November 2026 cleanup

- Removed 31 one-off, retired or quarantined workflow definitions, including 10 historical third-party media/retry workflows which were already disabled. Their earlier code and execution records remain in Git history.
- Removed two defunct branch-specific PR-only CI jobs. CI no longer duplicates feature-branch push and pull-request runs. Superseded in-progress PR revisions are cancelled by concurrency grouping.
- Replaced the quarantine check that expected disabled legacy files with an exact supported-workflow inventory regression test.
- Retained locally runnable acquisition/import, recovery and integrity-checking modules, tests, Windows launchers, source reports and Controller handoff artefacts. Removing a YAML file never means deleting private owner data or verifying a manga as complete.
- In subsequent targeted housekeeping, **364 completed, artefact-free CI runs from before 23 November 2026** were deleted using the GitHub Actions API. The observed Actions run count fell from 488 at the initial audit (temporarily 492 after the first clean-up PR and maintenance triggers) to **130 at final verification**. Other historical workflow runs and media/recovery artefact records were deliberately retained. Removing workflow YAML alone does not delete run history.
- **55 previously merged branches** were removed after checking each branch head against its exact already-merged PR head, no open PR and no protection. The temporary housekeeping branch was then deleted. Four branches remain: `main`, `ops/horimiya-owner-encrypted-20261129`, `docs/horimiya-source-eligibility-20261128` and `feature/five-existing-cover-bundle-20261120`. These last three were retained because they contain recent or not independently proven redundant work.

## Operational rules

Do not add one workflow for every title, source experiment or one-off batch. Use an existing generic manual workflow or a local CLI. New public media publication requires independent licence review. Preserve reproducible tests in CI rather than branch-specific jobs. A workflow badge alone does not establish full media acquisition, English language, upload or rights. Source-specific findings belong in relevant docs or issues, not permanent Actions YAML.

For the historical quarantine and its retired workflow names, see [the preserved audit record](LEGACY_MEDIA_WORKFLOW_QUARANTINE.md).
