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

## Strategy update 2026-12-04 (owner, from the 4.12.2026 sales research). All design rules above stay. This section overrides rules 14–15 where they differ.
1. Focus on 8 flagship products: Detective kit "A Whistle in the Wrong Wing" (etsy 4625823838), Pirate kit "Ahoy! Find the Birthday Bell!" (4626682391), Birthday Adventure Trio – all 3 kits (4626694160); Conversation Cards "Everyday Memories" (4624771899) + All 5 decks (4624832148); Everyday Moments Vol. 1 "In the Kitchen" (4624298390); Valentine Picture Bingo (4625492854); Tidepool Studies coastal set (4631830656).
2. Christmas until 20.12: half of each day's pins on Christmas products – Christmas Party Games bundle for kids (4624838355), Christmas Picture Bingo (4624565317), Left-Right "Where Will Your Gift Land?" (4624746772), Christmas Trivia (4623554509), Parlor Game Book (4623571639); the other half on the flagships. Angle = last-minute buying ("Last-minute Christmas party game — instant download, print tonight", "No shipping, no waiting — print & play today"). Keywords: last minute christmas games, printable christmas party games, christmas games for family. From 21.12: no new Christmas pins; flagships + Valentine. Christmas pins are never deleted. The owner's Christmas books (Yesteryear series) are never changed – pins only.
3. 3–4 NEW pins a day: new image, new text, new keywords on every pin. No re-saving old pins, never the same image twice for the same link.
4. Main keyword at the start of the title; the same keywords in title, description and alt text (alt text is mandatory on every pin). Link = the product's own page, never the shop.
5. After publishing, also save the pin to other relevant boards from the existing list.
6. Each pin opens with the audience sales line: kids/party "Print tonight, play tomorrow — ready in 15 minutes"; seniors/caregivers "For calm, warm visits — large-print prompts"; classroom "One print run covers a class of 30 — works for non-readers"; family holiday "Gets everyone laughing, age 10 to 90, zero prep". Every number on a pin must match the product. Dementia products: no medical promise of any kind.
7. Valentine's: from early January most pins on Valentine Bingo, Scavenger Hunt (4625637170) and Left-Right (4625373820), aimed at teachers and parents for class parties.
8. When free sample pages exist on the site: one pin each with a FREE PRINTABLE sticker, linking to the site page (which links to the Etsy product).
9. Share & Save APPROVED by the owner (2026-12-04): every pin links to the product's Etsy Share & Save link (generated by the owner from Etsy Shop Manager/app share button; Claude never opens Etsy in a browser). Until the owner has sent the Share & Save link for a product, use its direct listing link and replace it when the link arrives.
10. Measure only outbound clicks and saves. Per-pin reports on day 30, 60 and 90; pins with clicks get more variations, pins with nothing get replaced.
11. Rich Pins must be active on the account (checked 2026-12-04, see log).
12. Tone (owner, 2026-12-04): headlines in a funny, slightly cheeky voice, like the approved example "Word Search Mom Can Actually Read" (Golden Years pin). Owner wants it even funnier, cheekier and wittier: aim for a headline someone would screenshot and send to a friend. Examples of the level: "Christmas Games That Beat Watching Elf for the 9th Time", "The Party Game That Works While You Sit Down", "Finally, a Birthday Party Where You Get to Sit Down", "Bingo So Easy Even Uncle Gary Can Follow It", "Conversation Cards for When the Small Talk Dies at Grandma's Table" (verify every implied fact). Write 5 options per pin and keep the sharpest one. The joke is about the situation or the product, never about the buyer or the person it is for: no jokes about age, memory loss or dementia, and dementia/caregiver pins stay warm and respectful. Facts on the pin are still exact.
13. Design bar for the cheeky pins (owner wants the design better than the example): one clear focal point (headline, then the real product page large and sharp), headline big with strong contrast and no crowding, real product page straight and readable (not a re-typed or AI-redrawn page), fewer props competing with the product, stat badges aligned and consistent, generous margins, logo small bottom-left. The independent review compares each pin with the best Pinterest results for its keyword and rejects anything weaker.
14. Voice per category (owner, 2026-12-04) – overrides the general tone of rule 12:
   - Wall art / Art Studio: professional, inviting and selling. Elegant gallery language about the room and the feeling ("Bring Italian Warmth to Your Kitchen Wall", "A Calm Coastal Gallery Wall in One Download"). No jokes, no cheekiness.
   - Kids games and party kits: written for the PARENTS who buy – fun, witty and selling, cheeky in the parent's favour ("Finally, a Birthday Party Where You Get to Sit Down", "Print Tonight, Be the Fun Parent Tomorrow").
   - Cognitive / dementia / caregiver products (Everyday Moments, conversation cards for seniors): sensitive, aimed at the caregiver or family, explaining what the activity is and how it helps a calm visit. No jokes, no medical promises ("Gentle Large-Print Activities for Calm Visits with Mom", "72 Conversation Prompts That Help Grandpa Share His Stories").
   - Large-print puzzle gift books (Golden Years etc., bought by family as a gift): light warm humour like "Word Search Mom Can Actually Read" is fine, never about age or memory.
   - Christmas/Valentine family and class games: fun and witty (rule 12), class pins speak to teachers.
15. Art pins approved by the owner (2026-12-04): Retro Coffee Bar (4631097260), Italian Pantry (4631788293), Coastal Wedding Clipart (4631856978) and Tidepool (flagship). From 21.12 one art pin a day on the board "Printable Wall Art", voice per rule 14 (professional, inviting, selling). No new art products are being made.
16. Pin designs ONLY through ChatGPT, run by Claude in ChatGPT on the owner's computer via Claude in Chrome (owner, 2026-12-04, repeated). Never draw or generate pin designs in code or with any other tool; Claude only prepares the prompt + real references, then QA and pixel-fixes of product material.

## Click formula (owner, 2026-12-05) – addition to the strategy update
Cheeky/funny pins are good for saves; OUTBOUND CLICKS come from a pin that answers the problem the buyer is searching for and shows exactly what they get. Every pin:
1. Text on the pin = the buyer's problem/question as they search it, with exact audience and age ("Birthday Party Game Kids Actually Love — Ages 8–11", "What to Talk About When Visiting Grandma").
2. Small line under it = numbers from the product (quantity, players, age, prep time) – e.g. "7 detective puzzles · 4–12 players · print tonight", "72 large-print conversation cards · no right or wrong answers".
3. Image = the real product IN USE (the actual pages/cards on the table, hands using them), not just mood.
4. Button = 2–3-word CTA ("Print & Play", "Print & Share Stories", "Get it on Amazon").
5. Pin title, description and alt text = the same keywords, main keyword first (e.g. title "Kids Detective Birthday Party Game Printable, Ages 8–11"; keywords: kids birthday party games, detective party, at home birthday ideas).
Cheeky pins continue, but they too must show the product clearly so the viewer understands what it is. Every number must match the product (verify before use). Dementia products: no medical promise. After 30 days compare outbound clicks of cheeky pins vs formula pins and scale what works – so produce BOTH types for each flagship (A/B), tagged in pins_log.md as [cheeky] or [formula].

## How to measure which pins work (owner, 2026-12-05)
1. Pinterest Analytics (business account, via Chrome until API access is approved): Analytics → Overview → last 30 days → Top Pins sorted by Outbound clicks. Outbound clicks = main metric (pin → product page). Saves = interest signal. Impressions = exposure; many impressions with few clicks = seen but not convincing.
2. Etsy Stats: Shop Manager → Stats → Traffic sources → Pinterest – visits, favorites and orders from Pinterest, per product. This is the final metric. (Claude never opens Etsy in a browser: take it from the Etsy API where available, otherwise the owner sends a screenshot of that Stats page.)
3. Timing: never judge a pin before 2–4 weeks. Every Sunday report: top 5 pins by outbound clicks + Pinterest visits in Etsy. Big reviews on day 30, 60 and 90.
4. Action by result: many clicks → 2–3 new variations in the same style (new image, text, keywords). Many impressions, few clicks → change the on-pin headline and image so the product is visible. Few impressions → change keywords, title and board. No clicks after 30 days → stop that style.
5. Day 30: compare [cheeky] vs [formula] pins; scale whatever brings more outbound clicks and sales.

## Valentine schedule change (owner, 2026-12-05) – overrides strategy rule 7
- From today until 20.12: ONE Valentine pin every day (Valentine Picture Bingo 4625492854, Valentine Scavenger Hunt "Great Heart Hunt" 4625637170, Pass the Valentine Left-Right 4625373820), alongside the Christmas and flagship pins.
- From 21.12: Valentine becomes the main focus – at least half of the daily pins.
- Audience: teachers planning class parties and parents. Keywords: valentine class party games, valentine bingo for kids, classroom valentine activities.
- When the $1 Valentine bingo sample product goes live: a pin with "Try it for $1" linking to that sample product.
- Use the click formula: problem headline, real product in use, product numbers, 2–3-word button.

## New-product pin plan, Jan–Mar 2027 (owner, 2026-12-05)
- Every new product gets a pin ON THE DAY it goes live in the shop, using the click formula (problem, real product in use, numbers, button).
- Holidays: start pins 6–8 weeks before each holiday – St. Patrick's Day (17.3) from late January; Easter (28.3) from mid-February; Mother's Day (9.5) from mid-March.
- Senior, dementia and party-kit products are evergreen: they keep getting pins all year, not only on launch day.
- Every product gets 2–4 different pins, a few weeks apart.
- Sunday report: which new products got pins, and which pins bring outbound clicks.

## Free-printable pins to the website (owner approved 2026-12-05)
Goal: traffic to brainvaultbooks.com itself (each free-printable page has the email signup and links to the matching Etsy product).
- One free-printable pin a day, in addition to the product pins. Link = the site page (https://brainvaultbooks.com/free-printables/<slug>/ or the matching guide), never the PDF file directly.
- Bold FREE PRINTABLE sticker (rule 8). Image = the real printable page, straight and readable, in use on a table. Headline = what the reader searches ("Free Large Print Word Search for Seniors", "Free Winter Word Search for Kids, Ages 6–10"); small line = exact contents (e.g. "2 puzzles · answer key · US Letter & A4"). Button: "Free Download".
- Rotation by season: now – winter word search, large-print word search, conversation starters, I'm Bored jar, Valentine word search (from late Dec), New Year's Eve pack (until 31.12); from mid-Feb – free Easter word search and spring large-print word search; from mid-March – Mother's Day word search and the Mother's Day guide for seniors.
- Boards: Printable Activities for Kids (kids), brain games for seniors / puzzle boards (seniors), seasonal boards when relevant.
- Tag in log/pins_log.md as [free]; measure outbound clicks to the site the same way (Sunday report lists top [free] pins).

## Automatic weekly pins (owner, 2026-12-16) – overrides "after the owner's OK" in Workflow step 5 and the holiday reminders
Owner: "תתחיל לעשות פינים אוטומטית לפי התכנית, תאריכים, חגים... מתוזמנים לשבוע שלם מול work gpt ולפי החוקים מבלי לשאול אותי. רק תראה לי מה העלית וזהו, בלי אישור שלי."
- A weekly scheduled run plans and SCHEDULES the next 7 days of pins by itself, no owner approval, then sends him one short Hebrew report with the pin images and the schedule.
- Plan source: this file (strategy, click formula, voice per category, Valentine schedule, holiday windows 6–8 weeks ahead, new-product plan: launch pin + 2–4 pins per product weeks apart, evergreen senior/dementia/party kits) + log/pins_log.md (what is already scheduled – never double-book a day/time, never the same image twice for the same link, at most 4 product pins a day, spread over the week).
- Design ONLY in ChatGPT Work mode on the owner's computer (Claude in Chrome), one new chat per product named after it. Claude gives the prompt + real reference images (product pages/cards straight from the Etsy gallery or product files, logo); ChatGPT designs; Claude downloads via the Downloads folder, pastes the real product pages in where needed, adds the original logo if ChatGPT's is blurry, and runs the full QA (facts vs listing, spelling, no text over people, no cut/covered pages, no price, phone-readable lettering – no plain or script fonts that are hard to read, wow design, headline contains the main keyword and is funny/cheeky for kids & party, professional for art, warm for seniors). At most 2 fix rounds per pin; drop a pin that still fails and say so.
- Schedule in Pinterest (account BrainVault Publications): title (keyword first, ≤100), 2–3 sentence description with long-tail keywords, alt text, board, direct Etsy listing link, AI-modified ON (+ AI person ON when people/hands appear), verify each on the Scheduled pins page.
- Never change or delete existing pins, never open Etsy in a browser (Etsy data only via the API), never enter passwords.

## Daily quota from 24.12 (owner, 2026-12-16) – overrides "at most 4 product pins a day"
Owner: "מ24 תתחיל עם 4 פינים ביום etsy + 2 אמזון לשבוע".
- From 24.12.2026: every day = 4 Etsy product pins + 2 Amazon (KDP book) pins. Pins already scheduled on a day count toward that day's quota (check the Scheduled pins page first; never move or delete them).
- First week covered: 24.12–30.12. After that, each weekly run keeps the same quota for the next 7 unscheduled days.
- Amazon pins link to the book's Amazon page (amazon.com/dp/<ASIN>), button "Get it on Amazon", board Brain Games & Activities for Seniors (or Christmas Party Ideas for the party/trivia books while still seasonal). Known ASINs: Golden Years B0HSNGZCV6, Jukebox B0HSLXS4R6, Nostalgia B0HSFCQBXR, Parlor/Christmas books per log – verify each ASIN is live on Amazon before scheduling.
- No Christmas-themed pins dated after 25.12. Etsy focus for late Dec: Valentine (main), New Year, evergreen seniors/dementia, wall art, bridal, pet portrait.
- Spread times across the day (e.g. 10:00, 12:00, 14:00, 16:00, 18:00, 20:00 Israel time), never double-book a time.
