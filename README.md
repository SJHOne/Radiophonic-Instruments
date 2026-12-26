# Radiophonic instruments

The web page that describes all the instruments and links to their releases, manuals and source. Plain HTML, with nothing loaded from anywhere else.

- **To look at it:** open `index.html`.
- **To change it:** the instruments are listed in `build.py`, and the rest of the page is `template.html`. Then run `python build.py`.

## Putting it on the web
GitHub's page is open to everyone, even when a repository is private. So, when it is time:
1. Make the instruments' repositories public, each when it is ready.
2. Run `python build.py --public`. It asks GitHub which repositories are public. The others say "Not released yet" and have no links. Commit and push.
3. Make this repository public. Under **Settings > Pages**, choose **Deploy from a branch**, `main`, `/ (root)`.

The page will be at https://sjhone.github.io/Radiophonic-Instruments/. After releasing another instrument, repeat step 2.

The typeface is Cabin, under the SIL Open Font License: see `fonts/OFL.txt`. Everything else: copyright (C) 2026 Stephen Hobley.
