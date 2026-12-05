# Steve Pickering — personal website

First editorial prototype, 5 December 2026. Review before publishing. The initial site is deliberately dependency-free static HTML, CSS and JavaScript. GitHub Pages can serve it directly from main / root, without a build or FTP. As the site grows, split content into article pages and a structured bibliography; Quarto can be introduced when R-backed articles merit an automated build. 

## Maintenance
- Use the repository as the source of truth for website files. Commit changes with informative messages.
- Draft articles and research summaries separately from public releases. Do not copy private research-register notes, confidential peer review or unpublished findings without explicit approval.
- Verify publication titles, dates, authors and DOIs against original sources. Current selection is intentionally incomplete; do not present it as a CV.
- Use colour-independent labels, accessible contrast, keyboard navigation, responsive layouts and descriptive chart text.
- Keep TrustTracker separate. Link to it rather than duplicating it.
- Use user-supplied or licensed imagery, not copied profile images without permission.

## Deployment
Create a dedicated public GitHub repository under stevepickering, grant the ChatGPT GitHub connection access, and commit the site files. In Settings > Pages, choose Deploy from a branch, main, / (root). Verify the GitHub-hosted site before configuring the custom domain. Verify the domain under account Pages settings before changing DNS. Configure the custom domain in Pages and follow GitHub's official DNS instructions; preserve existing MX/TXT records. Enforce HTTPS after certificate provisioning.

References for initial content: UvA profile https://www.uva.nl/en/profile/s.d.pickering ; Google Scholar https://scholar.google.com/citations?hl=en&user=uG7Lh70AAAAJ ; linked DOI records and UK Parliament evidence in index.html. No analytics, cookies, external fonts or trackers included.
