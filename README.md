# rasmy.co

Independent film direction and production. The current website is static. GitHub Pages publishes from main. A review branch is not a launch.

## Editing

Run `python -B tools/build.py` to regenerate the English, Egyptian Arabic and Simplified Chinese site and sitemap. Edit shared copy and templates in tools/build.py and localised assets in tools/pages/. Open the directory through a local HTTP server and check /, /ar/ and /zh/. The site loads studio.css, studio.js, brief.js, local stills and the bundled Inter font. The Fountain of Youth page identifies the founder’s Camera Crew credit separately from studio commissions. Preserve all public links, legacy anchors, /jarvis/ and Pola-Rasmy-QR.png.

Edit the six amounts once in PRICES in tools/rates.py. Run python tools/rates.py to regenerate the fee pages and three PDF files, followed by python tools/rates.py --check. See the script for local dependencies. If scope or terms change, review all three translations. Use only approved public rates and credits.

## Contact and review

Direct submission is limited to the two HTTPS production origins and the production receiver. The request contains project details, contact preferences, an ephemeral request ID, timing and consent. Confirm host ownership, retention, abuse controls and a successful isolated integration check before release. A confirmation requires a valid server receipt. Copy, email and WhatsApp remain available for manual contact. Opening a draft does not send a message.

On each release, verify each role, still, video and usage permission, test playback and captions, check touch and keyboard navigation, review rate cards and retest the live destination. Keep confidential proposals, credentials, client data and costing models outside this repo.

## Film programme

The home programme and film library use cinema.css, cinema.js and tools/cinema.py. The public upload inventory is tools/pages/catalog.json. Use one row per Vimeo ID. The year records the public upload, which can differ from the title or campaign year. Alternate edits have separate IDs. The ordering of PRIORITY and FEATURES is editorial. The original twelve projects retain their own routes, notes and local covers. Additional projects use a public Vimeo CDN cover, with the correct film title as fallback. Vimeo video stays on Vimeo. Use a public thumbnail URL without authentication parameters for new entries.

After a new upload, add its metadata, translated display titles, category, duration, search aliases and cover. Run python3 -B tools/build.py and python3 -B tools/check_programme.py. Check a shared /works.html?film=894736178 link, the search term سيوة and the mobile layout in each language. Both archive and home keep ordinary Vimeo links as a fallback. No API token is needed to serve this snapshot.
