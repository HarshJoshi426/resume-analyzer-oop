import pdfplumber

from parsers.base_parser import BaseParser


class PDFParser(BaseParser):
    """Parser for extracting text from PDF files."""

    def parse(self, file_path: str) -> str:
        with pdfplumber.open(file_path) as pdf:
            text = []

            for page in pdf.pages:
                page_text = page.extract_text()

                if page_text:
                    text.append(page_text)

        return "\n".join(text)