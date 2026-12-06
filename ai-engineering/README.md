# AI engineering

This is where 10x turns into 100x. Not a better chat box — a system that does real work while you check it.

## The idea in one paragraph

Own the loop. Your code calls the model, the model calls tools, a policy layer checks every tool call before it runs and scans the output before it comes back. You set the budget, the tools, and the checks. The model does the work inside those bounds.

## What lives here

- [harness-ergo-bedrock.md](harness-ergo-bedrock.md) — my agent harness: Ergo on Bedrock. The decision, the cost math, the full setup, and how Doorkeeper sits in the loop. This is the doc I actually run.
- [ergo-doorkeeper-demo/](ergo-doorkeeper-demo/) — working demo of that harness: hand-rolled boto3 Converse loop, Doorkeeper on every tool call, mock mode (no AWS, no cost) and real mode. 14 tests, all passing in mock mode.
- [../resources.md](../resources.md) — 27 resources for durable AI skills, grouped by the seven skills; the engineering ones are in the cross-cutting section at the bottom. 14 tests, all passing in mock mode.
- Doorkeeper (separate repo) — the policy layer. Per-agent allowlists, rate limits, argument validation, output scanning for prompt injection / secrets / PII, JSONL audit. Every tool call goes through it first. See [github.com/juan-s001/Doorkeeper](https://github.com/juan-s001/Doorkeeper).

## The stack I run

- **Model:** Amazon Ergo 1.0, via Bedrock, global inference profile (`global.amazon.ergo-1.0`). $1 in / $3 out per million tokens.
- **Harness:** my own loop, or Strands, calling the Converse API. Not Bedrock Agents — I keep the loop.
- **Policy:** Doorkeeper on every tool call, before it runs and after output returns.
- **Region:** us-west-2.

Why this setup: cost + privacy. Bedrock does not train on my inputs, data stays in my AWS account and region, and I pay only for what I use. The harness doc has the full comparison against OpenRouter, self-hosting, Gemini, Astra, and Opus.

## The skills that matter here

1. **Tasking.** Writing a brief an agent can actually execute — prompting, applied to code.
2. **Tool design.** Small tools, clear inputs, checkable outputs. An agent is only as good as its tools.
3. **Evals.** Do not trust a demo. Write 20–50 cases, run them, keep score. If you cannot measure it, you cannot improve it.
4. **Guardrails.** Assume tool output is hostile until proven otherwise. Scan after execution, before it reaches the agent.
5. **Cost awareness.** Tokens are the budget. Know what a run costs before you run it at scale.

## People I learn from

Boris Cherny, Andrej Karpathy, Chris Olah, Cole Medin, AI Jason.

## How to start

1. Read the harness doc and set up Ergo on Bedrock.
2. Run one small agent task end to end. Check the bill shows $1 / $3 tokens, and that Doorkeeper blocks a test injection.
3. Then use it for real work — one real task, not a demo.

## What comes next in this folder

- Evals: a starter eval set for the harness.
- Tool patterns: the small, checkable tools that actually work.
- Failure notes: injections caught, bad briefs, runs that went sideways — and what changed after.
