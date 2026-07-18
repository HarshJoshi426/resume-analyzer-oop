from pathlib import Path

from parsers.base_parser import BaseParser
from parsers.docx_parser import DOCXParser
from parsers.pdf_parser import PDFParser


class ParserFactory:
    """Factory for selecting the appropriate document parser."""

    @staticmethod
    def get_parser(file_path: str) -> BaseParser:
        extension = Path(file_path).suffix.lower()

        if extension == ".pdf":
            return PDFParser()

        if extension == ".docx":
            return DOCXParser()

        raise ValueError(f"Unsupported file type: {extension}")