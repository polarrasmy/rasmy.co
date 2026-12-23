# RASMY screening preview

This branch is an isolated review build. It does not configure the production domain or publish to Pages. Keep the original CNAME, internal routes and contact process in production when porting changes.

The root contains a portable snapshot. To work locally, place the top-level assets, fonts, JS and CSS into dist/ alongside the tools/ directory. Run python3 -B tools/build.py, python3 -B tools/portable.py and python3 -B tools/check_programme.py. Serve dist/ with a static web server. Direct form submissions are disabled in the portable build.

The Vimeo library is a snapshot in tools/pages/catalog.json. Each entry needs an ID, a title in each language, category, upload year, duration and public cover. The initial 12 project routes live in tools/build.py. Other entries receive their own film page. Curated playlists are in tools/pages/collections.json. Existing Vimeo hosting and public embed permissions are required for playback.