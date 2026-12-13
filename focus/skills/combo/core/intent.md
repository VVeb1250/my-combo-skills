# Intent: find the choices that are not yours

**You are here because** the outcome could go more than one way, or it is unclear who decides.
**Bring back** what is settled, what you may decide, and what must be asked.

## 1. Recover what is already settled

Read the latest request, the accepted spec (`.combo/specs/` or the project's own design document), and what was ruled out. Do this before asking, so you never ask what was already answered.

Settled means the user said it, accepted it in a spec, or handed it to you ("you choose"). These do not settle anything: silence, the request to build, a prototype they have not commented on, existing code, or a note an AI wrote. Agreeing to one part is not agreeing to the whole.

If two sources disagree, that is a question. It is not permission to overwrite one of them.

## 2. Walk through one real use

Follow a person from start to finish. How do they get to it? What do they see first? Who else sees it? What happens next week, when the content changes, or when something goes wrong? Wherever two sensible stories split, you have found a choice.

## 3. Sort each choice

| It is about | So |
|---|---|
| A fact you can check | Look it up. [Inquiry](../areas/inquiry/PROCESS.md) if it takes real research |
| How it works inside, with the same result for people | Decide it |
| What people see, use, share, pay for or are stuck with | The user's. Go to step 4 |
| Something only another person knows | [Stakeholder](../shared/stakeholder.md): return with their answer or the gap |
| A word that people use in two senses | [Domain modeling](../shared/domain-modeling.md): return with one meaning and an example |

## 4. Ask, or decide and say so

Would a different answer mean redoing the work?

- **Yes:** ask now, with your recommendation and what depends on it, and end the turn. With several linked questions, use [grilling](../shared/grilling.md). Until they answer, do only work that stays useful whichever way they go.
- **No:** choose, continue, and mention it when you report.

Making several options so they can compare is fine when words are not enough; use [experiment](../shared/experiment.md). Building the one you prefer is not a comparison.

## 5. Write it down

Put a settled decision in the spec before building on it. If it is large enough to need agreement as a document, use [specification](../shared/specification.md). State the result people should get and leave the technology open unless it matters. Keep open questions and useful rejected ideas in the work record, not in the spec. The old decision stands until someone with authority replaces it.

Handing you a creative choice does not mean they will like the result. Show it to them.
