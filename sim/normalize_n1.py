"""Deterministic text normalization for the study's N1 input format."""

import hashlib
import re
import unicodedata


_REPLACEMENTS = str.maketrans(
    {
        "ß": "SS",
        "æ": "AE",
        "Æ": "AE",
        "œ": "OE",
        "Œ": "OE",
        "ø": "O",
        "Ø": "O",
        "ł": "L",
        "Ł": "L",
        "đ": "D",
        "Đ": "D",
        "þ": "TH",
        "Þ": "TH",
        "ð": "D",
        "Ð": "D",
        "ı": "I",
    }
)
_ASCII_UPPERCASE = str.maketrans("abcdefghijklmnopqrstuvwxyz", "ABCDEFGHIJKLMNOPQRSTUVWXYZ")
_NORMALIZED_PATTERN = re.compile(r"^[A-Z]+$")


def normalize_n1(text: str) -> str:
    """Normalize text to non-empty ASCII uppercase letters under N1 rules."""
    decomposed = unicodedata.normalize("NFD", text.translate(_REPLACEMENTS))
    normalized: list[str] = []

    for character in decomposed:
        if unicodedata.category(character) in {"Mn", "Mc", "Me"}:
            continue
        if character.isascii() and character.isdigit():
            raise ValueError(
                f"Digits are not allowed: {character!r} "
                f"(U+{ord(character):04X})"
            )
        if character.isspace() or unicodedata.category(character).startswith("P"):
            continue

        upper_character = character.translate(_ASCII_UPPERCASE)
        if "A" <= upper_character <= "Z":
            normalized.append(upper_character)
            continue

        raise ValueError(
            f"Unsupported character: {character!r} (U+{ord(character):04X})"
        )

    result = "".join(normalized)
    if not result:
        raise ValueError("Normalization produced an empty result")
    if not _NORMALIZED_PATTERN.fullmatch(result):
        raise ValueError("Normalization did not produce ASCII uppercase letters")
    return result


def sha256_hex(text: str) -> str:
    """Return the lowercase hexadecimal SHA-256 digest of UTF-8 encoded text."""
    return hashlib.sha256(text.encode("utf-8")).hexdigest()
