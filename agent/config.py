from __future__ import annotations

import os

from livekit.plugins import deepgram


def build_deepgram_stt(api_key: str, model: str):
    """Flux uses Deepgram's v2 API; Nova models use the v1 API."""
    if model.startswith("flux-"):
        return deepgram.STTv2(api_key=api_key, model=model)
    return deepgram.STT(api_key=api_key, model=model)


AGENTCC_DEFAULT_BASE_URL = "https://gateway.futureagi.com/v1"


def agentcc_llm_kwargs() -> dict[str, str]:
    """Connection settings for the OpenAI-compatible Agent Command Center gateway."""
    api_key = os.environ.get("AGENT_LLM_API_KEY", "").strip()
    if not api_key:
        raise ValueError("Set AGENT_LLM_API_KEY to an Agent Command Center API key.")
    base_url = os.environ.get("AGENT_LLM_BASE_URL", "").strip() or AGENTCC_DEFAULT_BASE_URL
    return {"base_url": base_url, "api_key": api_key}
