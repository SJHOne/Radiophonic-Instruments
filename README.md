# Radiophonic instruments

The web page that describes all the instruments and links to their releases, manuals and source. Plain HTML, with nothing loaded from anywhere else but the visit counter.

- **To look at it:** open `index.html`.
- **To change it:** the instruments are listed in `build.py`, in their groups, and the rest of the page is `template.html`. Then run `python build.py`.
- **The sounds:** each clip in `sounds/` was played by the instrument's own engine, with no recordings of anyone else's work. The Studio has four, for the visitor to choose from: two of them are made by its own `web_tunes` program (`tests/web_tunes.cpp` there), and in "The Doctor Is Out" seven of the plugins play and the Studio mixes them. `clips/clips.py` cuts and levels them. To use another, put an MP3 of the same name in `sounds/` and change its caption in `build.py`.

## Counting visits
[GoatCounter](https://www.goatcounter.com/) counts visits, and as events: Play, Heard to the end, Download, Manual, Source code, All releases, Issues, Enlarged (a small picture opened large), and Looked at (three seconds across the middle of the window). It uses no cookies. The figures are at https://radiophonic.goatcounter.com, for its owner only. The script is a fixed version with a checksum, so it never changes by itself. Copies opened from a disk or from localhost are not counted. To leave out your own visits, open the page once in each browser with `#toggle-goatcounter` after its address; do it again to be counted.

## After making an instrument public
Run `python build.py`, commit and push. It asks GitHub which repositories are public, gives those their links to downloads and source, and copies in the newest manuals. The others say "Not released yet". `python build.py --all` makes `all.html`, with every link, to look at here only.

The page is at https://sjhone.github.io/Radiophonic-Instruments/, and follows every push to `main` within a minute or two. Comments are welcome under [Issues](https://github.com/SJHOne/Radiophonic-Instruments/issues).

The typeface is Cabin, under the SIL Open Font License: see `fonts/OFL.txt`. Everything else: copyright (C) 2026 Stephen Hobley.
