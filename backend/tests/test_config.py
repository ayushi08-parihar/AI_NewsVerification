from pydantic import SecretStr

from app.core.config import Settings


def test_auto_provider_requires_a_non_empty_api_key() -> None:
    assert not Settings(openai_api_key=SecretStr("")).use_openai
    assert Settings(openai_api_key=SecretStr("configured-key")).use_openai
