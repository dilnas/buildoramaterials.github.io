"""The "Search all products" bar under the logo, the same on every page.

Generators call add(page). The hand-written pages (home, about, contact, blog ...) keep the bar in their own file:
  python3 site_search.py        # puts the current bar into the hand-written pages, safe to run again
products.html has its own copy of the bar, because its results appear on the page while you type.
"""
import re
from pathlib import Path

CSS = '<link rel="stylesheet" href="/assets/css/site-search.css"/>\n  '
BAR = """<!-- SITE SEARCH -->
<div class="site-search"><div class="container"><form action="/products.html" role="search">
  <input type="search" name="q" required placeholder="Search all products" aria-label="Search all products" autocomplete="off" role="combobox" aria-autocomplete="list" aria-expanded="false" aria-controls="site-search-list"><button type="submit">Search</button>
  <ul id="site-search-list" role="listbox" aria-label="Suggested products" hidden></ul>
</form></div></div>
<script src="/js/search.js" defer></script><script src="/js/site-search.js" defer></script>
<!-- /SITE SEARCH -->

"""


def add(page):
    """The page with the bar under its header. A bar that is already there is replaced."""
    page = page.replace(CSS, "")
    page = re.sub(r"<!-- SITE SEARCH -->.*?<!-- /SITE SEARCH -->\n\n", "", page, flags=re.S)
    at = page.find("<main")
    if at < 0:                                         # blog pages have no <main>
        at = page.index("</header>") + len("</header>\n\n")
    page = page[:at] + BAR + page[at:]
    return page.replace("<style", CSS + "<style", 1)


if __name__ == "__main__":
    root = Path(__file__).parent
    for f in [root / n for n in ("index.html", "about.html", "brands.html", "why-us.html", "contact.html", "privacy.html", "404.html", "blog.html")] + sorted((root / "blog").glob("*.html")):
        f.write_text(add(f.read_text(encoding="utf-8")), encoding="utf-8")
        print(f.relative_to(root))
