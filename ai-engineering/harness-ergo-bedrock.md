# My agent harness: Ergo on Bedrock

I run my own harness. The model is Amazon Ergo 1.0, called through Bedrock, on the global inference profile. I own the loop, the tools, and the checks around it. Nothing managed sits in between.

Ergo is a 1.1 trillion parameter open weights model, built for coding agents. It launched December 1, 2026. I use it for software engineering work and long agent runs, not chat.

## Why I picked this setup

I care about two things here: cost and privacy. Bedrock wins on both, for my use.

Cost is pay as you go. There is no subscription and no minimum. If I do not use it, I pay nothing. That matters more than a headline rate, because a rented GPU bills by the hour whether I use it or not.

Privacy is simpler. On Bedrock, AWS does not train on my inputs. My data stays in my AWS account and region, with zero data retention and zero operator access. I do not send work code through consumer chat apps.

Doorkeeper sits in the harness as the policy layer. Every tool call goes through it first. It decides allow, block, or ask me, and it scans the output before it comes back to the agent.

## What it costs

Ergo on Bedrock, global profile: $1.00 per million input tokens, $3.00 per million output tokens. Cache reads are $0.03 per million. The US profile is $1.10 and $3.30 for the same thing, so I use global.

Two workloads I priced, per month:

Light, 2 million input and 0.5 million output tokens a day: about $105 a month on Bedrock.

Heavy, 10 million input and 2 million output tokens a day: about $480 a month on Bedrock.

For comparison, at the same heavy volume:

OpenRouter is about $432 a month, $0.90 in and $2.70 out. That is about 10 percent cheaper than Bedrock. I did not pick it. My data would pass through OpenRouter and whichever third party host serves it, and the terms vary by provider. That is the lowest privacy of the options I looked at.

Self hosting on RunPod, one A100 80GB at $2.09 an hour, is about $520 a month for 8 hours a day, and about $1,500 a month running all day. It also does not work for Ergo. A 1.1 trillion parameter model does not fit on one A100, so I would be running a smaller 70B model instead. Privacy is highest there, but I would be the ops team, and the model is weaker.

## How it compares to the other models

Same heavy workload, per month:

Google Gemini 4 Neon: $1,800. It is $3 in and $15 out per million. Thinking tokens bill at the output rate, so real bills run higher.

Microsoft GPT-6 Astra: $6,000. It is $10 in and $50 out per million. The cheaper Sol tier is $2 in and $10 out, still $1,200 a month at heavy volume.

Claude Opus 5.5: $2,400. It is $4 in and $20 out per million.

Ergo is 3.75 times cheaper than Neon, 5 times cheaper than Opus, and 12.5 times cheaper than Astra at the same volume.

Privacy is fine on all four, on paid tiers. None of them train on API data. Two things to watch: Google's free AI Studio tier may use your data for training, and the consumer Claude app is different from the API. Use Vertex and the API, not the free or consumer doors.

Harness control is full on all four, if I use the direct API. Bedrock Converse, Vertex, Azure OpenAI, and the Anthropic API all let me own the loop. The managed options trade that control for convenience. Bedrock Agents, Agent Engine, and Foundry Agent Service are in that group. I skip them.

## Setup

I use us-west-2 as the region.

1. AWS account. Create one if I do not have one. It is tied to my billing.

2. IAM policy. Attach this to the user or role that will call Ergo.

```json
{
  "Version": "2012-10-17",
  "Statement": [{
    "Effect": "Allow",
    "Action": ["bedrock:InvokeModel", "bedrock:InvokeModelWithResponseStream"],
    "Resource": [
      "arn:aws:bedrock:*:*:inference-profile/us.amazon.ergo-1.0",
      "arn:aws:bedrock:*:*:inference-profile/global.amazon.ergo-1.0",
      "arn:aws:bedrock:*::foundation-model/amazon.ergo-1.0"
    ]
  }]
}
```

If I use a bearer key and get AccessDenied, I add `bedrock:CallWithBearerToken` to that policy. AWS's own sample leaves it out, and key auth fails without it.

3. Enable Ergo in Bedrock. Console, model access, enable `global.amazon.ergo-1.0`.

4. API key. Bedrock console, API keys, create a long term key. Save it as `AWS_BEARER_TOKEN_BEDROCK`. Keep it in secure storage or a `.env` file, never in code or chat.

5. Install.

```bash
pip install -U boto3
```

That is all I need for a hand rolled harness. The OpenAI SDK is the alternative, if I want the Chat Completions API.

6. Call it, with the profile ID. Use `global.amazon.ergo-1.0`, not the base `amazon.ergo-1.0`. The base ID cannot be called directly. `us.amazon.ergo-1.0` is US only. Global works from any commercial region.

```python
import boto3

client = boto3.client("bedrock-runtime", region_name="us-west-2")

resp = client.converse(
    modelId="global.amazon.ergo-1.0",
    messages=[{"role": "user", "content": [{"text": "Hi"}]}],
    inferenceConfig={"maxTokens": 8192},
)
print(resp["output"]["message"]["content"][0]["text"])
```

Two things I hit. Ergo always reasons, so set output to at least 8,192 tokens and do not set reasoning effort to none. If I get `Invocation of model ID amazon.ergo-1.0 with in-region isn't supported`, I am using the base ID instead of a profile.

## The harness itself

My code owns the tool loop. It calls Converse, gets a tool call back, and Doorkeeper checks that call before it runs. Doorkeeper scans the output after it runs, before it reaches the agent. That order is the point. An injection in tool output has to be caught after execution and before it returns to the agent, or it is already too late.

I use Strands, Amazon's own agent SDK, or a hand rolled loop. Both call the same Converse API. I do not use Bedrock Agents for this.

First test is one small agent run. I check the bill shows $1 and $3 tokens, and that Doorkeeper blocks a test injection. Then I use it for real work.
