import anthropic
import os
from app.utils.logger import logger

class LLMService:
    """
    Wrapper service for Anthropic API calls.
    Handles communication with Claude models.
    """
    
    def __init__(self):
        api_key = os.getenv("ANTHROPIC_API_KEY")
        if not api_key:
            logger.warning("ANTHROPIC_API_KEY not found in environment variables")
        
        self.client = anthropic.Anthropic(api_key=api_key)
        self.default_model = "claude-3-5-sonnet-20240620"

    async def chat_completion(self, system_prompt: str, user_message: str) -> str:
        try:
            # Synchronous call used in a wrapper; implementation varies based on specific task needs
            message = self.client.messages.create(
                model=self.default_model,
                max_tokens=1024,
                system=system_prompt,
                messages=[
                    {"role": "user", "content": user_message}
                ]
            )
            return message.content[0].text
        except Exception as e:
            logger.error(f"LLM completion error: {e}")
            raise e


# Singleton instance for use by other modules (e.g. app.agents.validator).
anthropic_client = LLMService()


class AzureOpenAIClient:
    """
    Wrapper service for Azure OpenAI API calls used by the Query Agent
    to generate SQL. Stubbed out — the existing QueryAgent.generate_sql()
    returns a hardcoded result, so this client doesn't need to make real
    API calls for the simulation to run end-to-end.
    """

    def __init__(self):
        self.api_key = os.getenv("AZURE_OPENAI_API_KEY")
        if not self.api_key:
            logger.info("AZURE_OPENAI_API_KEY not set — using stubbed client")

    async def complete(self, prompt: str) -> str:
        # Real implementation would call Azure OpenAI. For now we surface a
        # clear stub so any accidental invocation fails loudly instead of
        # returning silently-wrong data.
        raise NotImplementedError(
            "AzureOpenAIClient is a stub; QueryAgent.generate_sql() returns hardcoded SQL"
        )