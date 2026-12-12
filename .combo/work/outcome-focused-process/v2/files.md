# Proposed runtime wiki and migration ownership

All paths below are relative to a proposed next profile root `focus/skills/combo/` (name provisional). It is a replacement candidate, not an overlay on installed Rework. Keep old profile intact until native evidence and approved migration. Every PROCESS.md is a local working map with direct links at point of need; INDEX.md is optional browsing, not required before known path. One canonical owner per responsibility; no duplicated prompt prose in aliases. Every file names trigger, focus, local loop/decision, evidence/exit, relevant conditional links.

```
focus/
  POLICY.md                     # short invariant-only host policy
  skills/combo/
    SKILL.md                    # native bootstrap / direct resume
    core/
      work.md                   # parent outcome, frontier, transfer, invalidation
      focus.md                  # JIT context, local hop/return, stop and integration
      intent.md                 # authority, discovery alignment, settled decisions
      evidence.md               # claim-matching assurance / evidence limits
    areas/
      product/PROCESS.md        # value and assumption loop
      product/discovery.md
      creative/PROCESS.md       # direction, compose, craft loop
      creative/search.md        # exploratory creative thinking, fixation
      creative/direction.md
      creative/composition.md
      creative/craft.md
      experience/PROCESS.md     # scenario or playable experience
      experience/interaction.md
      experience/gameplay.md
      engineering/PROCESS.md    # real software mechanism
      engineering/design.md
      engineering/implementation.md
      engineering/gardening.md
      engineering/architecture.md
      inquiry/PROCESS.md        # research and evidence reasoning
      learning/PROCESS.md       # teach / practice / transfer
    shared/
      experiment.md             # faithful probes, candidate observations
      diagnosis.md              # causal failure across areas
      specification.md          # consequential contracts, approval / scope
      expertise.md              # knowledge/practice discovery across domains
      capability.md             # real operations / observation leverage
      domain-modeling.md
      wayfinding.md
      intake.md
      stakeholder.md
      grilling.md
      human-assisted.md
      delivery.md
      custom-workflow.md
    environment/
      project.md                # bootstrap, ownership, navigation
      knowledge.md              # knowledge I/O and admission
      continuity.md             # checkpoint / recover / interrupt
      git.md
      improvement.md            # causal recurrence, retro, skill authoring
      maintenance.md
    techniques/
      INDEX.md                  # selective problem-first discovery
      [existing verified techniques, selectively rehome/add]
```

## Migration from original Rework
| Old owner | Candidate disposition |
|---|---|
| POLICY.md | rewrite invariant-only; move technical demands into engineering, focus into core, persistence into environment |
| combo-engineering, production, research, learning, diagnose, assurance SKILL.md | replace implicit primary entries with single bootstrap; optional explicit aliases only; retain behavior in actual owner |
| combo-wiki/retro/author/maintain | explicit aliases or direct operations, no duplicate control |
| combo/SKILL.md | replace navigation-only entry with primary bootstrap; no compulsory central recurring dispatcher |
| methods/planning.md + work.md | merge parent planning/frontier/invalidation into core/work.md; move JIT task prep into core/focus.md; area processes own local plans |
| methods/alignment.md | core/intent.md; keep grilling and stakeholder separate conditional methods |
| methods/assurance.md | core/evidence.md; not only engineering axes; explicit review uses same owner |
| methods/production.md | dissolve generic production lifecycle: creative/PROCESS.md owns expression/artifact craft, inquiry/learning own factual/educational content, experience owns interactive quality, engineering owns construction; preserve native artifact tooling/editability/fidelity in appropriate local owner |
| methods/design.md + implementation.md | engineering/design.md + implementation.md, retain causal mechanisms, independent oracle, integration, negative cases, anti-hardcode |
| methods/gardening.md + architecture-survey.md | engineering/gardening.md + architecture.md; knowledge/skill gardening in environment/improvement.md or knowledge.md, not duplicate technical loop |
| methods/research.md, learning.md | areas/inquiry/PROCESS.md and learning/PROCESS.md |
| methods/experiment.md | shared/experiment.md empirical operation; creative/search.md owns divergent thinking/selection, game/product/engineering own interpretation; no competing experiment loop |
| methods/diagnosis.md | shared/diagnosis.md causal discipline generalized; no ungrounded subjective causal certainty |
| methods/expertise.md, capability.md, domain-modeling.md, wayfinding.md | shared same conceptual ownership, broaden expertise beyond technical |
| methods/specification.md, intake.md, stakeholder.md, grilling.md, human-assisted.md, delivery.md, custom-workflow.md | shared owners preserve authority and scope |
| methods/ecosystem.md, wiki.md, continuity.md, git.md, improvement.md, maintenance.md | environment/project.md, knowledge.md, continuity.md, git.md, improvement.md, maintenance.md |
| methods/formal-verification.md, benchmark.md, runtime-verification.md | techniques/ or shared evidence specialist leaves; preserve actual proofs, measurement and real user-path semantics; decide exact split during behavior design, not duplicate |
| techniques/INDEX.md and 5 existing techniques | preserve validated semantics; reindex by problem, not blanket read |

## Direct route examples
SKILL -> core/work if substantial coordination -> area PROCESS. Area PROCESS -> local file (same focus); e.g. creative/direction -> creative/search -> shared/experiment -> direction. creative/PROCESS -> core/focus at meaningful transfer -> experience/PROCESS -> interaction. Engineering PROCESS -> design -> shared/specification if binding -> implementation -> core/evidence. Any PROCESS -> shared/expertise when material gap; capability when missing observation; diagnosis when causal uncertainty. core/work handles changed scope/dependency; core/intent handles human-owned decision; environment/continuity handles interruption. Ordinary bounded task skips core/work file if no coordination. No runtime all-to-all link map.
