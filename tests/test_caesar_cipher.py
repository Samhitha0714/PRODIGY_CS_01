"""Automated test suite for PRODIGY_CS_01 (Caesar Cipher)."""

import tkinter as tk
import pytest

from caesar_cipher import (
    CaesarCipherError,
    caesar_transform,
    decrypt_text,
    encrypt_text,
    parse_shift,
    validate_message,
)
from main import CaesarCipherApp


class TestCaesarCore:
    def test_encrypt_basic_positive_shift(self):
        assert encrypt_text("HELLO", 3) == "KHOOR"
        assert encrypt_text("xyz", 3) == "abc"

    def test_decrypt_basic_positive_shift(self):
        assert decrypt_text("KHOOR", 3) == "HELLO"
        assert decrypt_text("abc", 3) == "xyz"

    def test_preserves_mixed_case_spaces_digits_punctuation(self):
        message = "Attack at Dawn! 2026 #Cyber-Shield_01?"
        encrypted = encrypt_text(message, 5)
        assert encrypted == "Fyyfhp fy Ifbs! 2026 #Hdgjw-Xmnjqi_01?"
        assert decrypt_text(encrypted, 5) == message

    def test_negative_shift(self):
        assert encrypt_text("Hello, World!", -3) == "Ebiil, Tloia!"
        assert decrypt_text("Ebiil, Tloia!", -3) == "Hello, World!"

    def test_zero_shift(self):
        text = "Zero Shift 123!"
        assert encrypt_text(text, 0) == text
        assert decrypt_text(text, 0) == text

    def test_large_shifts_positive_and_negative(self):
        text = "Prodigy Infotech 2026!"
        assert encrypt_text(text, 29) == encrypt_text(text, 3)
        assert encrypt_text(text, 2600) == text
        assert encrypt_text(text, -29) == encrypt_text(text, -3)
        assert decrypt_text(encrypt_text(text, 1005), 1005) == text

    def test_empty_message_behavior(self):
        assert encrypt_text("", 5) == ""
        assert decrypt_text("", 5) == ""
        with pytest.raises(CaesarCipherError):
            encrypt_text("", 5, allow_empty=False)
        with pytest.raises(CaesarCipherError):
            validate_message("")

    @pytest.mark.parametrize("bad_shift", ["", "   ", "abc", "3.14", True, False, None])
    def test_invalid_shift_raises_error(self, bad_shift):
        with pytest.raises(CaesarCipherError):
            parse_shift(bad_shift)  # type: ignore[arg-type]

    def test_invalid_mode_raises_error(self):
        with pytest.raises(CaesarCipherError):
            caesar_transform("abc", 3, mode="hash")


class TestCaesarGUI:
    @pytest.fixture
    def app(self):
        root = tk.Tk()
        root.withdraw()
        instance = CaesarCipherApp(root)
        yield instance
        root.destroy()

    def test_gui_encrypt_decrypt_copy_clear(self, app: CaesarCipherApp):
        app.input_text.insert("1.0", "CyberShield 101!")
        app.shift_var.set("7")
        app.on_encrypt()
        encrypted = app.get_output()
        assert encrypted == "JfilyZoplsk 101!"

        app.on_copy()
        assert app.root.clipboard_get() == encrypted

        app.input_text.delete("1.0", "end")
        app.input_text.insert("1.0", encrypted)
        app.on_decrypt()
        assert app.get_output() == "CyberShield 101!"

        app.on_clear()
        assert app.get_output() == ""
        assert app.shift_var.get() == "3"

    def test_gui_validation_errors(self, app: CaesarCipherApp):
        # Empty message error
        app.input_text.delete("1.0", "end")
        app.shift_var.set("3")
        app.on_encrypt()
        assert "Error:" in app.status_var.get()
        assert app.get_output() == ""

        # Invalid shift error
        app.input_text.insert("1.0", "Test")
        app.shift_var.set("not_a_number")
        app.on_encrypt()
        assert "Error:" in app.status_var.get()
        assert app.get_output() == ""
