# Launch checklist: Springs Dry Pros

Work from top to bottom. **Owner** steps need your accounts. **Claude** steps happen in the repo.

## 1. Before spending money (Owner)
- [ ] Ask LeadSmart for its payouts on water damage and mold calls in Colorado Springs, the minimum call length, and what makes a call billable
- [ ] Ask whether the campaign needs site approval, and whether published national cost averages are allowed (`/blog/water-damage-restoration-cost/`)
- [ ] Get a tracking number, 719 area code if possible

## 2. Phone number (Claude)
- [ ] `python3 scripts/set_phone.py 719XXXXXXX`
- [ ] `python3 scripts/launch_check.py` must end with READY TO LAUNCH
- [ ] Open every external source link once and replace any that no longer load
- [ ] Commit and push

## 3. Domain (Owner)
- [ ] Register `waterdamagerestorationcoloradosprings.us` at Spaceship (no registry record on 2026-12-22)
- [ ] In Cloudflare, add the domain as a site, then copy its two nameservers into Spaceship

## 4. Cloudflare Pages (Owner)
- [ ] Workers & Pages > create a Pages project from the GitHub repo `anjam775/WaterDamageColoradoSpringsCO`, branch `main`
- [ ] Build command: leave empty. Output directory: `public`
- [ ] Open the `pages.dev` address and check that the site loads (these addresses are set to noindex)
- [ ] Connect the custom domain only after step 2 is done: project > Custom domains > add the domain, then add `www`
- [ ] Redirect `www` to the main domain with a 301, keeping the path and query (Rules > Redirect Rules, "Redirect from WWW to root")
- [ ] Turn on Web Analytics for the project. The security headers already allow it

## 5. Contact form (Owner)
- [ ] Create a Resend account and add the domain as a sender (Resend shows the DNS records to add in Cloudflare)
- [ ] Create an API key. Put it only in Cloudflare, never in chat or in the repo
- [ ] Pages project > Settings > Variables: `RESEND_API_KEY` (secret), `LEAD_TO_EMAIL`, and `LEAD_FROM_EMAIL` such as `Springs Dry Pros <leads@waterdamagerestorationcoloradosprings.us>`
- [ ] Redeploy so the variables take effect. Until the sender domain is verified, Resend's test sender delivers only to your own Resend account address

## 6. Tests on the live site
- [ ] Call the number from a phone, tapping the button on the site (Owner)
- [ ] Send one test lead through `/contact/` and confirm that it arrives (Owner)
- [ ] Check redirects, 404 page, sitemap, headers and the phone view (Claude)

## 7. Search engines (Owner)
- [ ] Google Search Console: add a Domain property, verify with the DNS record, submit `/sitemap.xml`
- [ ] Request indexing for the home page, Manitou Springs, water extraction, mold remediation and the asbestos guide
- [ ] Bing Webmaster Tools: import from Search Console

## 8. After launch
- [ ] Week 1: check that pages are being indexed and calls are tracked
- [ ] Day 60: review positions in Semrush and refresh the pages close to page one
- [ ] By March 19, 2027: update the federal flood insurance date in `/blog/flood-insurance-colorado/`

Do not create a Google Business Profile for this site. It is a referral service with no local staff, and Google does not allow profiles for lead-generation companies.
