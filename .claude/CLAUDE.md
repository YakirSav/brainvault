# BrainVault site (brainvaultbooks.com)

## Articles: standing rule from the owner (2026-12-13)

Every article on the site must always be:

- **High quality, interesting and original**, and give the reader real value (practical, specific ideas, not filler).
- **Not AI-looking.** Write like a person who has done this: concrete details, varied sentence length, no stock phrases ("whether you're...", "perfect for", "delve", "elevate", "magical", "unforgettable", "in today's world"), no exclamation-mark enthusiasm, no generic summaries.
- **Not copied from any other article, not even one sentence.** Never build a new article by reusing another article's text. Shared site components are fine and the checker skips most of them: the free-printable box, the email signup box, product cards and Buy buttons, bundle boxes, the "More ideas" link list, FAQ question titles, the disclaimer note and the footer. Everything else must be written fresh.
- **Not short.** Match the depth of the site's existing articles: the checker counts about 2,000 to 3,000 words of article text for most of them.
- **Fact-checked.** Every factual claim (dates, history, health or safety) links to a real source that was actually opened and checked.

Before merging any new or edited article, run:

```
python3 .claude/tools/article_dupes.py <article>/index.html
```

It must report `0 shared` (a remaining line is acceptable only if it is a product description or Buy button). To check the whole site at once, pass every article's index.html. Then read the article through once as a reader and fix anything that sounds generic.

## New shop products get an article (owner's standing rule, 2026-12-15)

Check the Etsy shop for new products every day (a daily scheduled run does this; owner's rule, 2026-12-15). Every new product that no page links to, or that only appears on a catalog page (home, /art/), gets:

- **A place on the site, but never at the top**: not the first thing on the home page and not first in a list.
- **Its own article**, written to fit the product's character (fun for games, professional for books, artistic for art), giving real value and sounding human, under all the article rules above.

Small samples (such as a $1 mini sample) and size variants of a product that is already covered do not need their own article.

**Wall art and other Art Studio products** also go on /art/ in every place a collection appears (owner, 2026-12-19: "למה לא הכנסת לתמונות המעברים"): a collection section (banner, works, price, download details), a tile in the collections grid, a slide in the top hero slideshow (desktop h-*.webp 1600×900 and mobile hm-*.webp 864×1080, plus its dot), and the ItemList schema. Every product image must show the artwork whole on phone and desktop: check it at 390px and 1366px before merging.

Every new-product article ends (before the FAQ and Sources) with a product section showing the product's real photos and a clear Buy link to its Etsy listing at the current price. After publishing, the new URLs are submitted for indexing: IndexNow on deploy (Bing and others) and "Request indexing" in Google Search Console when a browser is available.
