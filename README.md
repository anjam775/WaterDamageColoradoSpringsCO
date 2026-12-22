# Springs Dry Pros

Static referral site for water damage restoration in Colorado Springs, CO: waterdamagerestorationcoloradosprings.us.

- Edit pages in `scripts/content/*.html` (JSON meta block + HTML body). Shared values (brand, phone, domain) live in `SITE` in `scripts/build.py`.
- Static files (CSS, JS, images, `_headers`, robots) live in `static/`. The hero illustration is `scripts/hero.svg`.
- Build: `python3 scripts/build.py` writes the site to `public/`. Do not edit `public/` by hand.
- Audit: `python3 scripts/audit.py` must report `ISSUES: 0` before pushing.
- Cloudflare Pages: no build command, output directory `public`. `functions/` provides `/api/lead` (set `RESEND_API_KEY` and `LEAD_TO_EMAIL`).
- Progress: `STATUS.md`. Full step log: `RECORD_REGISTER.md`. Site plan: `PLAN.md`.
- Launch: follow `LAUNCH.md`. Change the phone with `python3 scripts/set_phone.py 719XXXXXXX`, then run `python3 scripts/launch_check.py`.
