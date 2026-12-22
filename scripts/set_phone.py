#!/usr/bin/env python3
"""Swap the site phone number, then rebuild.   Usage: python3 scripts/set_phone.py 719XXXXXXX"""
import pathlib
import re
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent


def main():
    digits = re.sub(r"\D", "", " ".join(sys.argv[1:]))
    if len(digits) == 11 and digits[0] == "1":
        digits = digits[1:]
    if not re.fullmatch(r"[2-9]\d{2}[2-9]\d{6}", digits):
        sys.exit("Give a 10-digit US phone number.")
    display = f"({digits[:3]}) {digits[3:6]}-{digits[6:]}"
    path = HERE / "build.py"
    text = path.read_text()
    text, a = re.subn(r'"phone_display": "[^"]*"', f'"phone_display": "{display}"', text)
    text, b = re.subn(r'"phone_tel": "[^"]*"', f'"phone_tel": "+1{digits}"', text)
    if (a, b) != (1, 1):
        sys.exit("Phone fields not found in build.py; nothing was changed.")
    path.write_text(text)
    subprocess.run([sys.executable, str(HERE / "build.py")], check=True)
    print("Phone set to", display)


if __name__ == "__main__":
    main()
