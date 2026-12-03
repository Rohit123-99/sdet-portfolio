from pathlib import Path

from pypdf import PdfReader


def extract_pdf_text(receipt_path: Path) -> str:
    """Extract all available text from a native SauceDemo receipt."""
    reader = PdfReader(receipt_path)
    return "\n".join(page.extract_text() or "" for page in reader.pages)


def normalize_pdf_text(text: str) -> str:
    """Collapse extraction-specific whitespace while preserving content order."""
    return " ".join(text.split())
