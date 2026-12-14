# Maintenance: install, migrate, roll back

**Use when:** an authorized install, migration or rollback of a Combo profile.

## Do

1. Inspect actual host capabilities, manifests, profile paths, current version, compatibility, permissions and how to recover. Safe migration baseline or rollback reference needed → [git](git.md).
2. Preserve other instructions, models, credentials, permissions, memory settings and unrelated configuration. Never silently replace the active default profile or overwrite a project's generated index.
3. Use the existing transactional installer: plan, apply with receipt and backup, verify, roll back on drift. Test in a disposable home first.
4. Verify links, packaging, discovery and actual native load and behavior where possible. Keep source checks, installation success and behavioral proof as three separate claims. Compatibility, installation or activation claim needs evidence → [evidence](../core/evidence.md).

## Done when

You report the exact change, receipt and actual result, or the blocker. Stop at design-only, review-only or a blocked prerequisite; nothing activates implicitly.
