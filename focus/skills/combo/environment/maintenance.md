# Authorized install/migrate/rollback

The objective is the verified installed or recovered state. If a material check cannot run or a prerequisite remains open, report its scope and leave that claim unverified.

For authorized profile install, migration or rollback inspect actual host capabilities, manifests, profile paths, current version, compatibility, permissions and recoverability. Keep baseline and rollback path; do not silently replace active default or overwrite project-generated index. Verify links, packaging, discovery and actual native load/behavior where possible. Separate source checks, installation success and behavioral proof. Record exact change and actual results. Stop at design-only/review-only or blocked prerequisite; no implicit activation.

## At the point of need

- Safe migration baseline or rollback reference required: [environment/git.md](git.md). Inspect and preserve actual state
- Compatibility, installation or activation claim needs evidence: [core/evidence.md](../core/evidence.md). Verify appropriate actual host surface; report limits
