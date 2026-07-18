from docx import Document

from parsers.base_parser import BaseParser


class DOCXParser(BaseParser):
    """Parser for extracting text from DOCX files."""

    def parse(self, file_path: str) -> str:
        document = Document(file_path)

        text = []

        for paragraph in document.paragraphs:
            if paragraph.text.strip():
                text.append(paragraph.text)

        return "\n".join(text)