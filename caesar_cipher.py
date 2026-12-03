"""Core Caesar Cipher encryption, decryption, and validation utilities."""

from __future__ import annotations


class CaesarCipherError(ValueError):
    """Raised when Caesar Cipher input validation fails."""


def parse_shift(raw_shift: str | int) -> int:
    """Parse and validate a shift value as an integer.

    Supports positive, negative, zero, and arbitrarily large integer shifts.
    Rejects booleans, floats, empty strings, and non-numeric values.
    """
    if isinstance(raw_shift, bool):
        raise CaesarCipherError("Shift value must be an integer, not a boolean.")

    if isinstance(raw_shift, int):
        return raw_shift

    if isinstance(raw_shift, str):
        cleaned = raw_shift.strip()
        if not cleaned:
            raise CaesarCipherError("Shift value is required. Enter an integer such as 3 or -5.")
        try:
            return int(cleaned, 10)
        except ValueError as exc:
            raise CaesarCipherError(
                f"Invalid shift value '{raw_shift}'. Please enter a whole integer (e.g., 3, -5, 29)."
            ) from exc

    raise CaesarCipherError("Shift value must be a valid integer.")


def validate_message(message: str) -> str:
    """Validate that the input message is a non-empty string."""
    if not isinstance(message, str):
        raise CaesarCipherError("Message must be text.")
    if message == "":
        raise CaesarCipherError("Message cannot be empty. Enter text to process.")
    return message


def _shift_char(char: str, effective_shift: int) -> str:
    """Shift a single ASCII alphabetic character by effective_shift (0..25)."""
    code = ord(char)
    if 65 <= code <= 90:  # Uppercase A-Z
        return chr(((code - 65 + effective_shift) % 26) + 65)
    if 97 <= code <= 122:  # Lowercase a-z
        return chr(((code - 97 + effective_shift) % 26) + 97)
    return char


def caesar_transform(text: str, shift: int, mode: str = "encrypt") -> str:
    """Transform text using the Caesar Cipher algorithm.

    Encryption: E(x) = (x + k) mod 26
    Decryption: D(x) = (x - k) mod 26

    Preserves uppercase, lowercase, spaces, digits, and punctuation.
    Returns an empty string safely if ``text`` is empty.
    """
    if not isinstance(text, str):
        raise CaesarCipherError("Input text must be a string.")
    validated_shift = parse_shift(shift)

    normalized_mode = mode.strip().lower()
    if normalized_mode not in {"encrypt", "decrypt"}:
        raise CaesarCipherError("Mode must be 'encrypt' or 'decrypt'.")

    signed_shift = validated_shift if normalized_mode == "encrypt" else -validated_shift
    effective_shift = signed_shift % 26

    if not text:
        return ""

    return "".join(_shift_char(ch, effective_shift) for ch in text)


def encrypt_text(text: str, shift: str | int, *, allow_empty: bool = True) -> str:
    """Encrypt text with the Caesar Cipher using shift ``k``."""
    if not allow_empty:
        validate_message(text)
    return caesar_transform(text, parse_shift(shift), mode="encrypt")


def decrypt_text(text: str, shift: str | int, *, allow_empty: bool = True) -> str:
    """Decrypt text encrypted with the Caesar Cipher using shift ``k``."""
    if not allow_empty:
        validate_message(text)
    return caesar_transform(text, parse_shift(shift), mode="decrypt")
