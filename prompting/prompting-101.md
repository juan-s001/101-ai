# Prompting 101

How to get good answers from AI, in plain English.

Based on Anthropic's [Prompting 101](https://www.youtube.com/watch?v=ysPbXH0LpIE&t=130s) — Hannah Moran and Christian Ryan, Applied AI at Anthropic, Code w/ Claude, May 22, 2025. The examples below are theirs, simplified.

## The big idea

Think of AI as a smart new coworker who knows nothing about your work yet.

It can do the job, but only if you tell it:
what the job is, what to work on, and how you want it done.

Most bad answers are not a bad model. They are a missing piece of that.

## The 5 parts of a good prompt

![The 5 parts of a good prompt, in order](images/prompt-structure.svg)

1. **Task** — 1 or 2 sentences. What is it, and what should it do?
2. **The stuff to work on** — your text, file, image, or data.
3. **Steps** — how to do it, in order.
4. **An example** — show what good looks like. Optional, but powerful.
5. **Repeat the important bit** — say the key rule again at the end, especially in long prompts.

You do not need all 5 every time. A quick question needs 1 and 2. Important work needs all 5.

## See it in action

Anthropic's demo: work out who is at fault from a Swedish car accident form and a hand-drawn sketch.

![Same task. Vague prompt gives a ski accident, clear prompt gives the right answer.](images/before-after.svg)

| Version | What they added | What happened |
|---|---|---|
| V1 | Just the form + "determine what happened" | "A ski accident on Chapman Gotham Street" — wrong |
| V2 | Context: this is car insurance, Vehicle A and B, don't guess if unsure | Now it's a car accident, but the verdict is still vague |
| V3 | Background in the system prompt: the form has 17 checkboxes, 2 columns | First clear verdict: "Vehicle B is at fault" |
| V4 | Steps, in order: read the form first, list every checked box, *then* look at the sketch | Careful, structured answer every time |
| V5 | Output format: put the verdict in `<final_verdict>` tags | Short, confident, and easy for an app to use |

The lesson from V4: order matters. A sketch alone means nothing. Read the form first, then the sketch makes sense. Tell AI to work in the same order a person would.

## 3 habits that fix most prompts

**1. Be specific, not vague.**
Don't say "be concise." Say "2 to 3 sentences."
Don't say "make it better." Say what better means: "1 page, for a hiring manager, with numbers."

**2. Label your stuff.**
Use tags so AI knows what is what:

```
<instructions>
Summarize this in 3 bullets.
</instructions>

<document>
[paste your text here]
</document>
```

Clear labels beat clever wording. This also helps AI find the right part later.

**3. Say what to do, not what not to do.**
Instead of "Do not use markdown," try "Write in plain paragraphs."
Instead of "Don't guess," try "If you are not sure, say so."

And put facts that never change — like what a form looks like — in the system prompt, not in every message. It saves time and keeps answers steady.

## A starter template to copy

For everyday use, copy this and fill in the blanks:

```
You are [role, e.g. a helpful editor].

Task: [what you want, in one line]

Here is what to work on:
<input>
[paste it here]
</input>

Steps:
1. [first thing to do]
2. [second thing to do]

Give me: [format, e.g. 3 bullets / a table / 1 page]
Length: [e.g. under 200 words]

Remember: [the one rule that matters most]
```

Example, filled in:

```
You are a helpful editor.

Task: Rewrite this email so it sounds warm and clear.

Here is what to work on:
<input>
[paste email]
</input>

Steps:
1. Keep all the facts and dates.
2. Shorten any sentence over 20 words.

Give me: the rewritten email only.
Length: under 150 words.

Remember: Keep my voice — direct, no jargon.
```

## How much should it do on its own?

Say it plainly, or it will guess:

- **Just draft it, don't send or change anything.** Good for first tries.
- **Do it, then show me proof it worked.** Good for most work.
- **Own it end to end, and report back when done.** Only when you trust the task and the checks.

If a task stalls, it is often because this was never said.

## When the answer is wrong, fix the prompt

![Try it, see what went wrong, fix one thing, try again](images/iterate-loop.svg)

Prompting is trial and error, on purpose. Anthropic calls it iterative and empirical: build a test, find where it fails, write the fix into the prompt, run it again.

- Wrong topic? Add context at the start.
- Misses a detail? Label it, or add an example of that hard case.
- Right answer, wrong format? Say the exact format, and show one example of it.
- Making things up? Add: "Only use what is in the document. If it is not there, say so."

Fix one thing at a time. Then you know what helped.

## Quick check before you send

- Could a new coworker follow this, with no extra explanation?
- Did I give it the actual material to work on?
- Did I say what the answer should look like?
- Did I repeat the one rule that matters most?

If yes, send it.

## For going further

This sheet covers beginner to intermediate. Two ideas from the same video, for when you want more:

- **Show hard examples.** A few real examples of tricky cases, with the right answer, beat a long list of rules.
- **Start the answer for it.** If you want JSON or a specific tag, start the reply with `{` or `<final_verdict>` and let it continue. That is called pre-filling.

You don't need these to start. Add them when the simple version stops being enough.

---
Source: Anthropic, Prompting 101, Code w/ Claude, May 22, 2025 — [watch it](https://www.youtube.com/watch?v=ysPbXH0LpIE&t=130s). Full prompting guide: [Anthropic Prompting Best Practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices).
