# Steve Pickering — personal website

Multi-page academic website, 5 December 2026. The site uses dependency-free static HTML, CSS and JavaScript. GitHub Pages can serve it directly from main / root, without a build or FTP. Quarto can be introduced when R-backed articles merit an automated build. 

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

## Site structure
- index.html: homepage and highlights
- research/, japan/, education/, impact/, about/: dedicated sections
- publications/: searchable selected bibliography, including public replication datasets
- writing/: article index and standalone explainers; preserve permanent URLs
- assets/site.css: shared styles; assets/classroom.svg: wider user-supplied classroom photograph, with permission confirmed by the site owner
- CNAME: custom domain, do not change without explicit request

Use concrete evidence of leadership and impact rather than claims of causal policy influence. Link original committee documents and official video recordings; do not imply parliamentary endorsement. Do not upload student group photographs without appropriate consent. Parliamentary footage reuse requires attention to applicable terms; link to official recording rather than rehosting by default. Keep the public academic record accurate and distinct from confidential promotion materials, unpublished work and internal programme documents.

## Bilingual publishing
The English site and Japanese mirror under /ja/ are equal editorial editions. Keep all ten page pairs in sync; new public pages and articles should have a corresponding Japanese version, reciprocal language-switch links, canonical URLs, hreflang en/ja/x-default annotations, and sitemap entries. Preserve original publication titles, DOI links, numerics and academic titles; localise navigation, descriptions, captions, and filters. Japanese prose should be natural and reviewed for terminology. Do not equate academic ranks between systems without evidence.

The classroom photo uses contain and a bounded width, not cover, to avoid cropping on mobile. The owner has confirmed authorisation from the people in this specific photograph; this does not extend to other student photographs. Fish-and-chips photograph: Joedinator, Wikimedia Commons, CC0, https://commons.wikimedia.org/wiki/File:Fish_and_chips_(January_15,_2026).jpg . Currently referenced from Wikimedia's image CDN, with attribution on the pages; self-host an appropriately licensed copy when convenient.

## Photography
All editorial tiles in both editions use a consistent 16:9 image area (except the full classroom portrait and the quantitative data graphic). BBC/NHK composites retain the full logos with contain. Reuse user-authorised TrustTracker imagery at https://trusttracker.org/p/ with source links, maintain credited Wikimedia photographs and their licence links, and clearly distinguish illustrative images and campus photographs from actual workshop or hearing photographs. Existing fish-and-chips photograph remains unchanged. Remote images depend on their original hosts; if self-hosting in future, carry across all applicable credits and reuse terms. Keep both editions visually aligned. The home metric is UK and Japan / 英国と日本, not a multiplication sign.

## Editorial card layout
Use the shared CSS for both .tile-photo and .media-photo: explicit responsive image height (150–205px desktop/tablet, 170–205px mobile), object-fit: cover except logos (contain), equal 56px caption area on multi-column layouts, and compact two-part captions with complete linked attribution. On single-column mobile layouts captions may grow naturally. Keep 16px gutters between desktop metric cards, matching the research tiles; do not make a contiguous strip. Avoid repeating any photograph within an individual page, including its hero photograph. Reuse between different pages is acceptable where contextually appropriate. Keep the main classroom photo uncropped. Photograph labels and alt text should match the language edition; new licensed images retain author, source, licence and crop information. Preserve data graphics rather than forcing decorative photos into them.
