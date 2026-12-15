# Spatial verification: pair measurements with renders

**Use when:** geometry, contact, rigs, motion or spatial output may be wrong and a render alone cannot settle it.

## 1. Pair visual evidence with structured state

- For geometry, rigs and motion, combine actual renders with structured state exported or inspected from the real tool or runtime.
- Verify coordinate systems, units, local vs world transforms, hierarchy, orientation and bounds first.
- Prefer native inspection/export or an existing script before writing a custom tool.

## 2. Check rigs, contact and animated motion

- For animated characters, inspect rest/pose axes, constraints and sample frames where contact, rotation, deformation or retargeting can fail.
- Compare measured contact and facing against the intended ground or pose — do not judge from the apparent silhouette alone.

## 3. Check generated environments across seeds and scales

- Inspect authoritative geometry, connected features, reachability and relevant interactions (such as traversal or occlusion), alongside actual renders at meaningful scales.
- Test known failure cases, contrasting cases and representative seeded runs.
- Distinguish an invalid spatial representation from a rendering or camera artifact.
- Remember: a valid mesh/graph or an attractive image alone cannot establish domain behavior.

## 4. Compare fairly against references

- Compare against the user's actual references and constraints while preserving framing and settings for fair comparison.
- Keep objective geometric/behavioral discrepancies separate from taste.

## Done when

- Return paired structured measurements, views, contrast cases and objective findings to the caller.
- Report any unavailable structured or visual evidence explicitly rather than inferring a pass.
