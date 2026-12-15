# Maintenance: install, migrate or roll back Combo

**Use when:** the user asks to install, update, migrate, or roll back a Combo profile on a machine.
**Skip when:** the user asked only to edit source files, review, or design (stop before applying any install; nothing activates implicitly).

## Do

1. **Inspect the real machine first.** Check actual hosts, versions, capabilities, manifests, profile paths, current installed version and origin, local edits made since install, compatibility, permissions, and available recovery paths.
2. **Secure a working rollback before changing anything.** Need a safe migration baseline or rollback reference → [git](git.md): return with the pinned reference. Confirm the rollback path works before relying on it.
   - Preserve the user's own instructions, models, credentials, permissions, memory settings, other skills, and unrelated configuration. Never silently replace the active default profile or overwrite a project's generated index.
3. **Show the plan and get explicit go-ahead.** List exactly what will be added, changed, and removed. Replacing the active setup requires the user's clear approval. Stop here if the request was design-only, review-only, or a prerequisite is blocked.
4. **Apply with the existing transactional installer.** Test in a disposable home directory first when possible: plan → apply with receipt and backup → compare installed files against source (packaging, diffs, and every link opens) → roll back on drift.
5. **Verify on each real host.** Open a fresh session on each host and confirm the profile is discovered and loads cleanly. Keep three claims strictly separate:
   - **Files match:** installed files match source and all links resolve.
   - **Host loads:** a fresh host session discovers and opens the skill.
   - **Behavior changed:** the agent actually behaves differently in practice.
   Verify compatibility, installation, or activation claims → [evidence](../core/evidence.md). If a check cannot run, name it and report it as unchecked.

## Example

- **Wrong:** edit `focus/skills/combo/SKILL.md` in the repo, run the installer over the active profile without showing a diff, and report "Combo updated and verified."
- **Right:** inspect the active profile, pin a backup/receipt, show the file diff for go-ahead, test in a disposable home, apply via the installer, verify file parity and fresh-session load, and report behavioral change as unchecked until observed.

## Done when

You report the exact change applied, the receipt/backup and rollback instructions, the status of all three claims (files match, host loads, behavior changed) with what was not checked, or the exact blocker that stopped installation.
