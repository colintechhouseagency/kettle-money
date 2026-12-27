# Kettle Money website

Static site. `dist/` is what goes live.

- Edit content in `src/content.py`, styles in `src/style.css`, calculator math in `src/calc.js`.
- Rebuild with `python3 build.py && python3 check.py`, then commit `dist/` too.
- Set the domain, contact email and mailing address in `site.json`. Until a domain is set, every page tells search engines not to index it.

Cloudflare Pages settings: production branch `main`, framework preset None, build command blank, output directory `dist`.
