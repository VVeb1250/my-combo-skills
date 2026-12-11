# Integration and migration

Candidate files remain in `rework/`; the default manifests still install the legacy pack. Use the explicit candidate manifests below for both initial installation and later updates. Behavioral pilot evidence is scoped to the evaluated tasks; it does not establish universal improvement. The v2 historical snapshot is `8de6a2e579ed2ec383a9d02316c05574d5289c27`. The current behavior rework is a candidate delta on PR #18 `30c5ba8e8811b5f495366d8f21f2042f6dc1a011`; see [integration audit and I5 frontier](evals/INTEGRATION-AUDIT.md). It preserves the same native package layout and does not change default installation.

## Isolated installer integration

The existing installers accept the candidate manifests without changing default installation. They use the candidate skill sources and common policy, preserve unrelated plugin settings, recognize legacy owned paths for retirement, and retain transactional receipts. Test migration, drift rejection and rollback with `python -B -m unittest discover -s tests -p test_rework_integration.py -v`. Use a disposable home for CLI plans:

```text
python scripts/setup.py plan --home <disposable-home> --manifest rework/install-manifest.json
python scripts/setup-claude.py plan --home <disposable-home> --manifest rework/claude-install-manifest.json
```

The Codex home needs `.codex/config.toml`. The installer keeps backups and rejects owned-file drift; it does not establish native discovery or behavioral quality. Live host migration and behavioral acceptance remain gated by the checks below.

Candidate installation retains existing managed disabled-skill settings and installs the project knowledge helper for existing callers. The helper delegates schema 3 reads to the frozen implementation from commit `672b8cb`; an explicit `index` command migrates to schema 4. Installation and read commands do not rewrite project knowledge. The helper is a compatibility bridge while projects still depend on it.

## Existing owners to preserve

Base main `0cce09648496f96d67abb3b2da80b77774d520c6`; PR #15 head `5804b4def85566713752e34bed841fbc290bfa88` is open/draft. Use the exact current checkout, inspect status and existing staged work, retain PR #15 architecture recovery decisions; do not overwrite it or merge automatically. The current patch modifies and adds files under `rework/`; old additive patches are not the current baseline.

- Current Codex `install-manifest.json`, `scripts/setup.py`, `scripts/verify_install.py`, and current Claude `adapters/claude/install-manifest.json`, `scripts/setup-claude.py`: adapt existing ownership, backup/receipt, preservation and rollback mechanisms, not a new installer.
- Preserve legacy specialist/reference material, licenses and curation provenance in source history during migration, not as required active runtime material. The new technique shelf replaces the default lookup into `skills/combo/specialists/` and `skills/combo/references/library/`. Check external consumers and unique domain capability before retiring old installed files; preserve user-owned modifications. Review upstream material selectively against demonstrated gaps, not an exhaustive rewrite of the 331-reference inventory.
- Inspect both host manifests and overrides. Replace the old active primary entries with the candidate entry set only in an isolated integration branch; retain subcombo roles, native tools and access to historical provenance; do not ship the legacy shelf by default. Preserve explicit stop boundaries in legacy command migrations; remove old entry discovery rather than install both packs. Do not rewrite unrelated preferences or disable unrelated plugins as a side effect.
- Old scripts/tests/CI may refer to `workflows`, shared context synchronization or `project_kb.py`. Update callers and corresponding checks in the same integration slice. Preserve existing project `.combo` docs and evidence; new wiki does not depend on compiler. Audit consumers before retiring the compiler, generated index and legacy metadata, and leave migration support as long as necessary. Do not delete legacy project data automatically.

## Behavior refinement boundary

Keep the behavior pack independent of optional AI interfaces. No new entries, dependencies, wrappers, hooks or installer-managed third-party tools are needed for this refinement. Validate the native baseline and behavior-only comparison before introducing separate interface experiments. Existing project or host tools remain available under existing authority; experimental setup is separately authorized and isolated. Do not treat a useful interface as a reason to bundle it.

## Resume point

1. Apply the combined post-I4 patch on an isolated owned branch at the verified PR18 baseline, or the incremental delta only if the exact I4 state is already present. Inspect actual base, dirty ownership and authorization; run `git apply --check` first. Do not overwrite an existing or divergent candidate.
2. Review source mechanisms that affect candidate behavior and any uncovered domain capability; validate source licenses and provenance before importing material. Review candidate against the accepted design and source synthesis.
3. Verify the already integrated candidate profile with the existing transactional installer, including safe retirement of legacy active routes. Change manifest or tests only for an established incompatibility; verify problem-first technique discovery and safe retirement of legacy installed references; preserve license/provenance and user changes. Use fake homes and inspect exact changed paths/config. Run all applicable baseline and PR 15 tests; don't change tests merely to get green.
4. Validate native skill discovery and cross-directory reference paths on both actual hosts. Opt in to the recovery hook only after version and trust checks. Test standing local permission via the native policy; no auto-enable.
5. Run the [behavior evaluation](evals/README.md), refine cues and packaging, then migrate/release only after acceptance. No model runs or full native installer tests were possible in the container used to author this candidate.

Do not interpret structural checks or fixture oracle checks as behavioral acceptance. Preserve these caveats until actual evidence supersedes them.
