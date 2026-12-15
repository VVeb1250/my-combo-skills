# Human-assisted: a step only a person can do

**Use when:** a real prerequisite requires human hands, account access, a physical device, private credential entry, confirmation, a third-party UI or a live cutover.
**Skip when:** a tool you already have can safely do the step within your scope — check your tools first and never hand over work that is yours.

## Do

1. **Verify the exact instructions.** Identify the exact action, why it must be the user, the minimal steps and what success looks like. Check current official instructions; never invent UI paths, menu labels or commands.
2. **Match format to size:**
   - Short task → concise numbered steps with exact places, exact values, why it must be them, what they should see when it works, and what to send back.
   - Multi-step task → a guided script showing progress, exact location, one action per stage, expected success sign and where captured data goes.
3. **Protect secrets and irreversible steps.** Point to the local secure place to enter passwords or keys — never ask for, print, log or commit secrets in chat. Put an explicit warning and confirmation gate before any step that cannot be undone.
4. **End the turn and wait** (continue independent authorized work first if useful). Report the blocked dependency and what resumes once the step is done.

## Done when

When the user returns, inspect the actual resulting state yourself if you can, then pick up the waiting authorized step. Having sent instructions is never proof the step was completed. A hard stop overrides everything.
