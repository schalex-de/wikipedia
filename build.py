#!/usr/bin/env python3
"""Generate article HTML pages for the Wikipedia.de clone.

Each article's body content lives in articles_content.py as a dict.
This wraps each in the shared page chrome and writes wiki/<slug>.html.
"""
import os
from articles_content import ARTICLES

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.path.join(HERE, "wiki")

PAGE = """<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} – Wikipedia.de-Klon</title>
<link rel="stylesheet" href="../assets/style.css">
<link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 16 16'><text y='14' font-size='14'>🌐</text></svg>">
</head>
<body>

<header class="topbar">
  <a class="logo" href="../index.html">
    <span class="globe">🌐</span>
    <span>Wikipedia<small>DIE FREIE ENZYKLOPÄDIE</small></span>
  </a>
  <nav class="actions">
    <a class="primary" href="#" onclick="wikiGoRandom('../'); return false;">🎲 Zufälliger Artikel</a>
    <a href="../index.html">Startseite</a>
  </nav>
</header>

<div class="container">
  <div class="content">
    <h1 class="firstHeading">{title}</h1>
    <p class="subtitle">aus Wikipedia, der freien Enzyklopädie (Klon)</p>
    <p class="orig-link">
      ↗ <a href="https://de.wikipedia.org/wiki/{wiki_name}" rel="nofollow">Originalartikel auf de.wikipedia.org ansehen</a>
    </p>
{body}
    <p style="color:#54595d; font-size:0.78rem; margin-top:2rem; border-top:1px solid #a2a9b1; padding-top:0.75rem;">
      Dieser Text basiert auf dem Wikipedia-Artikel
      „<a href="https://de.wikipedia.org/wiki/{wiki_name}" rel="nofollow">{title}</a>“
      und steht unter der Lizenz
      <a href="https://creativecommons.org/licenses/by-sa/4.0/deed.de" rel="nofollow">CC BY-SA 4.0</a>.
    </p>
  </div>
</div>

<footer class="footer">
  Wikipedia.de-Klon · Kein offizielles Angebot der Wikimedia Foundation · Texte: CC BY-SA 4.0
</footer>

<script src="../assets/wiki.js"></script>
</body>
</html>
"""


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    for slug, art in ARTICLES.items():
        html = PAGE.format(
            title=art["title"],
            wiki_name=art["wiki_name"],
            body=art["body"],
        )
        path = os.path.join(OUT_DIR, slug + ".html")
        with open(path, "w", encoding="utf-8") as f:
            f.write(html)
        print("wrote", path)
    print("Done:", len(ARTICLES), "articles")


if __name__ == "__main__":
    main()
