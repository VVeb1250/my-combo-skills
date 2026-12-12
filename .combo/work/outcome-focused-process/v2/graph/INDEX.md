# Exact MD workflow graph v2.1 | current review surface

Status: design-only detail of Focus-first v2; not runtime prompts or approved implementation. Review this before authoring behavior. All graph views derive from one [graph.json](graph.json) inventory. Paths are proposed runtime paths, not installed files. Project record nodes are canonical-owner examples, not skills.

- [Master MD canvas](master-md-flow.svg): overview of concrete files, primary flows and project I/O.
- [Complete route atlas](atlas.svg): every outgoing conditional route with target and result (large, zoomable).
- [Interactive explorer](explorer.html): download and open in a browser; click any MD and trace outgoing/incoming conditions, returns and persistence. GitHub may display HTML source rather than execute it.
- [Linked MD-by-MD wiki](wiki/INDEX.md): follow actual node anchors by area, conditions, input, responsibility and exit.
- [Exact routes](routes.md): full textual node/edge inventory.
- [Decision and persistence contract](decision-contract.md): entry, focus scheduling, preparation, transfer, local hops, .combo read/write timings and recovery.
- [Desk traces and AX review](traces.md): portfolio, game feel, bounded repair, fresh context and review-only; fixes to loop boundaries.

58 nodes including 51 proposed file nodes, 6 project record/primary state owners and 1 exit; 204 explicit conditional edges. Common conditional links and caller-specific return are semantic contracts, not extra dispatcher steps. The graph is deliberately detailed for human review; runtime prompts should read only current process and actual needed local links.

Next: review graph and the concrete transitions with user, compress the agent-facing SKILL and PROCESS interfaces, define per-MD behavior with the research synthesis, and audit actual path packaging and native activation before any implementation. Latest request and authority govern. No runtime change, main merge or compiler run.
