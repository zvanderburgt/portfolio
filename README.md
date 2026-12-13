# Zachary VanderBurgt — portfolio

Live at https://zvanderburgt.netlify.app/. Open `site/index.html` for local review; the page and screenshots also work offline. A small local script switches sections. With JavaScript disabled all sections remain readable. There is no build step, tracking, or runtime backend.

- `site/` is the deployable directory. The site is public by link; the existing `noindex` tag asks search engines not to list it.
- Netlify uses manual ZIP deployments, not a linked Git repository. Use the existing project ID from `.netlify/state.json` and upload only `site/`. After publishing, compare the live homepage, CSS, and media with the local files.
- `PRODUCT.md`, `DESIGN.md` and `.impeccable/surfaces/site-index-html.md` record the audience, design system and page direction. Screenshot provenance lives in the asset sidecars.
- `node .scratch/portfolio-v1/verify.cjs site` checks the site in Chromium at 320, 390, 768, 1024 and 1440 CSS pixels. It uses the local Playwright/Chromium paths by default; override with `PLAYWRIGHT_MODULE` and `CHROME`.
- `node .scratch/portfolio-v1/axe-check.cjs site` runs axe-core at 390 and 1440 CSS pixels. For a fresh checkout, supply axe-core 4.10.3 as `.scratch/portfolio-v1/axe.min.js` first.
