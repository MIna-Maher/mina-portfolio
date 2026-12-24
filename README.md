# Mina Maher Roufael — Engineering Portfolio

A responsive, dependency-free portfolio. No server, database, or metered APIs are required.

## Preview locally
Run `python3 -m http.server 8080 --directory dist` and visit http://localhost:8080.

## Edit
- `dist/index.html`: biography, experience, projects, skills and contact.
- `dist/assets/style.css`: design and responsive layouts.
- `dist/assets/script.js`: career accordion, project filters and case-study dialog.
- `tools/generate_cv.py`: optional PDF resume generator (requires Python and `reportlab`).

The public CV is a revised, privacy-friendly summary, not the original CV. Review facts and credential validity before making this website public. The AI roadmap describes current and planned learning, not completed expertise.

## Deploy to GitHub Pages
This repository already contains the static site and the GitHub Actions deployment workflow. When ready to publish, verify GitHub Pages eligibility for your repository and set Settings → Pages → Source to GitHub Actions. Then open Actions → Deploy portfolio to GitHub Pages → Run workflow. The workflow is manually triggered to avoid publishing before you are ready; you can add a push-to-main trigger later. It deploys the static files in `dist/`.

The default site works without a custom domain. Optionally verify your custom domain, add it under Settings → Pages, and set DNS records using GitHub's instructions. No domain has been purchased.

The initial version is plain HTML, CSS and JavaScript for easy portable deployment. It can be migrated to Astro later if desired.
