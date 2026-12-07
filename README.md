# Phan Anh — personal academic website

Live at https://alpha19102004.github.io. Ocean-blue theme (`--accent: #1b5e96` in `docs/styles.css`).

## Update content

- `content.json`: news and publications. Each publication has `type` (`journal`, `conference` or `preprint`), an optional `image` (venue icon), `venue_full`, `abstract`, and `links` (e.g. `"Paper"`, `"Code"`), which become buttons. A type with no entries gets no tab.
- `template.html`: profile, bio, skills, background and contact.
- Preview locally with `python build.py`, then open `docs/index.html`.

## Deploy

Push to `main`. The `Deploy site` workflow (`.github/workflows/deploy.yml`) runs `build.py` and publishes `docs/` to the `gh-pages` branch, which GitHub Pages serves.

## Old al-folio site

The previous site is kept in the branches `al-folio-backup` (source) and `gh-pages-al-folio-backup` (built site).
