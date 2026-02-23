# 🔐 Password Generator

A secure command-line password generator built in Python using the `secrets` module — cryptographically secure, not just random!

---

## ✨ Features

| Feature | Detail |
|---|---|
| **Secure generation** | Uses Python's `secrets` module (cryptographically secure) |
| **Custom length** | 4 to 64 characters |
| **Character sets** | Uppercase, lowercase, digits, symbols — toggle each |
| **Exclude ambiguous** | Remove confusing chars like 0/O/l/I/1 |
| **Strength meter** | Weak → Fair → Good → Strong → Very Strong |
| **Quick generate** | One command, sensible defaults, instant password |
| **Multi generate** | Generate up to 20 passwords at once |
| **Clipboard copy** | Auto-copies to clipboard with pyperclip |

---

## 📦 Installation

```bash
pip install pyperclip
```

> Works without pyperclip too — just won't auto-copy to clipboard.

---

## 🚀 How to Run

```bash
python password_generator.py
```

---

## 🖥️ Usage

```
passgen> quick           → instant 16-char secure password (copied!)
passgen> generate        → guided custom password builder
passgen> multi           → generate 1-20 passwords at once
passgen> help            → show all commands
passgen> quit            → exit
```

### Example output:
```
  Password : X#9kL$mQ2@nR7vWp
  Strength : Very Strong  [##################]
  Length   : 16 characters
  Clipboard: Copied! ✔
```

---

## 🔒 Why `secrets` and not `random`?

Python's `random` module is **not** secure for passwords — it's predictable.
`secrets` uses the OS's cryptographically secure random source, making passwords practically impossible to guess.

---

## 📁 Project Structure

```
password-generator-python/
├── password_generator.py    ← main script
└── README.md
```

---

## 🌱 Ideas to Extend

- [ ] Save passwords to an encrypted file
- [ ] Add a `--length` CLI flag for non-interactive use
- [ ] Build a Flask web version
- [ ] Add a pronounceable password mode

---

## 📄 License

MIT — free to use, modify, and share.
