# The basics

Start here if the words themselves are still fuzzy. This page is short on purpose. Read it once, then move on to using AI.

## What is an AI model?

A model is a large file of numbers, trained on a lot of text, code, and images. It learned patterns from that training data. When you give it words, it predicts what should come next, one piece at a time, based on those patterns.

It does not look things up unless you give it a tool to do that. It does not know your files, your job, or what happened today, unless that is in the prompt.

Common models you will hear about: Claude, GPT, Gemini, Ergo. They differ in price, speed, and what they are good at. The idea behind all of them is the same.

## What is inference?

Inference is just running the model. You send it a prompt, it does the math, and it sends back an answer. That run costs money, usually priced per million tokens.

Training happens once, before you ever use it. Inference happens every time you ask something.

## What is a token?

A token is a chunk of text, roughly three quarters of a word in English. "Hello" is one token. "Hello, how are you?" is about six. Prompts and answers are both counted, and both are billed.

## What is a prompt?

A prompt is the text you send to the model. It can include instructions, background, and the material to work on. The model only sees what is in that prompt, plus anything the app adds for you.

## What is a harness?

A harness is the code around the model. It sends the prompt, gets the answer back, and decides what happens next. If the model asks to use a tool, the harness runs that tool. If the answer needs checking, the harness checks it.

A chat app is a simple harness. An agent is a harness that loops: ask the model, run a tool, send the result back, ask again, until the task is done.

## How they fit together

![You give a task to the harness, the harness calls the model, the model answers, the harness checks it](images/model-harness.svg)

You give a task to the harness. The harness builds a prompt and sends it to the model. The model runs inference and sends back text, or a request to use a tool. The harness runs the tool or checks the text, then sends the result back to the model, or back to you.

The model does the language work. The harness decides what the model can touch, how many times it can try, and what counts as done. That split is why the same model can feel useless in a plain chat box and useful in a good harness.

My setup, for reference: my own harness calling Ergo on Bedrock, with Doorkeeper checking every tool call. The full version is in [AI engineering](../ai-engineering/harness-ergo-bedrock.md).

## Words you can skip for now

Weights, parameters, temperature, context window, embeddings. You will pick them up when you need them. None of them change the picture above.

Next: [day-to-day use](../day-to-day/).
