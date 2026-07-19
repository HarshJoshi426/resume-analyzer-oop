from abc import ABC, abstractmethod

from models.resume import Resume
from models.job_description import JobDescription


class BasePromptBuilder(ABC):
    """Defines the interface for all prompt builders."""

    @abstractmethod
    def build(
        self,
        resume: Resume,
        job_description: JobDescription,
    ) -> str:
        pass