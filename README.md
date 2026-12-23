# RASMY Group · screening edition

Portable trilingual review. This snapshot has no production domain, automated deployment, price sheets or direct form submissions. Keep the live site's internal routes and consent flow separate from this review.

To rebuild, place the root HTML, CSS, JavaScript, images, MP4s, fonts and locale directories in dist/ beside tools/. Run python3 -B tools/build.py, python3 -B tools/portable.py and python3 -B tools/check_programme.py. Serve dist/ as static content. The catalogue is a curated snapshot, and downloadable full-length masters are not part of this project.

The two 14-second edits share timing but use different crops. To reconstruct them using the original local masters, run tools/edit.py with three positional arguments, the Jolion vertical file, the Morshedy Group event file, and the King Long studio-wide study. Requires ffmpeg with libx264, rsvg-convert, numpy and scipy. The King Long example calendar is illustrative. Credits on HAVAL and Morshedy refer to Pola’s individual camera and edit assignments.
