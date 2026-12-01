# halfgridgames-ai.github.io

Half Grid Games studio site (GitHub Pages). Also serves `app-ads.txt`, `terms.html`, `privacy.html` and `privacy/<game>.html`, which Play, the App Store and AdMob depend on: keep those URLs.

## Front page

`index.html` is generated. Edit the `GAMES` list in `tools/build_index.py` (or the layout in `tools/index.template.html`), then run:

    python3 tools/build_index.py

When a game launches: add its store links (`play` / `ios`), set `status="live"`, add `genre` and `shots=3` plus `img/g/<id>-hero.webp` and `<id>-3.webp`, and rebuild. Store buttons get GoatCounter click names `<id>-google-play` / `<id>-app-store`.
