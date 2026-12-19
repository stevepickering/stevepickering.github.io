# Maintaining the academic portfolio

Run `python _portfolio/build.py` from the repository root with Python 3.11+, lxml, ReportLab and DejaVu Sans and Serif installed under /usr/share/fonts/truetype/dejavu. Pass the path of a TrustTracker checkout as the first argument to refresh its public catalogue snapshot. The build is offline by default. Review the diff before publishing. GitHub Pages serves the committed HTML and PDFs.

* Keep appointments, grants, supervision, prizes and service in career.json. These public extracts were checked against the June 2026 academic CV and the subsequent appointment. Never include contact details other than professional addresses, drafts, personal notes or student records.
* Publication records are read from the existing articles in publications/index.html. Include the DOI as the main link. Add a short interpretation and stable slug to notes in build.py for each new study summary. The link to the project is matched by DOI. Verify author initials, year and outlet before publishing.
* Update coverage in assets/engagement.json. The build joins related_dois to the publication list. The generated annual record uses the most recent article year. Study and annual pages use the personal catalogue year, which can differ from online-first publication.
* The cases array and shared biography text in build.py feed the case pages, CVs and print editions. Review page breaks after changing copy. The build checks vertical limits. Check case sources if the order of the project records changes.
* The generator owns the new subpages and their citation files, the PDF downloads, and marked sections on existing pages. The original Japanese pages keep their existing content. Use the existing sitemap pairs only when a translation exists.
