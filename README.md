# davidbolvansky.github.io

Source for Dávid Bolvanský's public speaking portfolio.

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

## Publishing

The workflow in `.github/workflows/pages.yml` deploys the `site/` directory to
GitHub Pages whenever `main` is updated.

Before the first deployment:

1. Create a public repository named `davidbolvansky.github.io`.
2. Push this project to its `main` branch.
3. Open **Settings → Pages** and select **GitHub Actions** as the source.

## Content checklist

- Replace the recording placeholder when the public video URL is available.
- Add the reviewed public slide deck under `site/assets/talks/`.
- Add a custom domain later only if desired.

## Project layout

```text
site/                 Published static site
scripts/check_site.py Dependency-free validation
.github/workflows/   Validation and Pages deployment
```


