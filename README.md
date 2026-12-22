# shivambehl.github.io

Personal site and portfolio for Shivam Behl.

`src/` is the source of truth. `scripts/build.py` writes the published HTML, sitemap, RSS, and discovery files at the repository root.

## Rebuild

```bash
python3 scripts/build.py
```

The script uses the Python 3 standard library only.

## Local preview

```bash
python3 -m http.server 8000
```

Then open http://localhost:8000/.

## Publishing

GitHub Pages publishes the `master` branch root. Commit both the source files and the generated output so the current Pages setup keeps working.
