# AI 101

Getting started with AI, start to finish.

This is my working notes on using AI well — from everyday use, to prompting clearly, to building with it like an engineer. I add to it as I learn. Nothing here is theory for its own sake. If it does not help me do real work better, it does not go in.

## What is in here

- [Fundamentals](fundamentals/) — what a model is, what inference is, what a harness is, and how they fit together. Short, plain, with one diagram. Start here if the words are new.
- [Day-to-day](day-to-day/) — use AI for real tasks, not demos. Writing, triage, planning, explaining, summarizing. The skill here is knowing what to hand off and what to keep.
- [Prompting](prompting/) — give clear instructions: what the job is, what to work on, and how you want it done. Beginner to intermediate, with pictures. The core sheet is [prompting-101.md](prompting/prompting-101.md), based on Anthropic's Prompting 101 video.
- [AI engineering](ai-engineering/) — own the loop. Build your own harness, call the model through an API, add tools, add checks, and prove the work with tests and evals. Start with the harness I actually run: [harness-ergo-bedrock.md](ai-engineering/harness-ergo-bedrock.md)

Read them in order, or jump to the one you need. Prompting assumes you already use AI daily. AI engineering assumes you can prompt well — a weak prompt in a strong harness still gives weak work.

My setup: my own harness calling Ergo on Bedrock, with Doorkeeper as the policy layer on every tool call. Cost and privacy were the deciding factors. The harness doc has the full reasoning, the cost math, and the setup.

## Resources

[resources.md](resources.md) — 27 resources for durable AI skills, grouped by the seven skills in the IBM video (literacy, asking, collaborating, verifying, synthesizing, judgment, what not to delegate). Start-here five at the top, almost all free.

## How I learn this

I learn by building, not by collecting courses. Doorkeeper is the lab — a real project where prompting, tasking, and agent design either work or they do not.

People I learn from: Boris Cherny, Andrej Karpathy, Chris Olah, Cole Medin, AI Jason.

## What this repo is not

- Not a list of tools. Tools change. Judgment does not.
- Not a course. No certificates, no modules to finish. Use what helps, skip the rest.
- Not a shortcut around doing the work. AI makes a good engineer faster. It does not make a careless one good.

## Contributing to myself

When I learn something that changes how I work, I add it here with the date and what changed. Old advice stays visible until it is replaced — I do not quietly rewrite history.
