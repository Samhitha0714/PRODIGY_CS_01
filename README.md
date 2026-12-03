# PRODIGY_CS_01 – Caesar Cipher Studio

**Internship Reference:** Prodigy Infotech – Cyber Security Internship  
**Task Number:** Task 01 (`PRODIGY_CS_01`)

---

## 1. Project Objective
Develop an independent, user-friendly Python desktop application that encrypts and decrypts text using the classical Caesar Cipher algorithm while preserving formatting and validating user inputs.

## 2. Task Description
The Caesar Cipher is a substitution cipher that shifts each alphabetic letter by a fixed integer key `k` modulo 26:
- **Encryption:** $E(x) = (x + k) \bmod 26$
- **Decryption:** $D(x) = (x - k) \bmod 26$

Non-alphabetic characters (spaces, punctuation, digits) remain unchanged, and letter casing (uppercase `A–Z` and lowercase `a–z`) is preserved.

## 3. Features
- Separate **Message Input**, **Shift Value**, and **Processed Result** sections
- **Encrypt** and **Decrypt** controls with integer shift validation
- Support for positive, negative, zero, and arbitrarily large shifts (`k mod 26`)
- Preserves uppercase, lowercase, spaces, digits, and punctuation
- **Copy Result** button (system clipboard integration) and **Clear** button
- Graceful handling of empty messages and invalid shifts with clear inline error feedback
- Built-in educational explanation of how the Caesar Cipher works
- Dark-navy, electric-blue, and cyan cybersecurity-themed Tkinter UI

## 4. Technologies Used
- Python 3.11+ (tested on Python 3.12.4)
- `tkinter` (Python standard library GUI)
- `pytest` (automated unit and GUI tests)

## 5. Project Structure
```text
PRODIGY_CS_01/
├── main.py
├── caesar_cipher.py
├── requirements.txt
├── .gitignore
├── README.md
├── tests/
│   └── test_caesar_cipher.py
└── screenshots/
    └── caesar_cipher_ui.png
```

## 6. Installation Instructions (Windows PowerShell)
```powershell
git clone https://github.com/<your-username>/PRODIGY_CS_01.git
cd PRODIGY_CS_01
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

## 7. Dependency Installation (Windows PowerShell)
```powershell
pip install -r requirements.txt
```
*(Note: Runtime GUI uses Python's built-in `tkinter`; `pytest` is used for automated testing.)*

## 8. Execution Commands (Windows PowerShell)
```powershell
python main.py
```

## 9. Usage Instructions
1. Enter your plaintext or ciphertext in the **Message Input** box.
2. Enter an integer shift key `k` (for example `3`, `-5`, `0`, or `29`).
3. Click **Encrypt** or **Decrypt** to view the transformed text in **Processed Result**.
4. Click **Copy Result** to copy the output to the clipboard or **Clear** to reset all fields.

## 10. Testing Instructions (Windows PowerShell)
```powershell
python -m pytest -v
```
Tests verify positive/negative/zero/large shifts, mixed-case/digit/punctuation preservation, empty message validation, invalid shift rejection, and Tkinter GUI controls.

## 11. Screenshots
![PRODIGY_CS_01 Caesar Cipher UI](screenshots/caesar_cipher_ui.png)

## 12. Limitations
- Only 25 non-trivial shifts exist in the 26-letter English alphabet, making Caesar Cipher vulnerable to trivial brute-force and frequency analysis attacks.
- Non-ASCII accented characters are left unchanged rather than shifted.

## 13. Ethical Considerations
- Intended strictly for cryptography education and historical cipher demonstrations.
- Never use Caesar Cipher to protect real passwords, personal data, or sensitive communications.
