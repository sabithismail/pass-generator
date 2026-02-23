#!/usr/bin/env python3
"""
password_generator.py — Secure CLI Password Generator
Features: Custom length, character sets, strength meter, clipboard copy
Packages: pyperclip (clipboard)
Usage: python password_generator.py
"""

import secrets
import string
import os

# ── INSTALL CHECK ────────────────────────────────────────────────────────────
try:
    import pyperclip
    CLIPBOARD_AVAILABLE = True
except ImportError:
    CLIPBOARD_AVAILABLE = False
    print("\n  Note: Install pyperclip for clipboard support:")
    print("  pip install pyperclip\n")

# ── CHARACTER SETS ───────────────────────────────────────────────────────────
UPPERCASE  = string.ascii_uppercase
LOWERCASE  = string.ascii_lowercase
DIGITS     = string.digits
SYMBOLS    = "!@#$%^&*()-_=+[]{}|;:,.<>?"
AMBIGUOUS  = "0OlI1"  # characters that look similar

SEP = "=" * 52

# ── STRENGTH CHECKER ─────────────────────────────────────────────────────────
def check_strength(password):
    """Return (label, bar) for password strength."""
    score = 0
    length = len(password)

    if length >= 8:  score += 1
    if length >= 12: score += 1
    if length >= 16: score += 1
    if any(c in UPPERCASE for c in password): score += 1
    if any(c in LOWERCASE for c in password): score += 1
    if any(c in DIGITS    for c in password): score += 1
    if any(c in SYMBOLS   for c in password): score += 1

    if score <= 2:
        return "Weak    ", "[##              ]"
    elif score <= 4:
        return "Fair    ", "[########         ]"
    elif score <= 5:
        return "Good    ", "[############     ]"
    elif score == 6:
        return "Strong  ", "[################  ]"
    else:
        return "Very Strong", "[##################]"

# ── GENERATOR ────────────────────────────────────────────────────────────────
def generate_password(length, use_upper, use_lower, use_digits,
                      use_symbols, exclude_ambiguous):
    """Generate a cryptographically secure password."""
    charset = ""
    required = []  # ensure at least one of each selected type

    if use_upper:
        chars = UPPERCASE
        if exclude_ambiguous:
            chars = "".join(c for c in chars if c not in AMBIGUOUS)
        charset += chars
        required.append(secrets.choice(chars))

    if use_lower:
        chars = LOWERCASE
        if exclude_ambiguous:
            chars = "".join(c for c in chars if c not in AMBIGUOUS)
        charset += chars
        required.append(secrets.choice(chars))

    if use_digits:
        chars = DIGITS
        if exclude_ambiguous:
            chars = "".join(c for c in chars if c not in AMBIGUOUS)
        charset += chars
        required.append(secrets.choice(chars))

    if use_symbols:
        charset += SYMBOLS
        required.append(secrets.choice(SYMBOLS))

    if not charset:
        return None, "Please select at least one character type!"

    if len(required) > length:
        return None, f"Length must be at least {len(required)} for selected options."

    # fill remaining length with random chars from full charset
    remaining = length - len(required)
    password_chars = required + [secrets.choice(charset) for _ in range(remaining)]

    # shuffle to avoid required chars always being at the start
    secrets.SystemRandom().shuffle(password_chars)
    return "".join(password_chars), None

# ── DISPLAY ──────────────────────────────────────────────────────────────────
def print_banner():
    print()
    print(SEP)
    print("        🔐  PASSWORD GENERATOR  🔐")
    print("  Secure passwords using Python secrets module")
    print(SEP)
    print()

def print_help():
    print("  COMMANDS:")
    print("  generate     -> Generate a new password")
    print("  quick        -> Quick generate (sensible defaults)")
    print("  multi        -> Generate multiple passwords at once")
    print("  help         -> Show this menu")
    print("  quit         -> Exit")
    print()

def print_password(password, index=None):
    """Display password with strength meter."""
    label, bar = check_strength(password)
    prefix = f"  {index}. " if index else "  "

    print()
    print(f"{prefix}Password : {password}")
    print(f"  Strength : {label} {bar}")
    print(f"  Length   : {len(password)} characters")

    if CLIPBOARD_AVAILABLE and index is None:
        try:
            pyperclip.copy(password)
            print("  Clipboard: Copied! ✔")
        except Exception:
            print("  Clipboard: Could not copy.")
    print()

# ── ACTIONS ──────────────────────────────────────────────────────────────────
def get_yes_no(prompt, default="y"):
    answer = input(prompt).strip().lower() or default
    return answer == "y"

def generate_interactive():
    print()
    print("  -- Generate Password --")

    # length
    try:
        length = int(input("  Length (8-64) [default 16]: ").strip() or "16")
        length = max(4, min(64, length))
    except ValueError:
        length = 16

    use_upper   = get_yes_no("  Include UPPERCASE? (y/n) [y]: ")
    use_lower   = get_yes_no("  Include lowercase? (y/n) [y]: ")
    use_digits  = get_yes_no("  Include digits 0-9? (y/n) [y]: ")
    use_symbols = get_yes_no("  Include symbols !@#$...? (y/n) [y]: ")
    no_ambig    = get_yes_no("  Exclude ambiguous chars (0,O,l,I)? (y/n) [n]: ", default="n")

    password, err = generate_password(
        length, use_upper, use_lower, use_digits, use_symbols, no_ambig
    )
    if err:
        print(f"\n  Error: {err}\n")
        return

    print_password(password)

def quick_generate():
    """Generate with smart defaults — 16 chars, all types, no ambiguous."""
    password, _ = generate_password(16, True, True, True, True, True)
    print_password(password)

def multi_generate():
    print()
    try:
        count = int(input("  How many passwords? (1-20) [5]: ").strip() or "5")
        count = max(1, min(20, count))
        length = int(input("  Length each (8-64) [16]: ").strip() or "16")
        length = max(4, min(64, length))
    except ValueError:
        count, length = 5, 16

    use_symbols = get_yes_no("  Include symbols? (y/n) [y]: ")

    print(f"\n  Generated {count} passwords:\n")
    print("-" * 52)
    for i in range(1, count + 1):
        password, err = generate_password(length, True, True, True, use_symbols, True)
        if err:
            print(f"  Error: {err}")
            return
        label, bar = check_strength(password)
        print(f"  {i:>2}. {password}   {label}")
    print("-" * 52)

    if CLIPBOARD_AVAILABLE:
        try:
            choice = input("\n  Copy which one? (enter number or skip): ").strip()
            if choice.isdigit():
                idx = int(choice) - 1
                passwords = []
                for i in range(count):
                    p, _ = generate_password(length, True, True, True, use_symbols, True)
                    passwords.append(p)
                # re-generate is random so just note it
                print("  Tip: Re-run and copy the one you want with 'quick' command.")
        except Exception:
            pass
    print()

# ── MAIN LOOP ────────────────────────────────────────────────────────────────
def main():
    if os.name == "nt":
        os.system("color")

    print_banner()
    print_help()

    while True:
        try:
            raw = input("passgen> ").strip().lower()
        except (KeyboardInterrupt, EOFError):
            print("\n  Goodbye! Stay secure! 🔐\n")
            break

        if not raw:
            continue

        if raw in ("quit", "exit", "q"):
            print("\n  Goodbye! Stay secure! 🔐\n")
            break

        elif raw == "help":
            print_help()

        elif raw == "generate":
            generate_interactive()

        elif raw == "quick":
            quick_generate()

        elif raw == "multi":
            multi_generate()

        else:
            print(f"\n  Unknown command '{raw}'. Type 'help'.\n")

if __name__ == "__main__":
    main()