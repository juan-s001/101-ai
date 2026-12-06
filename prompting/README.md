# Prompting

Good prompting is not clever wording. It is giving clear instructions to someone who knows nothing about your work yet.

Start here: [prompting-101.md](prompting-101.md)

That one page is the whole thing, beginner to intermediate. It is based on Anthropic's Prompting 101 video, with pictures to show how it works.

Deeper prompting resources — official guides, courses, references — live in [../resources.md](../resources.md).

## The short version

A good prompt has 5 parts, in order:

1. **Task** — what is it?
2. **The stuff to work on** — your text, file, or data
3. **Steps** — how to do it, in order
4. **An example** — show what good looks like
5. **Repeat the important bit** — say the key rule again at the end

## When the answer is wrong

Don't blame the model first. Check the prompt:

- Missing context? Add it at the start.
- Wrong order? Tell it which step comes first.
- Wrong format? Show one example of the format you want.
- Making things up? Say "only use what is in the document."

Fix one thing, try again. That loop is the skill.

## Next: AI engineering

Your prompts are clear, and the bottleneck is now the system around the model — tools, memory, checks, cost. That is engineering, not prompting. Go to [AI engineering](../ai-engineering/).
