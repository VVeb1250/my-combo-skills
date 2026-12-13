# Spatial verification

**You are here because** a shape, a contact point, a movement or a generated space may be wrong, and a picture alone cannot settle it.
**Bring back** measurements and views that agree, or the exact place where they do not.

1. **Use two kinds of evidence:** what it looks like, and the numbers from the tool or engine. Each one hides errors that the other shows.
2. **Get the basics straight:** units, axes, local and world space, parents, orientation and bounds. Many "broken" models are only a wrong axis.
3. **For characters and motion,** check the rest pose, joint directions and limits. Sample the frames where feet touch, bodies turn or skin stretches. Measure the distance to the ground; do not judge it from the outline.
4. **For generated places,** check the real geometry, what is connected, what can be reached and what blocks the view. Then look at renders from near and far. Use several seeds, including a known bad one.
5. **Separate the causes:** wrong data, wrong rendering, or just a misleading camera.

A valid mesh does not mean that a person can walk there. A beautiful render does not either. Compare with the user's references under the same framing and settings, and keep measurable errors apart from taste. Use the tool's own inspection before writing a new one. If you could not see or measure something, say so.
