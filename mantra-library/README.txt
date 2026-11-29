SIVORA GROUP — DIVYAM WEBSITE INTEGRATION | 29 November 2026
Repository: sivoramultimediastudio/sivora-group-official-website (main)
This is an additive update, not a full replacement website. The current GitHub divyam.html was inspected; its theme, existing 18 wings / 108 proposed programmes, scripts and document links are not replaced.

INSTALL (Mac / Windows / Linux with Python 3)
1. Extract this ZIP. Open preview.html to inspect the new library.
2. Download the current website source from GitHub (Code > Download ZIP) or use an existing local checkout; extract it.
3. Run: python3 apply_update.py "/path/to/current/website"
   On Windows use: py apply_update.py "C:\path\to\current\website"
4. Open the updated divyam.html locally. Verify the Mantra Library hero link and the reader.
5. Commit/upload the updated divyam.html and the entire mantra-library/ directory to the root of the GitHub repository (including all subfolders). Preserve folder paths. Do not upload the backup, installer, preview or snippet files.
6. If Render auto-deploy is enabled, confirm deployment and test the live Divyam page. Otherwise trigger the static-site deployment manually.

MANUAL OPTION: copy mantra-library/ to the site root; insert the complete contents of divyam-mantra-section.html immediately before <section class="section" id="official-documents">; insert hero-link.html content immediately after the existing Download Official Documents hero button. Preserve all other HTML.

All 88 V1.0 archive files are included unchanged (22 chapters, 15 Potri/Saranam collections, 48 images, index and 2 registers). All 37 entries are searchable by collection title, not full-text search. The reader opens within divyam.html; full-page reading works without JavaScript. Supporting source PDFs and Word files are registered, not republished. Check publication permissions for third-party illustrations and compiled texts before deploying publicly. No live repository change or Render deployment has been made.
