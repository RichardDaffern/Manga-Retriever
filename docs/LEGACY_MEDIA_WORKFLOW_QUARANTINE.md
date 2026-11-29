# Retirement of legacy public third-party manga workflows

**Original quarantine:** 24 November 2026. **Retirement:** 29 November 2026. **Scope:** public `RichardDaffern/Manga-Retriever`. The files listed below were **deleted from `main` through the cleanup PR**, not merely disabled. Historic run records/artifact IDs are not changed by removing workflow files.

## Why the legacy jobs are blocked

A public workflow uploading third-party manga chapter CBZs or images into a GitHub Actions artefact can make copyrighted artwork retrievable outside the intended private library. Earlier executions and owner retention intent are **not** independent redistribution permission. Some old jobs also automatically retry public manga media pipelines. Re-running those workflows risks republishing without current work-specific rights verification.

These jobs were initially disabled with `if: ${{ false }}`. The 29 November housekeeping change removes their obsolete workflow definitions entirely, preventing new runs from current `main`. It does not delete GitHub history, change the historical artifact manifest, revoke previously issued artefacts, change any private Hugging Face data, or alter the independently licensed Pepper&Carrot workflows.

## Removed workflow definitions

| Workflow | Blocked job |
| --- | --- |
| `relife-series.yml` | `download` |
| `relife-download.yml` | `download` |
| `love-so-life-download.yml` | `verified-chapter-batches` |
| `love-so-life-extras-download.yml` | `verify-five-extras` |
| `three-manga-download.yml` | `download-and-verify` |
| `onizuka-recovery-download.yml` | `download-onizuka` |
| `kainushi-available-download.yml` | `verified-partial-source-batches` |
| `relife-auto-recovery.yml` | `retry-failed`, while the metadata-only report job remains |
| `three-manga-recovery.yml` | `automatic-retry` |
| `additional-manga-recovery.yml` | `retry-failed` |

An offline [workflow inventory regression test](../tests/test_workflow_inventory.py) asserts that only the four supported workflows remain and that automated `workflow_run` retry chains are absent. This cannot stop reruns of historical commits; do not use historical-run reruns to restore public manga artefact publication.

## Supported safe alternatives

- For existing historical artifacts, run the [verified private owner-local recovery](HISTORICAL_MANGA_ARTIFACT_RECOVERY.md) on a private computer before their 26–27 November expiry. The new `--audit-only` mode checks metadata without downloading.
- For additional acquisitions, prefer explicitly licensed/creator-provided assets and owner-provided DRM-free files, with per-work rights, actual English page review, original-byte validation, bounded private runs and secure storage.
- The fixed `peppercarrot:26` licence-approved public workflow definitions remain unchanged (manual-dispatch registration has not been independently confirmed). JSON-only metadata and ephemeral technical report workflows are not disabled by this change.
- The Storage Controller alone may take validated, authorised private bundles through its separately approved revision-guarded upload and Library read-back process.

**To restore a removed media workflow:** review the exact title, licence, who owns the translation, permitted redistribution audience, source URL, specific media outputs, workflow publication destination and rights evidence. Prefer a new private, owner-controlled acquisition mechanism rather than re-enabling a public CBZ uploader.
