# RASMY Group

GitHub Pages serves the root of main at https://rasmy.co/. English uses the root, Arabic uses /ar/ and Simplified Chinese uses /zh/. Keep CNAME, the standalone /jarvis/ entry point, verification files, QR assets and existing external routes intact.

## Edit and review

Change the templates and catalogue under tools/ and the styles and scripts at the site root. From a checkout run

```sh
python3 -B tools/build.py
python3 -B tools/check_programme.py
for file in *.js; do node --check "$file" || exit 1; done
```

The generator and tests also support a local staging directory named dist/ containing RASMY.svg and the site assets. Serve the resulting site from the root, including its locale folders. Check mobile and desktop navigation, reduced motion, the silent loop and pause button, video previews, project selections and the language switch before release. Include the generated HTML pages and sitemap with changes to the templates.

## Editorial notes

Use approved production credits. Distinguish work undertaken through another company from direct commissions. Identify AI studies and illustrative product flows. Preserve the story behind each shot. The public archive uses a curated catalogue with Vimeo playback. Use FFmpeg and python3 tools/opening.py with the original 1440p desert footage for the silent 24 fps opening and posters. The separate tools/edit.py takes the HAVAL Jolion vertical, Morshedy and King Long study files, in that order, to regenerate project media. Keep full masters outside the repository.

The planner passes service choices to the contact page. A visitor opens a prefilled email draft or copies the brief and sends it separately. The site has no submission backend. Keep personal contact details out of query strings and analytics. Old public pricing links redirect to the project planner.
