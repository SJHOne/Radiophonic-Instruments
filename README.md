# Radiophonic instruments

The web page that describes all the instruments and links to their releases, manuals and source. Plain HTML, with nothing loaded from anywhere else.

- **To look at it:** open `index.html`.
- **To change it:** the instruments are listed in `build.py`, and the rest of the page is `template.html`. Then run `python build.py`.
- **The sounds:** each clip in `sounds/` was played by the instrument's own engine, with no recordings of anyone else's work. `clips/clips.py` cuts and levels them. To use another, put an MP3 of the same name in `sounds/` and change its caption in `build.py`.

## After making an instrument public
Run `python build.py`, commit and push. It asks GitHub which repositories are public, gives those their links to downloads and source, and copies in the newest manuals. The others say "Not released yet". `python build.py --all` makes `all.html`, with every link, to look at here only.

The page is at https://sjhone.github.io/Radiophonic-Instruments/, and follows every push to `main` within a minute or two. Comments are welcome under [Issues](https://github.com/SJHOne/Radiophonic-Instruments/issues).

The typeface is Cabin, under the SIL Open Font License: see `fonts/OFL.txt`. Everything else: copyright (C) 2026 Stephen Hobley.
