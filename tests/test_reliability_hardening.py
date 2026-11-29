import asyncio
import json
import os
import sys
import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "agent-loop"))
from agent_loop import AgentLoopEngine
from lib.agents.free_llm_agent import FreeLLMAgent


def test_provider_failure_falls_back_and_cools_down(monkeypatch):
    monkeypatch.delenv("OLLAMA_BASE_URL", raising=False)
    monkeypatch.delenv("TOGETHER_API_KEY", raising=False)
    monkeypatch.setenv("GROQ_API_KEY", "fake")
    agent = FreeLLMAgent(cooldown_seconds=60)
    calls = []
    def fail(provider, prompt):
        calls.append(provider)
        raise OSError("rate limited")
    monkeypatch.setattr(agent, "_request", fail)
    first = asyncio.run(agent.process({"prompt": "test"}))
    second = asyncio.run(agent.process({"prompt": "test"}))
    assert first["provider"] == second["provider"] == "offline"
    assert len(calls) == 1
    assert first["fallback"] is True
    assert agent.available_providers() == []


def test_provider_failover_to_second_configured(monkeypatch):
    monkeypatch.delenv("OLLAMA_BASE_URL", raising=False)
    monkeypatch.setenv("GROQ_API_KEY", "fake")
    monkeypatch.setenv("TOGETHER_API_KEY", "fake")
    agent = FreeLLMAgent()
    def invoke(provider, prompt):
        if provider == "groq":
            raise OSError("429")
        return "real response"
    monkeypatch.setattr(agent, "_request", invoke)
    result = asyncio.run(agent.process({"prompt": "x"}))
    assert result["provider"] == "together" and not result["fallback"]


@pytest.mark.parametrize("url", [
    "https://localhost:11434", "http://localhost.evil:11434",
    "http://localhost:11434@evil.example", "http://localhost:11434/api",
    "http://127.0.0.1:11434/?token=x"
])
def test_ollama_rejects_untrusted_origin(monkeypatch, url):
    monkeypatch.setenv("OLLAMA_BASE_URL", url)
    with pytest.raises(ValueError):
        FreeLLMAgent._ollama_url()


def test_ollama_accepts_local_origin(monkeypatch):
    monkeypatch.setenv("OLLAMA_BASE_URL", "http://127.0.0.1:11434")
    assert FreeLLMAgent._ollama_url().endswith("/api/generate")


def test_state_is_saved_and_has_provenance(tmp_path, monkeypatch):
    for name in ("OLLAMA_BASE_URL", "GROQ_API_KEY", "TOGETHER_API_KEY"):
        monkeypatch.delenv(name, raising=False)
    path = tmp_path / "state.json"
    engine = AgentLoopEngine(state_file=str(path))
    out = asyncio.run(engine.run_cycle())
    data = json.loads(path.read_text())
    assert out["offline_fallback"] is True
    assert data["history"][-1]["provider"] == "offline"
    assert not list(tmp_path.glob(".agi-state-*.json"))


def test_invalid_state_rejected(tmp_path):
    path = tmp_path / "bad.json"
    path.write_text('{"cycle":0,"history":"wrong"}')
    with pytest.raises(ValueError):
        AgentLoopEngine(state_file=str(path))


@pytest.mark.parametrize("entry", [None, {}, {"score": "bad"},
                                       {"score": True}, {"score": float("nan")}])
def test_invalid_history_rejected_at_load(tmp_path, entry):
    path = tmp_path / "bad-history.json"
    path.write_text(json.dumps({"cycle": 2, "history": [entry]}))
    with pytest.raises(ValueError, match="history score"):
        AgentLoopEngine(state_file=str(path))


def test_invalid_cycles_rejected(tmp_path):
    engine = AgentLoopEngine(state_file=str(tmp_path / "state.json"))
    with pytest.raises(ValueError):
        asyncio.run(engine.run(0))


def test_restart_restores_prompt_strategy_before_planning(tmp_path, monkeypatch):
    path = tmp_path / "state.json"
    path.write_text(json.dumps({"cycle": 2, "history": [{"cycle": 1, "score": 0.2}]}))
    engine = AgentLoopEngine(state_file=str(path))
    prompts = []

    async def hypothesis(payload):
        prompts.append(payload["prompt"])
        return {"response": "hypothese agi", "provider": "test", "fallback": False}

    monkeypatch.setattr(engine.free_llm, "process", hypothesis)
    asyncio.run(engine.run_cycle())
    assert "Nutze klare Metriken" in prompts[0]


@pytest.mark.parametrize("entry, message", [
    ({"score": -0.01}, "history score"),
    ({"score": 1.01}, "history score"),
    ({"score": 0.5, "cycle": 0}, "history cycle"),
    ({"score": 0.5, "cycle": 2}, "history cycle"),
    ({"score": 0.5, "cycle": 1, "ts": float("inf")}, "history timestamp"),
    ({"score": 0.5, "passed": 1}, "history passed flag"),
    ({"score": 0.5, "offline_fallback": "false"}, "history fallback flag"),
    ({"score": 0.5, "provider": None}, "history provider"),
])
def test_invalid_history_metadata_rejected(tmp_path, entry, message):
    path = tmp_path / "bad-metadata.json"
    path.write_text(json.dumps({"cycle": 2, "history": [entry]}))
    with pytest.raises(ValueError, match=message):
        AgentLoopEngine(state_file=str(path))


def test_sparse_legacy_history_remains_supported(tmp_path):
    path = tmp_path / "legacy.json"
    path.write_text(json.dumps({"cycle": 2, "history": [{"cycle": 1, "score": 0.2}]}))
    assert AgentLoopEngine(state_file=str(path)).state["history"][0]["score"] == 0.2


def test_save_rejects_non_finite_json_and_cleans_temp_file(tmp_path):
    path = tmp_path / "state.json"
    engine = AgentLoopEngine(state_file=str(path))
    engine.state["history"].append({"score": float("nan")})
    with pytest.raises(ValueError):
        engine._save_state()
    assert not path.exists()
    assert not list(tmp_path.glob(".agi-state-*.json"))


@pytest.mark.parametrize("cooldown", [0, -1, float("inf"), float("nan"), True])
def test_provider_rejects_invalid_cooldown(cooldown):
    with pytest.raises(ValueError, match="cooldown_seconds"):
        FreeLLMAgent(cooldown_seconds=cooldown)


def test_provider_ignores_blank_credentials(monkeypatch):
    monkeypatch.setenv("GROQ_API_KEY", "  ")
    monkeypatch.delenv("OLLAMA_BASE_URL", raising=False)
    monkeypatch.delenv("TOGETHER_API_KEY", raising=False)
    assert FreeLLMAgent().available_providers() == []


def test_provider_invalid_prompt_returns_safe_offline_result(monkeypatch):
    monkeypatch.setenv("GROQ_API_KEY", "fake")
    agent = FreeLLMAgent()
    called = []
    monkeypatch.setattr(agent, "_request", lambda *args: called.append(args))
    result = asyncio.run(agent.process({"prompt": ["not", "text"]}))
    assert result == {"provider": "offline", "response": "OFFLINE-HYPOTHESE: ",
                      "fallback": True, "error": "prompt must be a string"}
    assert called == []


def test_provider_timeout_cools_down_and_fails_over(monkeypatch):
    monkeypatch.delenv("OLLAMA_BASE_URL", raising=False)
    monkeypatch.setenv("GROQ_API_KEY", "fake")
    monkeypatch.setenv("TOGETHER_API_KEY", "fake")
    agent = FreeLLMAgent(cooldown_seconds=60)
    calls = []

    def request(provider, prompt):
        calls.append(provider)
        if provider == "groq":
            raise asyncio.TimeoutError()
        return "  recovered response  "

    monkeypatch.setattr(agent, "_request", request)
    result = asyncio.run(agent.process({"prompt": "test"}))
    assert calls == ["groq", "together"]
    assert result == {"provider": "together", "response": "recovered response",
                      "fallback": False}
    assert agent.available_providers() == ["together"]


def test_provider_response_length_is_bounded(monkeypatch):
    monkeypatch.setenv("GROQ_API_KEY", "fake")
    agent = FreeLLMAgent()
    monkeypatch.setattr(agent, "_request", lambda *_: "x" * 20000)
    result = asyncio.run(agent.process({"prompt": "test"}))
    assert len(result["response"]) == agent.MAX_RESPONSE_CHARS
