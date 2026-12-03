import pytest
from livekit.plugins import deepgram, openai
from uber_voice_agent.config import agentcc_llm_kwargs, build_deepgram_stt


def test_flux_uses_deepgram_v2() -> None:
    assert isinstance(build_deepgram_stt("test-key", "flux-general-en"), deepgram.STTv2)


def test_phone_nova_uses_deepgram_v1() -> None:
    assert isinstance(build_deepgram_stt("test-key", "nova-2-phonecall"), deepgram.STT)


@pytest.mark.parametrize("value", [None, "", "   "])
def test_agentcc_requires_api_key(monkeypatch: pytest.MonkeyPatch, value) -> None:
    if value is None:
        monkeypatch.delenv("AGENT_LLM_API_KEY", raising=False)
    else:
        monkeypatch.setenv("AGENT_LLM_API_KEY", value)

    with pytest.raises(ValueError, match="AGENT_LLM_API_KEY"):
        agentcc_llm_kwargs()


@pytest.mark.parametrize("value", [None, ""])
def test_agentcc_defaults_base_url(monkeypatch: pytest.MonkeyPatch, value) -> None:
    monkeypatch.setenv("AGENT_LLM_API_KEY", "test-key")
    if value is None:
        monkeypatch.delenv("AGENT_LLM_BASE_URL", raising=False)
    else:
        monkeypatch.setenv("AGENT_LLM_BASE_URL", value)

    assert agentcc_llm_kwargs() == {
        "base_url": "https://gateway.futureagi.com/v1",
        "api_key": "test-key",
    }


def test_agentcc_env_overrides(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("AGENT_LLM_API_KEY", " test-key ")
    monkeypatch.setenv("AGENT_LLM_BASE_URL", "http://localhost:8080/v1")

    assert agentcc_llm_kwargs() == {
        "base_url": "http://localhost:8080/v1",
        "api_key": "test-key",
    }


def test_agentcc_kwargs_build_openai_llm(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("AGENT_LLM_API_KEY", "test-key")
    monkeypatch.delenv("AGENT_LLM_BASE_URL", raising=False)

    llm = openai.LLM(model="gpt-4o-mini", temperature=0.2, **agentcc_llm_kwargs())

    assert llm.model == "gpt-4o-mini"
