"""PRODIGY_CS_01 - Caesar Cipher Desktop Application (Tkinter)."""

from __future__ import annotations

import tkinter as tk
from tkinter import ttk

from caesar_cipher import CaesarCipherError, decrypt_text, encrypt_text, parse_shift

# Cybersecurity dark navy theme palette
BG_NAVY = "#0A1120"
CARD_BG = "#111C33"
CARD_BORDER = "#1E3A5F"
INPUT_BG = "#0B1528"
TEXT_PRIMARY = "#F8FAFC"
TEXT_MUTED = "#94A3B8"
ELECTRIC_BLUE = "#2563EB"
ELECTRIC_BLUE_HOVER = "#1D4ED8"
CYAN_ACCENT = "#22D3EE"
CYAN_DARK = "#0E7490"
SUCCESS_GREEN = "#10B981"
ERROR_RED = "#F87171"
ERROR_BG = "#2A1215"
SUCCESS_BG = "#0D2A24"
NEUTRAL_BTN = "#1E293B"


class CaesarCipherApp:
    """Interactive Tkinter GUI for Caesar Cipher encryption and decryption."""

    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("PRODIGY_CS_01 | Caesar Cipher Tool")
        self.root.geometry("940x790")
        self.root.minsize(780, 720)
        self.root.configure(bg=BG_NAVY)

        self.shift_var = tk.StringVar(value="3")
        self.status_var = tk.StringVar(
            value="Ready. Enter a message and integer shift value to begin."
        )
        self._build_styles()
        self._build_ui()

    def _build_styles(self) -> None:
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except tk.TclError:
            pass

    def _make_card(self, parent: tk.Widget, title: str, subtitle: str = "") -> tk.Frame:
        outer = tk.Frame(
            parent,
            bg=CARD_BG,
            highlightbackground=CARD_BORDER,
            highlightthickness=1,
            bd=0,
        )
        outer.pack(fill="x", pady=(0, 12))

        header = tk.Frame(outer, bg=CARD_BG)
        header.pack(fill="x", padx=16, pady=(12, 6))

        tk.Label(
            header,
            text=title,
            bg=CARD_BG,
            fg=CYAN_ACCENT,
            font=("Segoe UI", 11, "bold"),
            anchor="w",
        ).pack(side="left")

        if subtitle:
            tk.Label(
                header,
                text=subtitle,
                bg=CARD_BG,
                fg=TEXT_MUTED,
                font=("Segoe UI", 9),
                anchor="e",
            ).pack(side="right")

        body = tk.Frame(outer, bg=CARD_BG)
        body.pack(fill="both", expand=True, padx=16, pady=(0, 14))
        return body

    def _make_button(
        self,
        parent: tk.Widget,
        text: str,
        command: object,
        bg: str,
        fg: str = TEXT_PRIMARY,
        active_bg: str | None = None,
    ) -> tk.Button:
        return tk.Button(
            parent,
            text=text,
            command=command,
            bg=bg,
            fg=fg,
            activebackground=active_bg or bg,
            activeforeground=TEXT_PRIMARY,
            relief="flat",
            bd=0,
            padx=16,
            pady=8,
            cursor="hand2",
            font=("Segoe UI", 10, "bold"),
        )

    def _build_ui(self) -> None:
        container = tk.Frame(self.root, bg=BG_NAVY)
        container.pack(fill="both", expand=True, padx=22, pady=18)

        # Header banner
        header_frame = tk.Frame(container, bg=BG_NAVY)
        header_frame.pack(fill="x", pady=(0, 14))

        tk.Label(
            header_frame,
            text="CAESAR CIPHER STUDIO",
            bg=BG_NAVY,
            fg=TEXT_PRIMARY,
            font=("Segoe UI", 18, "bold"),
        ).pack(anchor="w")
        tk.Label(
            header_frame,
            text="Prodigy Infotech Cyber Security Internship  |  Task 01 (PRODIGY_CS_01)",
            bg=BG_NAVY,
            fg=CYAN_ACCENT,
            font=("Segoe UI", 10),
        ).pack(anchor="w", pady=(2, 0))

        # Section 1: Message Input
        input_body = self._make_card(
            container,
            "1. MESSAGE INPUT",
            "Preserves case, digits, spaces, and punctuation",
        )
        self.input_text = tk.Text(
            input_body,
            height=4,
            bg=INPUT_BG,
            fg=TEXT_PRIMARY,
            insertbackground=CYAN_ACCENT,
            relief="flat",
            highlightbackground=CARD_BORDER,
            highlightthickness=1,
            font=("Consolas", 11),
            wrap="word",
            padx=10,
            pady=8,
        )
        self.input_text.pack(fill="x")

        # Section 2: Shift Configuration & Controls
        shift_body = self._make_card(
            container,
            "2. SHIFT VALUE & OPERATIONS",
            "Supports positive, negative, zero, and large integers",
        )
        controls_row = tk.Frame(shift_body, bg=CARD_BG)
        controls_row.pack(fill="x")

        tk.Label(
            controls_row,
            text="Shift Key (k):",
            bg=CARD_BG,
            fg=TEXT_PRIMARY,
            font=("Segoe UI", 10, "bold"),
        ).pack(side="left", padx=(0, 8))

        self.shift_entry = tk.Entry(
            controls_row,
            textvariable=self.shift_var,
            width=12,
            bg=INPUT_BG,
            fg=CYAN_ACCENT,
            insertbackground=CYAN_ACCENT,
            relief="flat",
            highlightbackground=CARD_BORDER,
            highlightthickness=1,
            font=("Consolas", 12, "bold"),
            justify="center",
        )
        self.shift_entry.pack(side="left", ipady=5, padx=(0, 18))

        self.encrypt_btn = self._make_button(
            controls_row,
            "Encrypt",
            self.on_encrypt,
            bg=ELECTRIC_BLUE,
            active_bg=ELECTRIC_BLUE_HOVER,
        )
        self.encrypt_btn.pack(side="left", padx=(0, 8))

        self.decrypt_btn = self._make_button(
            controls_row,
            "Decrypt",
            self.on_decrypt,
            bg=CYAN_DARK,
            active_bg="#0891B2",
        )
        self.decrypt_btn.pack(side="left", padx=(0, 8))

        self.copy_btn = self._make_button(
            controls_row,
            "Copy Result",
            self.on_copy,
            bg=NEUTRAL_BTN,
            active_bg="#334155",
        )
        self.copy_btn.pack(side="right", padx=(8, 0))

        self.clear_btn = self._make_button(
            controls_row,
            "Clear",
            self.on_clear,
            bg=NEUTRAL_BTN,
            active_bg="#334155",
        )
        self.clear_btn.pack(side="right")

        # Section 3: Output Display
        output_body = self._make_card(
            container,
            "3. PROCESSED RESULT",
            "Read-only output",
        )
        self.output_text = tk.Text(
            output_body,
            height=4,
            bg=INPUT_BG,
            fg=CYAN_ACCENT,
            relief="flat",
            highlightbackground=CARD_BORDER,
            highlightthickness=1,
            font=("Consolas", 11),
            wrap="word",
            padx=10,
            pady=8,
            state="disabled",
        )
        self.output_text.pack(fill="x")

        # Status / Feedback banner
        self.status_banner = tk.Label(
            container,
            textvariable=self.status_var,
            bg=CARD_BG,
            fg=TEXT_MUTED,
            font=("Segoe UI", 10),
            anchor="w",
            padx=14,
            pady=8,
            highlightbackground=CARD_BORDER,
            highlightthickness=1,
        )
        self.status_banner.pack(fill="x", pady=(0, 12))

        # Section 4: Educational Explanation
        info_body = self._make_card(
            container,
            "HOW THE CAESAR CIPHER WORKS",
            "Classical Substitution Algorithm",
        )
        explanation = (
            "The Caesar Cipher shifts each alphabetic letter by a fixed integer key k modulo 26:\n"
            "  • Encryption: E(x) = (x + k) mod 26    |    Decryption: D(x) = (x - k) mod 26\n"
            "Uppercase and lowercase letters wrap within A–Z and a–z, while spaces, numbers, and "
            "punctuation remain unchanged. Because only 25 non-trivial shifts exist, Caesar Cipher "
            "is intended for educational cryptography demonstrations rather than modern security."
        )
        tk.Label(
            info_body,
            text=explanation,
            bg=CARD_BG,
            fg=TEXT_MUTED,
            font=("Segoe UI", 9),
            justify="left",
            anchor="w",
            wraplength=840,
        ).pack(fill="x")

    def _get_message(self) -> str:
        # Remove only the single trailing newline Tkinter Text always appends.
        raw = self.input_text.get("1.0", "end")
        return raw[:-1] if raw.endswith("\n") else raw

    def _set_output(self, value: str) -> None:
        self.output_text.configure(state="normal")
        self.output_text.delete("1.0", "end")
        if value:
            self.output_text.insert("1.0", value)
        self.output_text.configure(state="disabled")

    def get_output(self) -> str:
        raw = self.output_text.get("1.0", "end")
        return raw[:-1] if raw.endswith("\n") else raw

    def _set_status(self, message: str, kind: str = "info") -> None:
        self.status_var.set(message)
        if kind == "error":
            self.status_banner.configure(bg=ERROR_BG, fg=ERROR_RED)
        elif kind == "success":
            self.status_banner.configure(bg=SUCCESS_BG, fg=SUCCESS_GREEN)
        else:
            self.status_banner.configure(bg=CARD_BG, fg=TEXT_MUTED)

    def _process(self, mode: str) -> None:
        message = self._get_message()
        raw_shift = self.shift_var.get()
        try:
            shift = parse_shift(raw_shift)
            if mode == "encrypt":
                result = encrypt_text(message, shift, allow_empty=False)
                action_label = "Encrypted"
            else:
                result = decrypt_text(message, shift, allow_empty=False)
                action_label = "Decrypted"
        except CaesarCipherError as exc:
            self._set_output("")
            self._set_status(f"Error: {exc}", kind="error")
            return

        self._set_output(result)
        effective = shift % 26
        self._set_status(
            f"{action_label} {len(message)} character(s) using shift {shift} (effective mod 26: {effective}).",
            kind="success",
        )

    def on_encrypt(self) -> None:
        """Encrypt the input message using the provided shift key."""
        self._process("encrypt")

    def on_decrypt(self) -> None:
        """Decrypt the input message using the provided shift key."""
        self._process("decrypt")

    def on_copy(self) -> None:
        """Copy the output result to the system clipboard."""
        result = self.get_output()
        if not result:
            self._set_status("Nothing to copy. Generate a result first.", kind="error")
            return
        self.root.clipboard_clear()
        self.root.clipboard_append(result)
        self.root.update_idletasks()
        self._set_status("Result copied to clipboard.", kind="success")

    def on_clear(self) -> None:
        """Reset message input, output display, and status banner."""
        self.input_text.delete("1.0", "end")
        self._set_output("")
        self.shift_var.set("3")
        self._set_status("Cleared input and output fields.", kind="info")


def main() -> None:
    """Launch the Caesar Cipher Tkinter GUI."""
    root = tk.Tk()
    CaesarCipherApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
