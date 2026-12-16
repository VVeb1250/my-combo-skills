# Current Combo design | v2.13 candidate

Read [WORK.md](WORK.md) for active question, authority, blockers and what is installed. The [agent-facing pages](skills/combo/SKILL.md) are kept byte-identical to `focus/`; the [authored graph](graph.json) describes their routes. Historical proposals are rationale, not competing current specifications.

## Purpose and governing relationship

Enable intelligence rather than prescribe intelligence: develop shared understanding of intended outcome, discover the quality drivers and consequential uncertainties of this particular work, and utilize relevant capabilities with freedom within actual authority. Process is a means. Storm Passage is a reference for diagnosing focus problems, not a one-shot support or interaction-count requirement. Co-design, research, experiments and review are used where valuable; actual human decisions and long-running collaboration remain first-class.

A governing quality question can couple several areas (e.g. game feel links physical response, audio, motion and input). Area processes are optional working maps, not phases. A meaningful result changes the outcome or knowledge needed to reach it; merely switching tools or files does not transfer focus.

## How the agent decides what to do

- [Entry](skills/combo/SKILL.md) respects current authority, reads relevant existing project context, and takes a known bounded route directly. When context is inadequate for a consequential decision, [focus](skills/combo/core/focus.md) constructs only decision-changing context: drivers, phenomena, relationships, applicable expertise, alternatives, observation and residual uncertainty. It is not a mandatory controller or blueprint stage.
- [Work](skills/combo/core/work.md) coordinates meaningful results and dependencies, not local actions. It uses the current governing question and available evidence to choose next commitment. [Wayfinding](skills/combo/shared/wayfinding.md) maps large evolving decision spaces; preserve sharp open/blocked questions and in-scope fog. [Intent](skills/combo/core/intent.md) owns authority; [grilling](skills/combo/shared/grilling.md) resolves consequential human-owned choices, with explicit grilling requiring actual shared understanding before acting. The agent investigates facts and decides delegated choices.
- Sufficiency is relative to the next commitment: challenge material assumptions and alternatives before expensive decisions; reversible delegated exploration can proceed provisionally. A useful context may already exist; no forced interview, all-area pass or full project closure.
- Local methods and specialist techniques support the current question and return evidence/limits to the actual caller. Forward progression stays within caller scope; same-question reciprocal calls must not recurse. Expertise includes opportunity beyond basic working solutions, capability means actual creation/observation leverage, and evidence includes integrated outcome as well as independent mechanism checks.

See [Adaptive Focus](ADAPTIVE-FOCUS.md) and [Decision Frontier](DECISION-FRONTIER.md) for design rationale and desk examples, not a second runtime contract.

## Rules from complaints and visible state

**Problem.** The user could not tell which parts of a piece were still a draft and which were safe to build on, and neither could the agent. Past map work shows why a better stage label alone would not help. The user said water looked wrong; the agent raised river banks to hold it, its checks passed, and it reported the fix as done. The next generator again had rules that raised ground to hold water, and the user again found bulging ground. It ended only when the rule itself was written down (ground is never raised to hold water) and given a check. A later report still called every map passing while one water balance was off by 6% against a written limit of 2%, because an easier measure had replaced it.

**Decision.** A complaint starts a search for the rule, not for the spot. [Specification](skills/combo/shared/specification.md#when-the-user-says-something-is-wrong) owns how a rule is found, written and confirmed. [Work](skills/combo/core/work.md) owns the per-part state, which is read from rules and reuses `active`, `verified` and `accepted`. [Evidence](skills/combo/core/evidence.md) reports by rule and treats an easier substitute measure as a failed rule. The trigger sits in POLICY and SKILL because it is something the user visibly does, unlike "this is still a prototype", which the agent would have to judge.

**Alternatives set aside.**
- *Five stages from talk to final:* mixed what the user is asking for now (talk, try something) with how solid a part is, and let the agent declare its own stage.
- *Playing back the finished picture before each edit:* depends on the agent noticing that readings differ, and leaves nothing behind that the user can check later.

**Known weak points.** A first rule can be too shallow; attacking the sentence and its check, then deepening on a second complaint, is the countermeasure. Rules judged by eye wait for the user. Nothing here has been run with an agent yet.

## Prompt and AX design

The entry separates requested scope/mode, grounding, known local action and optional area maps. Explicit contract drafting has a direct spec route; general design does not automatically require a contract. Work schedules meaningful results; focus owns decision-relative sufficiency; wayfinding maps large evolving uncertainty. Local calls do not grant the callee's whole progression, and a coordinating caller receives its assigned result before scheduling another. Known specialist questions use direct techniques rather than expertise discovery detours. Common core prompts are compact; specialist depth remains at its local owner. v2.10 places conditional routes in the section where their decision arises (scope/state, discovery, resolution, observation/reconciliation, persistence/close), with a short condition → concrete MD or record → expected result. Known leaves bypass area maps; headings are navigation, not required stages. The graph is a review inventory, not a runtime router. See [AX-REVIEW.md](AX-REVIEW.md#v210-decision-local-navigation-and-compaction) for the current source audit and remaining evidence limits.

## Project documentation and recovery

[Living documentation](DOCUMENTATION.md) owns the proposed authoring and navigation design. Intended design, grounded knowledge, mutable work and actual artifacts are distinct owners. Build connected mental models and semantic discovery cues, not transcripts; write as understanding changes, preserve accepted vs draft, trace affected consumers when a premise changes, and ground material knowledge in actual evidence. Existing specs and knowledge remain the primary indexed kinds. Use native owners where already authoritative. Stable generated index and mutable work shelf have distinct lifetimes. [Continuity](skills/combo/environment/continuity.md) restores actual state and the current question, not a fresh interview; never infer approval from saved text. Knowledge gardening happens at use when evidence or reader friction warrants correction, consolidation, re-routing or retirement; preserve unique constraints, authority and evidence. It is not a default retro or separate lifecycle. No new storage service or mandatory record per action.

## Boundaries and verification

Keep prior engineering correctness, independent evidence, causal repair, legitimate constraints, gardening, interruption and hard-stop behavior. One main agent by default. Runtime packaging, legacy parity and native activation remain pending; static graph/link checks do not establish agent outcome. Current graph contains 59 nodes and 263 explicit edges (52 file owners, 6 project-record nodes, exit). No new runtime MD in v2.7-v2.10. [Evaluation plan](EVAL-PLAN.md) covers proposed controlled comparisons, including document comprehension and semantic drift. Do not claim improved quality or cost before evidence.

## Historical design rationale

- [v2.2/v2.3 authoring and behavior review](BEHAVIOR-REVIEW.md): simplified routing, restored specialist precision and deepened area behavior.
- [v2.4 Adaptive Focus](ADAPTIVE-FOCUS.md): shift from area-first to quality-driver-first.
- [v2.5 Decision Frontier](DECISION-FRONTIER.md): context sufficiency and Matt-inspired discovery/grilling.
- [v2.6-v2.8 documentation](DOCUMENTATION.md): living owners, authoring and reconciliation.
- [Prior DESIGN.md snapshot](https://github.com/VVeb1250/my-combo-skills/blob/1dc40f4942d468b0a757ab7d7a9ea117e25c3727/.combo/work/outcome-focused-process/v2/interface/DESIGN.md): historical change log before this consolidation. [v2.1 graph](../graph/INDEX.md) is historical comparison.
