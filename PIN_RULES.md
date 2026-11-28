# BrainVault Pinterest pin rules (permanent, 2026-11-28)
Based on research of the top pins in our niches (Christmas party games, large print word search for seniors, dementia activities, conversation cards) and Pinterest/Etsy pin studies.

1. Size 1000x1500 (2:3).
2. Headline = 25–35% of the pin. Starts with a number + the search keyword ("12 Christmas Party Games for Kids"). Small clarifier line: who it's for / occasion.
3. Real product = 40–50% of the pin: collage of 3–6 real pages with small labels. Books: cover + an inside page that shows the print size.
4. 3 stat circles with verified facts (e.g. "50 bingo cards · 80 activities · answers included") instead of paragraphs.
5. CTA bar, 2–3 words: Print & Play / Shop Now / Get it on Amazon / Read the Free Guide.
6. Logo small, top or bottom-left. Never bottom-right (covered by Pinterest icons).
7. No price on the pin.
8. Christmas & kids: full festive background with a decoration frame (holly, ornaments), chunky rounded display font in red/green with a white outline. No white boxes, no old serif fonts.
9. Seniors & cognitive: calm navy / forest green / cream, heavy clean font, cozy home feel (tea, glasses), respectful, no medical claims.
10. Guide pins: bold "FREE PRINTABLE" / "FREE GUIDE" sticker.
11. Pin promise matches the landing page (first Etsy photo, title, keywords / guide page).
12. Every number and claim on the pin is checked against the product before sending.
13. Frame as an idea: gift idea, party idea, visit idea.
14. 2–4 different pins per product (different angle and images), weeks apart. Seasonal items 1–2 months before the holiday.
15. Daily mix (5): Christmas guide, Christmas product, cognitive guide, cognitive product, KDP book. Rotate products; don't repeat a product within 7 days.
16. Before sending: an independent reviewer compares each pin with the top Pinterest search results for its keyword. Anything below their level is redone.
17. Every pin comes with: Title (≤100 chars, keyword first), Description (2–3 sentences, ~220 chars, keywords natural), Link, Board. Boards: Christmas Bingo Printables, Christmas Games for Kids, Christmas Party Ideas, Printable Activities for Kids, Brain Games & Activities for Seniors.

Builder: tools/pin3.py (approved layout 2026-11-28: xmas_bg/senior_bg, headline, place, sticker, stats, footer, conv_card). Fonts: Fredoka (Christmas), Outfit (seniors), Plus Jakarta Sans.

Assets: site repo main branch (pins/, img/, peek/<product>/1-6.jpg, free/*.pdf). Product facts: index.html product cards and guide pages.

## Workflow (approved 2026-11-29)
1. Claude prepares ONE copy-ready English prompt for ChatGPT (all pins of the day) + the real reference images (sent individually as images, named ref*-...): logo, real pages/covers/cards/listing images.
2. The owner pastes it in ChatGPT, attaches the images, and sends the generated pins back.
3. Claude runs a strict independent QA: every claim vs verified facts, product material vs originals letter by letter, proofreading, logic (free vs paid), visual artifacts, rules (logo bottom-left, no price, no Amazon logo imitation, no medical claims).
4. Any AI-altered product material is replaced with ORIGINAL pixels (tools/pinfix: SIFT homography warp of the original page/cover onto the AI layout, protect stickers/labels, inpaint leftovers). Small text edits are re-drawn in a matching font. Recheck only the fixed pins.
5. Publish in Pinterest via Claude in Chrome (account BrainVault Publications) after the owner's OK: title, description, link, board, toggle "AI-modified" ON (and "includes AI-generated person" ON when people appear). Verify on the profile's Created tab.
Code-drawn pins are rejected by the owner – don't produce them.

## Lesson (2026-11-29)
Never put a page next to a product cover unless it is a real page FROM THAT PRODUCT (owner caught a free word search shown beside the In the Kitchen book). A free printable may only appear clearly labelled "FREE PRINTABLE" and apart from paid products; a FREE sticker must never sit on a paid product's page. Real interior pages: render them from the product PDF the owner supplies (ask for it if missing).
