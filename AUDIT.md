# cvdentalcare.com — Site audit & improvement plan

Audited: December 2026 · Practice: Canyon Vista Dental Care, 110 South Idaho Road, Suite 260, Apache Junction, AZ 85119 · 480-982-0782

## Issues found on the live site

### Broken / technical
1. **Broken phone links in the banner.** They point to `tel:+1-[phone]`, an unfilled placeholder, so tapping "call" on a phone does nothing. This is the highest-value fix.
2. **Dead `#` links.** Search, the address and the top-of-page links go nowhere.
3. **No meta description.** Google writes its own snippet, which usually converts worse.
4. **Generic title tag:** "A New Spirit of Trusted & Affordable Dental Care" leaves out the main keyword ("Dentist in Apache Junction, AZ").
5. **The whole menu is output twice** in the HTML (desktop and mobile). That doubles the DOM and repeats links to crawlers.

### Content / UX
6. **Empty headings.** Some H2s ("Experience the Difference…", "A Renewed Focus…") have no text under them.
7. **The About Us paragraph appears twice** on the homepage.
8. **Doctors are hard to meet.** The Meet Us page shows names only, with no photos or bios. Each bio sits on its own page, and the photos there are small 300px thumbnails.
9. **Reviews are hidden.** There are good Google reviews, but they're only on a sub-page and not on the homepage, where trust is decided.
10. **Booking is split in two.** There's a contact form (/contact/#appt) and a separate Yapi scheduler, with no clear main call to action.
11. **No public email address**, and no insurance or payment information on the Contact page.
12. **Offers are vague.** "$0 cleaning, call for details" gives no terms.

### Accessibility
13. **Bad alt text.** The header logo's alt is garbled ("logo mother and daughter in Arizona desert"), "smiling lady" is used twice, and the Chrisad logo has none.
14. **Heading order is off.** H3 feature blocks come before the page's H1.

### Local SEO / listings (off-site)
15. **The business name doesn't match across directories:** "CV Dental Care Canyon Vista", "Dental Care", even a typo listing "Canyon *Dista* Dental Care" on Birdeye. These mismatches weaken local ranking.
16. **WebMD says "Accepting New Patients: No"**, which may be costing new patients.
17. **Vitals lists another phone number (480-485-9580)**, and Birdeye shows different hours (Mon 8–6).
18. **Fewer reviews than the local leader.** Dentists of Apache Junction has about 348 reviews against roughly 150 for Canyon Vista. A steady review-request routine would close the gap.

## What the redesign fixes
- A working call link in the top bar, header, mobile menu, every CTA and a floating call button on mobile.
- Keyword-led title and a meta description on every page, plus canonical, Open Graph and `Dentist` JSON-LD schema with hours, geo and doctors.
- One clean semantic menu, a skip link, a correct H1→H2→H3 order, descriptive alt text and visible focus states.
- A single booking hub: call, schedule online (Yapi) or send a request form, which only allows future dates.
- Real Google reviews on the homepage (carousel) and a dedicated reviews page.
- The Meet Us page now shows every doctor's photo, credentials, bio and personal touch on one page.
- Offers, the in-office plan and digital X-rays are given their own clear cards.
- Today's hours are highlighted automatically, a map is embedded, and Saturday hours stand out.
- Compiled Tailwind CSS (about 43 KB) with no CDN, lazy-loaded images and reduced-motion support.

## Next steps (recommended)
1. Fix the `[phone]` placeholder on the live site today. It is a one-minute fix.
2. Make the NAP (name, address, phone) match exactly on Google, Yelp, Birdeye, WebMD, Vitals and Healthline, and correct the "not accepting new patients" flag.
3. Send a review request by SMS after every visit.
4. Write offer terms, list accepted insurance and add an FAQ (with FAQ schema).
5. Give each service its own page with its own keywords ("dental implants Apache Junction", and so on).
