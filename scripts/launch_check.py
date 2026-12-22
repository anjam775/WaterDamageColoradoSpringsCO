#!/usr/bin/env python3
"""Go / no-go check before the custom domain is connected.   Usage: python3 scripts/launch_check.py"""
import pathlib
import re
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from build import SITE  # noqa: E402

OUT = HERE.parent / "public"


def main():
    digits = re.sub(r"\D", "", SITE["phone_tel"])[-10:]
    host = SITE["domain"].split("//")[1]
    pages = list(OUT.rglob("*.html"))
    sitemap = (OUT / "sitemap.xml").read_text()
    audit = subprocess.run([sys.executable, str(HERE / "audit.py")], capture_output=True, text=True)
    checks = [
        ("Phone is a real number, not a 555 test number", digits[3:6] != "555"),
        ("Every page shows only the current phone link",
         all(set(re.findall(r'href="tel:([^"]+)"', p.read_text())) == {SITE["phone_tel"]} for p in pages)),
        ("Audit reports 0 issues", audit.returncode == 0),
        ("Sitemap uses the live domain", sitemap.count("<loc>") == sitemap.count(f"<loc>{SITE['domain']}/")),
        ("robots.txt points to the live sitemap", f"https://{host}/sitemap.xml" in (OUT / "robots.txt").read_text()),
        ("No indexable page carries a noindex tag",
         all("noindex" not in p.read_text() for p in pages if p.name != "404.html")),
        ("Security headers and form function are present",
         (OUT / "_headers").exists() and (HERE.parent / "functions/api/lead.js").exists()),
    ]
    for name, ok in checks:
        print("PASS" if ok else "FAIL", "-", name)
    ready = all(ok for _, ok in checks)
    print("\nREADY TO LAUNCH" if ready else "\nNOT READY: fix the FAIL lines first")
    sys.exit(0 if ready else 1)


if __name__ == "__main__":
    main()
