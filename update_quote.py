import json
import random
import textwrap
import urllib.request
from pathlib import Path

FALLBACK_QUOTES = [
    ("To cultivate a garden is to walk with God, and to harvest what you plant.", "Orchard Almanac"),
    ("History is not a burden on the memory but an illumination of the soul.", "Lord Acton"),
    ("Simplicity is about subtracting the obvious and adding the meaningful.", "John Maeda"),
    ("We do not inherit the earth from our ancestors; we borrow it from our children.", "Proverb"),
    ("A room without books is like a body without a soul.", "Marcus Tullius Cicero"),
    ("In the middle of difficulty lies opportunity.", "Albert Einstein"),
]

def fetch_quote():
    try:
        req = urllib.request.Request(
            "https://zenquotes.io/api/random",
            headers={"User-Agent": "Tristan0929-Profile"},
        )
        with urllib.request.urlopen(req, timeout=8) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            if isinstance(data, list) and data:
                q = data[0].get("q", "").strip()
                a = data[0].get("a", "").strip()
                if q and len(q) <= 135:
                    return q, a or "Unknown"
    except Exception:
        pass
    return random.choice(FALLBACK_QUOTES)

def esc(s):
    return (
        s.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )

quote, author = fetch_quote()
lines = textwrap.wrap(quote, width=54)
line_height = 22
padding_top = 34
padding_bottom = 36
height = padding_top + len(lines) * line_height + padding_bottom
width = 560

tspans = []
for i, line in enumerate(lines):
    y = padding_top + i * line_height
    prefix = "“" if i == 0 else ""
    suffix = "”" if i == len(lines) - 1 else ""
    tspans.append(
        f'<text x="32" y="{y}" font-family="Courier New, Courier, monospace" '
        f'font-size="13.5" fill="#3B2314">{esc(prefix + line + suffix)}</text>'
    )

author_y = padding_top + len(lines) * line_height + 16
svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">
  <rect x="1" y="1" width="{width-2}" height="{height-2}" rx="12" ry="12" fill="#FFFBF5" stroke="#F2A65A" stroke-width="1.5" stroke-dasharray="5,3"/>
  <rect x="8" y="14" width="4" height="{height-28}" rx="2" fill="#F28444"/>
  <text x="{width-26}" y="22" font-size="13" text-anchor="end">🍊</text>
  {"".join(tspans)}
  <text x="{width-26}" y="{author_y}" font-family="Courier New, Courier, monospace" font-size="12" font-style="italic" fill="#9C5A2B" text-anchor="end">— {esc(author)}</text>
</svg>
"""

Path("assets/quote.svg").write_text(svg.strip() + "\n", encoding="utf-8")
print(f"✅ Updated quote: {quote} — {author}")
