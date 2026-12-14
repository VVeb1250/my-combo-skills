# Wayfinding: map a large uncertain question space

**Use when:** the open questions and their dependencies no longer fit in working context. Not ordinary implementation planning; a small clear frontier needs no map.

## Chart

Existing map or frontier needed → read the selected `.combo/work/<work>/WORK.md` or tracker and its owner pointers.
1. Ground the destination, scope and exclusions, constraints, freedom and settled decisions. Scan broadly before deepening one branch.
2. In the same work map keep: settled-decision pointers; sharp open questions with owner, prerequisite and what would resolve them; blocked questions; in-scope **fog** (not yet formulable); exclusions with reasons.
3. Questions are not tasks: no tickets from fog, no new tracker, no session quotas, no parallel agents. Store each detail once; split only for independent readers or recovery.

## Work the ready frontier

Recommend the next ready question by consequence, dependency, information gain and cost. Decide delegated choices and ground facts yourself.
- Discriminating empirical question → [experiment](experiment.md): return the observed result
- Consequential user choice → [intent](../core/intent.md): resolve it or block the dependency
- Material knowledge gap → [expertise](expertise.md)
- An operation is a prerequisite → [capability](capability.md)
- Human-only access or action is a prerequisite → [human-assisted](human-assisted.md): state the precise action and blocker

A material decision, a new sharp question, changed fog or dependencies, or changed scope → update the same `.combo/work/<work>/WORK.md` and canonical pointers: patch the semantic owner, replace resolved detail with a gist and link, promote newly sharp questions out of fog, remove stale obligations. Keep distant fog coarse.

## Done when

You return the ready frontier and its limits to the caller; work schedules. An empty frontier does not prove there is no fog; focus judges expensive commitments. Reversible authorized work can proceed despite unrelated uncertainty. Design-only ends with grounded design and remaining uncertainty, not an implied build.

## Example

A multi-session RTS terrain design: sharp question "when is riverbed geometry final?"; blocked "crossing placement" until that is answered; fog "local bank treatment and assets". No implementation plan until the sharp question is settled.
