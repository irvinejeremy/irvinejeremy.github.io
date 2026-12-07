# entomologist.ca

Source for the personal website of Jeremy Irvine, PAg — entomologist and PhD
candidate in Plant Sciences at the University of Saskatchewan.

**Live site:** https://entomologist.ca

## How it's built
- [Jekyll](https://jekyllrb.com/) site based on the
  [Academic Pages](https://github.com/academicpages/academicpages.github.io) template
- Hosted on GitHub Pages; every push to `master` rebuilds the site
  (`.github/workflows/jekyll.yml`)
- Talk map: when a file in `_talks/` changes, `talkmap.py` geocodes each talk's
  `location` and commits an updated map (`.github/workflows/scrape_talks.yml`),
  which then triggers a redeploy

## Where things live
| Content | Folder |
|---|---|
| Home page | `_pages/about.md` |
| Sidebar bio and links | `_config.yml` (`author:` section) |
| CV page / PDF | `_pages/cv.md`, `files/irvine-jeremy-cv.pdf` |
| Publications | `_publications/` |
| Talks | `_talks/` (use "Town, Prov, Country" for `location`) |
| Research projects | `_portfolio/` |
| Teaching | `_teaching/` |
| Grower resources | `_posts/` |

## License
Site template: MIT (see `LICENSE`). Written content, photos, and figures
© Jeremy Irvine; please ask before reusing.
