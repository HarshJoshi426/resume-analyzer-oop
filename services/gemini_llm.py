from typing import TypeVar

from google import genai
from google.genai import types
from pydantic import BaseModel

from config.settings import settings
from services.base_llm import BaseLLM

T = TypeVar("T", bound=BaseModel)


class GeminiLLM(BaseLLM):

    def __init__(self):
        self.client = genai.Client(api_key=settings.gemini_api_key)
        self.model = settings.gemini_model

    def generate(
        self,
        prompt: str,
        response_schema: type[T] | None = None,
    ) -> T | str:

        if response_schema is None:

            response = self.client.models.generate_content(
                model=self.model,
                contents=prompt,
            )

            return response.text

        response = self.client.models.generate_content(
            model=self.model,
            contents=prompt,
            config=types.GenerateContentConfig(
                response_mime_type="application/json",
                response_schema=response_schema,
            ),
        )

        return response_schema.model_validate_json(response.text)