# Onboarding: get to know an existing project

**Use when:** the user explicitly asks to onboard an existing project ("combo-init" / "onboard an existing project").
**Skip when:** doing ordinary day-to-day work — [project](project.md) is enough. If the project was already onboarded and only parts drifted, repair the stale records with [knowledge](knowledge.md) or structure with [gardening](../areas/engineering/gardening.md) instead of starting over. An existing `.combo/INDEX.md` alone does not mean a project is onboarded.

**Hard boundary:** change no product code, dependencies, migrations, refactors, or deployments. Stop when onboarding is done.

## Do

1. **Explore and build a working model.** Confirm the real root, write permission, and existing documents. Read requirements, design docs, trackers, entrypoints, representative code, data and state paths, tests, tools, relevant history, cross-domain relationships, and risky boundaries. Synthesize:
   - purpose, domain, intended outcomes, and what must not break;
   - actual mechanisms, ownership, and why surprising parts exist;
   - current direction, active work, and how people verify changes.
2. **Keep five states strictly apart:**
   - **Agreed:** accepted intent or binding decisions.
   - **Observed:** what current code, data, and files actually do.
   - **Proven:** verified by tests, runs, or primary evidence.
   - **Proposed:** drafts, ideas, or unaccepted options.
   - **Unknown:** missing facts or unsettled choices.
   Existing code and earlier AI comments or notes show what exists today — never what anyone approved.
3. **Stress-test your model.** Pick two or three changes someone is likely to make next. Trace where each belongs, what cross-domain boundaries it touches, and what could break. Actively look for evidence that your model is wrong.
4. **Close only the gaps that matter:**
   - Fact answerable in the repo or primary sources → investigate via [inquiry](../areas/inquiry/PROCESS.md).
   - Unclear what drives quality or next decisions here → [focus](../core/focus.md): return with the governing quality drivers.
   - Claim needs an empirical probe → [experiment](../shared/experiment.md): return with what happened.
   - User-owned gap survives investigation → [intent](../core/intent.md) to sort choices, and [grilling](../shared/grilling.md) when several linked choices need concrete options: return with their answers.
   - Question space is too large or tangled to hold → [wayfinding](../shared/wayfinding.md): return with the next ready question.
   Record postponed questions in `.combo/work/<work>/WORK.md` (or their existing owner). An unavailable stakeholder blocks only claims that depend on them.
5. **Establish routes and grounded records (if authorized to write).** Use [project](project.md) and [knowledge](knowledge.md) to link existing native owners, record confirmed cross-domain relationships, and place confirmed intent in the spec owner. Preserve existing owners and generated files; create no duplicate specs, unrequested migrations, or empty default folders; add only what a later decision needs.
6. **Run the cold navigation test.** Start at `.combo/INDEX.md` as someone who was not here and answer five questions traced directly to primary sources:
   - Which part owns this mechanism?
   - Is this a binding rule (`agreed`) or just how code currently behaves (`observed`)?
   - What else breaks across domains if I touch this?
   - How do I check a change faithfully?
   - How do I resume active work?
   Fix every signpost that misleads.

## Example

- **Wrong:** summarize the codebase, call an undocumented legacy retry fallback "intended behavior", duplicate `docs/spec.md` into `.combo/specs/`, and clean up a messy helper file along the way.
- **Right:** link `docs/spec.md` in `.combo/INDEX.md`, record the retry fallback in `.combo/knowledge/` as `observed` (not `agreed`), ask the user whether it is required, touch zero product files, and confirm a cold reader can reach both the owner and open question from the index.

## Done when

A cold reader can navigate from `.combo/INDEX.md` to primary owners, settled decisions, verification paths, and open questions. Report what you created or linked, what passed the cold test, what you could not check, and what remains `unknown` or undecided. If an unresolved gap makes future changes unsafe, state that onboarding is incomplete. Stop here.
