# Evaluation validity: can this test tell them apart?

**You are here because** you are comparing models, prompts, algorithms or noisy results and will decide something from it.
**Bring back** a comparison that could have gone either way, and what it does not show.

## 1. Decide before looking

Write down the decision, the versions, the tasks, how each result will be judged, what would be left out, and what result leads to which choice. Deciding this after seeing results lets you choose the winner you wanted.

## 2. Test the judge

Give the check one result that you know is good and one that looks good but is wrong. It must tell them apart. Do not shape it around the version you prefer.

## 3. Keep it fair

- Same starting point, versions, settings and budget. Alternate the order if conditions may drift.
- Include ordinary tasks, hard ones, and ones where the right action is to do nothing.
- Repeat when results vary. Count failed and unfinished runs; do not drop them.
- Keep runs apart. A Git worktree separates files, not databases or running services.
- For models trained on data, check for duplicates and leaks between training and test.

## 4. For agents and prompts

Use tasks worded the way people really write. Do not reveal the check, the name of the version, the other outputs or which tool you hope to see. Never put the test task into the prompt as an example.

Look at what each run actually did, in what order, and whether it really received the version being tested. What an agent says about its own process is not evidence. Read only the sessions you are allowed to read. For matters of taste, hide which version is which, change the order, and watch for longer answers winning only because they are longer.

Use automatic checks first, and people where judgment is needed.

## 5. Report

Keep the versions, inputs, settings and the results that decided it. Report separate qualities separately; one average can hide a serious failure. A small test shows what happened in that test. It does not show that something is better in general.
