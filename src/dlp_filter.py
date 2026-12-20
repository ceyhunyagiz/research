import re
from dataclasses import dataclass, field
from typing import Dict, List


PATTERNS: Dict[str, re.Pattern] = {
    "email": re.compile(r"\b[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}\b"),
    "iban": re.compile(r"\bTR\d{2}(?:\s?\d{4}){5}\s?\d{2}\b"),
    "api_key": re.compile(
        r"\b(?:sk-(?:proj|test|demo|live|mock)-[A-Za-z0-9]{16,}|AIzaSy[A-Za-z0-9_-]{20,}|ghp_[A-Za-z0-9]{20,})\b"
    ),
    "phone": re.compile(r"(?<!\d)(?:\+90[\s-]?|0)?5\d{2}[\s-]?\d{3}[\s-]?\d{2}[\s-]?\d{2}(?!\d)"),
    "tc_format": re.compile(r"(?<!\d)[1-9]\d{10}(?!\d)"),
    "password": re.compile(
        r"(?i)\b(?:password|parola|sifre|şifre|pwd)\s*[:=]\s*([^\s,;]+)"
    ),
}


@dataclass
class DLPResult:
    original_text: str
    masked_text: str
    detected_categories: List[str] = field(default_factory=list)

    @property
    def has_sensitive(self) -> bool:
        return len(self.detected_categories) > 0


class DLPFilter:
    def __init__(self, patterns: Dict[str, re.Pattern] | None = None):
        self.patterns = patterns or PATTERNS

    def inspect_and_mask(self, text: str) -> DLPResult:
        if not text:
            return DLPResult(original_text="", masked_text="")

        masked = text
        found: List[str] = []

        for category, regex in self.patterns.items():
            if regex.search(masked):
                found.append(category)
                if category == "password":
                    masked = regex.sub(
                        lambda m: m.group(0).replace(m.group(1), "[REDACTED_PASSWORD]"),
                        masked,
                    )
                else:
                    masked = regex.sub(f"[REDACTED_{category.upper()}]", masked)

        return DLPResult(
            original_text=text,
            masked_text=masked,
            detected_categories=found,
        )