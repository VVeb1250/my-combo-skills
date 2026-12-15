# Inquiry: answer the question with real evidence

**Use when:** finding out what is true, investigating how a system works, comparing options, analyzing a business decision, or grounding a claim another page relies on.
**Skip when:** the facts are already grounded and the user asked you to build or decide. Research permission never authorizes implementation.

## Do

1. **Frame around the decision.** Pin what someone will decide or understand with this answer: who decides, time window, comparison criteria, what is already known, and what evidence would change the conclusion.
2. **Go to primary sources first.** Check actual data, version-specific official documentation, original studies, or the real codebase and running system (trace real data and control flow — never guess from filenames). Add expert practice and failure reports where useful.
3. **Audit every load-bearing claim.** Keep observation, source claim, inference, contested interpretation and hypothesis apart. Check dates, applicability, methods, incentives, contrary evidence and competing explanations:
   - Five articles quoting one post are still one source.
   - Popularity, citation counts and fluent prose are not proof.
   - Evidence from one domain (such as a human cognitive study) does not prove an effect in another (such as an agent benchmark) without testing it.
4. **Handle conflicts and trade-offs honestly.** When sources disagree, check whether they studied different populations, tasks, versions, definitions or metrics — resolve what you can and report the rest as open. For recommendations, compare real alternatives against the user's actual constraints rather than generic rankings.
5. **Apply domain checks when relevant:**
   - **Business decisions:** reconcile metric definitions, units, population, time range and denominators; show sensitivity where uncertainty flips the choice; verify calculations in code or a spreadsheet.
   - **Productivity work** (organizing tasks, docs or schedules): establish desired state, dependencies, owners and authorized actions; take the smallest native action; inspect the actual resulting state (a draft or suggestion is not execution).
6. **Stop when more sources would not change the answer** (never at an arbitrary count). Resolve remaining blockers locally:
   - Specialist practice or domain expertise gap → [expertise](../../shared/expertise.md).
   - Facts held only by a specific person → [stakeholder](../../shared/stakeholder.md).
   - Conflicting domain terms undermine interpretation → [domain modeling](../../shared/domain-modeling.md).
   - Sources cannot settle an empirical question and a probe is authorized → [experiment](../../shared/experiment.md).

## Example

- **Wrong:** Listing eight blog posts in the order you read them and recommending Option A because most posts praise it.
- **Right:** Leading with Option B for the user's latency budget, citing version 4.2 official benchmarks (direct evidence), noting a similar migration case study (analogical transfer), and flagging cold-start memory under their payload as untested.

## Done when

You lead with the answer, organized by the decision rather than search order, with supporting evidence, the strongest alternative, caveats and open questions. Clearly separate **direct evidence**, **analogical transfer** and **untested proposal**. Never invent a source, quote, number, forecast or stakeholder answer; if a user-owned choice remains, give decision-ready evidence and wait.
- A grounded finding will matter to future work → [knowledge](../../environment/knowledge.md) with source, applicability and limits.
