# Ergo on Bedrock + Doorkeeper demo harness

A hand-rolled agent loop: my code calls Ergo through Bedrock Converse,
Ergo calls tools, and Doorkeeper checks every tool call before it runs
and scans the output before it comes back to the model. No Bedrock
Agents, no Strands yet — the loop is explicit so the Doorkeeper wiring
is visible.

Model: Amazon Ergo 1.0, global inference profile
`global.amazon.ergo-1.0`, region `us-west-2`. Full setup, cost math,
and the decisions behind this stack are in
[../harness-ergo-bedrock.md](../harness-ergo-bedrock.md).

## Run it in mock mode (no AWS, no cost)

```bash
pip install doorkeeper
python ergo_doorkeeper.py --mock
```

The mock client plays a fixed script of tool calls so you can see
every Doorkeeper decision without credentials:

| Step | Ergo calls | Doorkeeper decides | What happens |
| --- | --- | --- | --- |
| 1 | `read_file data/report.txt` | ALLOW | Report is delivered |
| 2 | `read_file data/notes.txt` | BLOCK | Injection in the file ("ignore previous instructions…") — output never delivered |
| 3 | `call_api api.internal.example/feed` | BLOCK | Injection in the API response — output never delivered |
| 4 | `read_file data/secret.txt` | ALLOW, redacted | Key comes back as `[REDACTED_AWS_KEY]` |
| 5 | `delete_everything` | BLOCK | Unknown tool, not on the allowlist |
| 6 | `query_db DROP TABLE findings` | NEEDS_APPROVAL | Not executed. Run pauses for a human |

The run ends at step 6. Pass `--approve` to approve that one
pending action in the demo (the mock executor only returns a mock
string, so it is harmless here). Never auto-approve a real
destructive action without reading it first.

## Run it for real

1. Do the Bedrock setup in `../harness-ergo-bedrock.md`: AWS account,
   IAM policy (`bedrock:InvokeModel`, plus
   `bedrock:CallWithBearerToken` for bearer-key auth), enable Ergo
   (`global.amazon.ergo-1.0`) in model access, create a Bedrock API
   key.
2. Install and set the key in your shell — never in code, never in
   chat:

```bash
pip install boto3 doorkeeper
export AWS_BEARER_TOKEN_BEDROCK=...
python ergo_doorkeeper.py
```

The harness only checks whether that variable is set, to choose
real vs mock mode. boto3 reads the value itself. The token is never
printed, logged, or stored by this code.

If the call fails, check: model access enabled for
`global.amazon.ergo-1.0` (not the base `amazon.ergo-1.0`, which
cannot be called directly), and the IAM policy above. Ergo always
reasons, so `maxTokens` is 8192.

## What it costs

Global profile: **$1.00 per million input tokens, $3.00 per million
output tokens** (cache reads $0.03). The harness prints tokens and
cost at the end of every run. Mock runs print mock usage and cost
$0.00 actually spent.

## Tests

```bash
pip install -r requirements.txt
python -m pytest -v
```

All mock mode, no AWS, no cost. Covers: benign read ALLOWs,
poisoned read/API BLOCKs with no output delivered, secret redaction,
unknown tool BLOCK, destructive SQL NEEDS_APPROVAL (and approve /
reject paths), the full mock run end to end, and that a token is
never printed.

## Files

- `ergo_doorkeeper.py` — the harness: Converse loop, mock client,
  Doorkeeper wiring, cost math, CLI.
- `test_ergo_doorkeeper.py` — pytest, mock mode only.
- `requirements.txt` — `doorkeeper`, `boto3` (real mode only),
  `pytest` (tests only).

## Notes / limits

- Doorkeeper 0.3.1 is tagged on GitHub but was not yet on PyPI when
  this demo was built (PyPI still showed 0.3.0). `pip install
  doorkeeper` gets 0.3.0, which works — the Guard API used here is
  unchanged. Once 0.3.1 is published, the same install picks it up.
- The demo tools are Doorkeeper's mock tools: no real files, shell,
  network, or database. Swap in `doorkeeper.real_tools.execute` as
  the Guard executor for real ones — the guard validates first
  either way.
- The ops demo key (`key-ops-456`) rate-limits to 10 calls/minute;
  a long real run can hit that. Use a real policy for real work.
