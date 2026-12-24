# aliabbas19.github.io

The source of my website, in [English](https://aliabbas19.github.io/) and [Arabic](https://aliabbas19.github.io/ar/): services, case studies, experience and CV.

[![Social card of the website: Ali Abbas, software engineer in Karbala](assets/og/home-en.jpg)](https://aliabbas19.github.io/)

## How it works

The content lives in `_src/content.py`, where every sentence is an (Arabic, English) pair. One Python script, `_src/build.py`, adds the buttons and labels and turns it all into 12 static pages, six per language, plus the sitemap, `llms.txt` and the 404 page. There is no framework and nothing to install on the server: GitHub Pages serves the files as they are.

- Right-to-left and left-to-right layouts from the same templates
- Light and dark mode
- Structured data and `hreflang` links, so search engines show the right language
- An order form that opens WhatsApp or email with the message already written
- Fonts hosted with the site, so no page waits for another server

## Edit the site

You need Python 3.

```bash
pip install segno             # draws the WhatsApp QR code
python3 _src/build.py         # rebuilds every page after you edit content.py
python3 -m http.server        # preview at http://localhost:8000
```

## Folders

| Path | What it holds |
| :--- | :--- |
| `_src/` | The text (`content.py`) and the page builder (`build.py`) |
| `assets/` | Styles, script, fonts and social cards |
| `work/` | Project screenshots |
| `ar/` | Arabic pages, generated |
| `cashier-system/`, `mobile-apps/`, `web-development/`, `desktop-software/` | English service pages, generated |

Don't edit the generated pages by hand. The next build overwrites them.
