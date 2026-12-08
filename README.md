# Canyon Vista Dental Care — redesign concept

A static, 5-page redesign of cvdentalcare.com built with Tailwind CSS v4. It uses the clinic's real content, doctors, Google reviews, hours, map and images.

| Page | File |
|---|---|
| Home | `index.html` |
| Meet us (4 doctors + team) | `about.html` |
| Services (10 categories) | `services.html` |
| Reviews (12 Google reviews) | `reviews.html` |
| Contact & booking | `contact.html` |

## 1. Bring the images local (run once)
```bash
bash download-assets.sh
```
This downloads every image from the live site into `assets/img/`. For doctor photos it tries the full-size original first, then the 300px version.
Until you run it, each image falls back to the live cvdentalcare.com copy automatically, so the pages still look right.

> Header logo: the live site doesn't expose its logo file in the page source, so the header uses the clinic's real brand mark (`cropped-canyon-vista-dental-care-favicon-270x270.png`) with a text wordmark. If you get the original logo file, drop it in `assets/img/` and swap it in `build.py → logo()`.

## 2. CSS (Tailwind v4)
`assets/css/style.css` is already compiled. To change styles:
```bash
npm install
npm run dev     # watch
npm run build   # minified
```
The theme (colours and fonts) lives in `assets/css/input.css` under `@theme`.

Palette, from the clinic logo: teal `#06443f`/`#007d72`, gold `#fbbe24`, white. Enhanced WebP images are in `assets/img/hd/`.
Fonts: Gabarito (headings) and Figtree (body).

## 3. Editing content
All five pages are generated from `build.py`, which holds the shared header, footer, doctors, services and reviews in one place:
```bash
python3 build.py .  &&  npm run build
```
You can also edit the HTML files directly.

## Notes
- The booking form does not send yet: set `data-endpoint` in `build.py → booking()` to a form handler URL before going live.
- See `AUDIT.md` for the issues found on the live site and the improvement plan.
