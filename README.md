# Zachary VanderBurgt — portfolio

A static, unpublished review build. Open `site/index.html` in a browser; the site and its screenshots work offline. The project and contact links use their real external destinations. There is no build step, JavaScript, tracking, or runtime backend.

- `site/` is the deployable directory. Keep its relative file paths intact. Remove the `noindex` meta tag only at an approved public launch.
- `PRODUCT.md`, `DESIGN.md` and `.impeccable/surfaces/site-index-html.md` record the audience, design system and page direction. Screenshot provenance lives in the asset sidecars.
- `node .scratch/portfolio-v1/verify.cjs site` checks the site in Chromium at 320, 390, 768, 1024 and 1440 CSS pixels. It uses the local Playwright/Chromium paths by default; override with `PLAYWRIGHT_MODULE` and `CHROME`.
- `node .scratch/portfolio-v1/axe-check.cjs site` runs axe-core at 390 and 1440 CSS pixels. For a fresh checkout, supply axe-core 4.10.3 as `.scratch/portfolio-v1/axe.min.js` first.
