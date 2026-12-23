# davidbolvansky.github.io

This repository contains Dávid Bolvanský's website and public talk materials.

## Local preview

The site is dependency-free. From the repository root, run:

```bash
python3 -m http.server 8000 --directory site
```

Then open `http://localhost:8000`.

Validate internal links and document structure with:

```bash
python3 scripts/check_site.py
```

## Deployment

The workflow in `.github/workflows/pages.yml` validates the site and deploys
the `site/` directory to GitHub Pages whenever `main` is updated.

## Project layout

```text
site/                 Published static site
scripts/check_site.py Dependency-free validation
.github/workflows/   Validation and Pages deployment
```


