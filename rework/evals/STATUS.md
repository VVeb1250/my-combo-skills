# Evidence status

**Current I5 candidate:** see [I5 observed checks](I5.md) and [integration audit](INTEGRATION-AUDIT.md). Reconstructed the complete 61-file PR18 `rework/` subtree with exact Git tree identity; baseline and integrated candidate pass the unchanged seven-test suite. Commander public fixture passes five tests. Full repository/installer, native activation/compaction and matched agent acceptance remain pending. No installed release. The older results below are historical.

**Post-I5 targeted fidelity delta:** see [targeted review](TARGETED-FIDELITY.md). This is source review and proposed distinguishing cases, not additional agent, installer or behavioral test evidence. I5 results apply to the earlier revision; rerun affected checks before release.

**Post-I5 automation and evaluation fidelity delta:** see [automation review](AUTOMATION-FIDELITY.md). Targeted source comparison and proposed controls only; the prior structural and native evidence has not been rerun on this delta.

**Whole-system AX refinement:** see [AX refinement review](AX-REFINEMENT.md). Policy, navigation and selected method interfaces were refined against the current prompt corpus; proposed scenario checks and source-level observations are not measured agent behavior. Re-run existing suites and native/matched evaluation against the exact new revision.

**Process-guided execution refinement:** see [process interface review](PROCESS-INTERFACE.md). This supersedes the previous routing-first agent-facing interface, not the underlying four-loop design. Source review and static checks only; no new native/behavioral results.

**Brownfield onboarding delta:** [onboarding evaluation cases](BROWNFIELD-INIT.md) define the scope, distinguishing controls and unverified behavior. Metadata and installation regression coverage are extended; no fresh native or behavioral acceptance is claimed.

## Historical evidence

Candidate checks: `python -B -m unittest discover -s rework/tests -v` passed (7 tests), including metadata, local links, method discoverability, static recovery hook command, selective technique discovery/no legacy catalog dependency, and baseline oracle discrimination. First pass rejected a semicolon in the static echo command; removed it, reran the check. Public fixture baseline: `cd rework/evals/fixtures/commander && python -B -m unittest discover -s tests -v` passed (5 tests). Independent oracle baseline passes and smoke/threshold target phases reject the unchanged baseline. The oracle also accepts synthetic corrected variants and rejects a manual-order regression. This is not a live agent result or host hook delivery test.

At PR #17, candidate integration is implemented in the existing installers and explicit manifests; migration, rollback, drift protection and shared-policy tests exist in `tests/test_rework_integration.py`. This is source inspection, not a fresh test result or live installation. Live Codex/Claude behavior, native compaction, Windows hook delivery, selective source coverage, technique ablations and model token consumption remain unverified. See [integration](../INTEGRATION.md).

Behavior refinement: rechecked the v2 snapshot against its published `rework/` tree, then reran the unchanged structural suite (7/7) and Commander baseline (5/5) on the refined candidate. `git diff --check` passed. No added skill entries, dependencies, runtime code or adapter changes. Economy, discovery, shortcut and observability behavior remain untested with actual agents; the pilot is specified in [evaluation](README.md).

PR #17 adaptive task ownership and the follow-up persistent environment integrity refinement are candidate behaviors. Their scenario descriptions are not test results. No fresh repository suite, installer run or matched live-agent evaluation is claimed for this follow-up.
