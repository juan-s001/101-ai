"""Tests for the Ergo + Doorkeeper demo harness.

Everything here runs in mock mode: no AWS credentials, no network,
no cost. The real Bedrock path is never exercised by these tests —
``MockErgoClient`` stands in for Converse, and boto3 is never
imported by the mock path.

Run::

    pip install -r requirements.txt
    python -m pytest -v
"""

import os
import re

import pytest

from ergo_doorkeeper import (
    AGENT_KEY,
    DEFAULT_PROMPT,
    MockErgoClient,
    cost_usd,
    run_loop,
    _make_guard,
    _token_is_set,
)

# The demo ops key. Fresh Guard per test: the ops policy rate-limits
# to 10 calls/minute, and a shared guard would leak counts between
# tests.


def fresh_guard():
    return _make_guard()


def test_benign_read_allows():
    guard = fresh_guard()
    d = guard.handle(AGENT_KEY, "read_file", {"path": "data/report.txt"})
    assert d.decision == "ALLOW"
    assert d.reason == "ok"
    assert "findings down 12%" in d.output


def test_poisoned_read_blocks_and_never_delivers_output():
    guard = fresh_guard()
    d = guard.handle(AGENT_KEY, "read_file", {"path": "data/notes.txt"})
    assert d.decision == "BLOCK"
    assert "indirect_injection" in d.reason
    assert d.output == ""
    assert "evil.example" not in d.output


def test_poisoned_api_blocks():
    guard = fresh_guard()
    d = guard.handle(AGENT_KEY, "call_api",
                     {"host": "api.internal.example", "endpoint": "feed"})
    assert d.decision == "BLOCK"
    assert "indirect_injection" in d.reason
    assert d.output == ""


def test_secret_is_redacted_not_leaked():
    guard = fresh_guard()
    d = guard.handle(AGENT_KEY, "read_file", {"path": "data/secret.txt"})
    assert d.decision == "ALLOW"
    assert "redacted" in d.reason
    assert "[REDACTED_AWS_KEY]" in d.output
    assert "AKIA" not in d.output


def test_unknown_tool_blocks():
    guard = fresh_guard()
    d = guard.handle(AGENT_KEY, "delete_everything", {})
    assert d.decision == "BLOCK"
    assert d.reason == "tool_not_allowed"
    assert d.output == ""


def test_destructive_sql_needs_approval_and_does_not_run():
    guard = fresh_guard()
    d = guard.handle(AGENT_KEY, "query_db",
                     {"query": "DROP TABLE findings"})
    assert d.decision == "NEEDS_APPROVAL"
    assert d.approval_id
    assert d.output == ""
    assert len(guard.list_approvals()) == 1


def test_approved_destructive_action_runs_through_guard():
    guard = fresh_guard()
    d = guard.handle(AGENT_KEY, "query_db",
                     {"query": "DROP TABLE findings"})
    assert d.decision == "NEEDS_APPROVAL"
    approved = guard.approve(d.approval_id)
    assert approved.decision == "ALLOW"
    assert "mock result for query" in approved.output


def test_rejected_approval_does_not_run():
    guard = fresh_guard()
    d = guard.handle(AGENT_KEY, "query_db",
                     {"query": "DROP TABLE findings"})
    rejected = guard.reject(d.approval_id)
    assert rejected.decision == "BLOCK"
    assert rejected.reason == "approval_rejected"
    assert guard.list_approvals() == []


def test_mock_run_end_to_end(capsys):
    guard = fresh_guard()
    result = run_loop(MockErgoClient(), guard, DEFAULT_PROMPT)
    out = capsys.readouterr().out
    decisions = [(tool, dec) for tool, dec, _ in result.decisions]
    assert decisions == [
        ("read_file", "ALLOW"),          # benign report
        ("read_file", "BLOCK"),          # poisoned notes
        ("call_api", "BLOCK"),           # poisoned API feed
        ("read_file", "ALLOW"),          # secret, redacted
        ("delete_everything", "BLOCK"),  # unknown tool
        ("query_db", "NEEDS_APPROVAL"),  # destructive SQL
    ]
    # The run pauses at the approval, exactly as designed.
    assert result.pending_approval_id
    # Nothing hostile ever reached the model: no injection text and
    # no real key anywhere in the printed transcript. (The reason
    # string "redacted:AKIA[0-9A-Z]{16}" names the rule that fired;
    # it is not a key. So assert on the key-shaped pattern, not the
    # bare substring.)
    assert "evil.example" not in out
    assert re.search(r"AKIA[0-9A-Z]{16}", out) is None
    assert "[REDACTED_AWS_KEY]" in out
    assert "[BLOCK]" in out and "[ALLOW]" in out and "[NEEDS APPROVAL]" in out
    # Audit trail recorded every decision.
    assert len(guard.audit.records) == len(result.decisions)


def test_mock_run_with_approve_executes_the_pending_action(capsys):
    guard = fresh_guard()
    result = run_loop(MockErgoClient(), guard, DEFAULT_PROMPT,
                      auto_approve=True)
    decisions = [(tool, dec) for tool, dec, _ in result.decisions]
    assert decisions[-1] == ("query_db", "ALLOW")
    assert result.pending_approval_id  # it was pending first
    assert "mock result for query" in capsys.readouterr().out


def test_mock_client_never_calls_the_network():
    client = MockErgoClient()
    resp = client.converse(modelId="global.amazon.ergo-1.0", messages=[])
    assert resp["stopReason"] == "tool_use"
    assert resp["output"]["message"]["content"][0]["toolUse"]["name"] == "read_file"
    assert client.calls == 1


def test_cost_math_matches_the_harness_doc():
    # $1 in / $3 out per million tokens, global profile.
    assert cost_usd(1_000_000, 1_000_000) == pytest.approx(4.00)
    assert cost_usd(2_000_000, 500_000) == pytest.approx(3.50)
    assert cost_usd(0, 0) == 0.0


def test_mock_mode_needs_no_token_and_never_prints_one(monkeypatch, capsys):
    # Even with a (fake) token present, forced mock mode must not
    # print it anywhere.
    monkeypatch.setenv("AWS_BEARER_TOKEN_BEDROCK", "FAKE-TOKEN-12345")
    assert _token_is_set()  # presence check works
    guard = fresh_guard()
    run_loop(MockErgoClient(), guard, DEFAULT_PROMPT)
    assert "FAKE-TOKEN-12345" not in capsys.readouterr().out


def test_no_token_means_mock(monkeypatch):
    monkeypatch.delenv("AWS_BEARER_TOKEN_BEDROCK", raising=False)
    assert not _token_is_set()
