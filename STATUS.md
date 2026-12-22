# STATUS: Springs Dry Pros (waterdamagerestorationcoloradosprings.us)

**Last updated:** 2026-12-22 · **Current build:** Build 6 in progress (launch prep done, waiting on owner items) · **Repo:** github.com/anjam775/WaterDamageColoradoSpringsCO

Updated after every step and build. Every step is also logged in `RECORD_REGISTER.md`.

## Project at a glance

| Item | Value |
|---|---|
| Niche | Water damage restoration, with flood, sewage and mold services |
| City | Colorado Springs, Colorado (El Paso County) |
| Brand | Springs Dry Pros |
| Domain | waterdamagerestorationcoloradosprings.us (no registry record on 2026-12-22; **not registered yet**) |
| Primary keyword | water damage restoration colorado springs: 720/mo, KD 22, CPC $58.80 (Semrush, Dec 2026) |
| Call routing | LeadSmart, referral wording |
| Phone | **Temporary (800) 555-0199.** Swap in `scripts/build.py`, `SITE`, before launch. 719 number preferred |
| Business type | Service-area business; no address, hours, email, license, years or 24/7 claims |
| Owner on legal pages | Anjam Javed |
| Hosting | Cloudflare Pages: no build command, output directory `public` |
| Form | `/contact/` to `/api/lead` to Resend. Needs `RESEND_API_KEY`, `LEAD_TO_EMAIL` (optional `LEAD_FROM_EMAIL`) |
| Criteria | "Local Service Site SEO Criteria & AI Prompt" (Claude doc) |

## Previous steps (done)
- Build 1: home, About, Contact, legal pages, form, technical setup
- Build 2: services hub and 4 service pages
- Build 3: last 4 service pages
- Build 4: locations hub and 6 area pages

## Previous step: Build 5 (done)
- Guides hub, 5 guides and a 73-term glossary; "Guides" added to the menu, both added to the footer

| Page | Primary keyword (Semrush US, Dec 22 2026) | Words | Longest page read (est.) |
|---|---|---|---|
| /blog/asbestos-testing-colorado-springs/ | asbestos testing colorado springs (140 / KD 4); group 240 | 1,657 | InspectAndTest ~2,000 |
| /blog/does-homeowners-insurance-cover-water-damage/ | does homeowners insurance cover water damage (3,600 / KD 41, national) | 1,634 | The Zebra ~1,400 |
| /blog/flood-insurance-colorado/ | flood insurance colorado (140 / KD 2) | 1,611 | Kin ~2,100 |
| /blog/how-long-to-dry-out-water-damage/ | how long does it take to dry out water damage (30 / KD 9) | 1,575 | SERVPRO ~1,350 |
| /blog/water-damage-restoration-cost/ | water damage restoration cost (1,000 / KD 20, national) | 1,401 | HomeAdvisor ~2,000 |

- Three guides are shorter than the longest page read. They were not padded to match
- Each guide links to the other 4, its main page and 4 areas. Every service page lists 3 guides and links to 2 in the text
- Audit: 0 issues on 32 pages, sitemap 31 URLs. Reading grades 5.5-7.4 on the guides
- Prices shown in the cost and flood guides are published figures credited to HomeAdvisor, Kin and the state, not quotes
- **Re-check by March 19, 2027:** the flood guide says federal flood insurance is authorized through that date

## Current step: Build 6 (launch), in progress
Done:
- `LAUNCH.md`: the full go-live checklist
- `scripts/set_phone.py`: changes the phone number across the site in one command
- `scripts/launch_check.py`: go or no-go check. Today it fails on one line only, the temporary phone number
- Security headers allow Cloudflare Web Analytics
- Home page trimmed from 2,123 to 1,800 words
- Contact form code retested with a simulated email service: missing keys, bad ZIP, good lead and spam all behave correctly
- In-text source links added: 80 links on 20 pages, placed on the phrase that relies on each source and opening in a new tab. The Sources list stays at the bottom. `audit.py` now requires at least 2 on every page that lists sources
- **Open item:** re-open every external link before launch to confirm that it still loads (only two could be opened on this pass)
- Domain checked again: no registry record on 2026-12-22

Waiting: phone number, domain, Cloudflare project, Resend key and lead inbox. **Do not connect the domain while the temporary number is on the site.**

## Next step
Owner: steps 1 and 3 in `LAUNCH.md`. Then Claude sets the phone number.

## Needed from the owner
- [ ] Register the domain at Spaceship
- [ ] LeadSmart tracking number
- [ ] LeadSmart payout for water damage and mold calls in Colorado Springs
- [ ] Resend API key and the inbox for form leads

## Parked until real data exists
Business email · social profiles · reviewer or owner bio · job photos and case studies · reviews · price ranges (until LeadSmart reviews the site)
