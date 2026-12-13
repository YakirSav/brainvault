"""Find sentences an article shares with any other page on the site.

Usage: python3 tools/article_dupes.py path/to/index.html [more pages...]
Prints every shared sentence (6+ words) and exits 1 if any were found.
Shared site components are ignored: the free-printable box, the email signup
box, product cards, the "More ideas" link list, FAQ question titles, the
disclaimer note, scripts and styles.
"""
import glob, html, re, sys

def sentences(path):
    s = open(path, encoding="utf-8").read()
    m = re.search(r"<article.*?</article>", s, re.S)
    if not m:
        return []
    t = re.sub(r'<script.*?</script>|<style.*?</style>|<section id="newsletter".*?</section>|<aside.*?</aside>'
               r'|<div class="gp">.*?</div></div></div></div>|<div class="more-guides">.*?</div>|<summary>.*?</summary>'
               r'|<p class="note">.*?</p>',
               "", m.group(0), flags=re.S)
    t = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", t)))
    return [x.strip() for x in re.split(r"(?<=[.!?])\s+", t) if len(x.split()) > 5]

targets = sys.argv[1:]
found = 0
for target in targets:
    others = set()
    for f in glob.glob("**/index.html", recursive=True):
        if f != target:
            others |= set(sentences(f))
    mine = sentences(target)
    dupes = [x for x in mine if x in others]
    words = sum(len(x.split()) for x in mine)
    print(f"{target}: {len(mine)} sentences, about {words} words, {len(dupes)} shared")
    for d in dupes:
        print("  -", d[:160])
    found += len(dupes)
sys.exit(1 if found else 0)
