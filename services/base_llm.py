from abc import ABC, abstractmethod
from typing import TypeVar

from pydantic import BaseModel

T = TypeVar("T", bound=BaseModel)


class BaseLLM(ABC):

    @abstractmethod
    def generate(
        self,
        prompt: str,
        response_schema: type[T] | None = None,
    ) -> T | str:
        """
        Generate a response from the LLM.

        If response_schema is provided, return an instance of that
        Pydantic model.

        Otherwise, return plain text.
        """
        pass