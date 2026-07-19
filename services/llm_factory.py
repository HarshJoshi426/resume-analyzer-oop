from services.gemini_llm import GeminiLLM


class LLMFactory:

    @staticmethod
    def get_llm(provider: str):

        provider = provider.lower()

        if provider == "gemini":
            return GeminiLLM()

        raise ValueError(f"Unsupported LLM provider: {provider}")