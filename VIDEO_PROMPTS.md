# Kling prompts that worked

## 2026-12-04 · Christmas Parlor Game Book · hands + book (GOOD)
Image: Etsy listing 4623571639 image 1, cropped to x560–1910, y40–1790 (3:4, no faces, bottom tagline removed).
Settings: Kling 4.0, Keyframes (first frame), 1080p, 5 s, Adaptive ratio — 75 credits.
Prompt: Slow, smooth camera push-in toward the game book. Gentle ambient motion only: candle flames flicker softly, light steam rises from the hot cocoa mugs. The hand on the right slowly picks up one cookie. The book, the printed card and all their text stay perfectly still, sharp and unchanged. Negative: warped or gibberish text, morphing objects, extra fingers, deformed hands, flicker, camera shake, sudden zoom, background shifting.
Result: text stayed sharp, natural motion, no watermark on Standard.

## 2026-12-04 · family scene (REJECTED by owner: faces/smiles looked artificial)
Prompt asked for whispering, laughing, gesturing → avoid acting/expression prompts on faces.

## WORKING (2026-12-04) – Christmas Parlor family ad, 13.3s, cost 150 credits total
- Frames made FREE in ChatGPT (chat "Christmas Ad Treatment"): first frame = family playing printed cards, NO book, same room as end frame; end frame = real cover on table + headline + "AVAILABLE ON ETSY" (GPT composited the real cover faithfully – verify by zoom).
- Kling 4.0 Keyframes, first frame only, 1080p, 10s, ratio Adaptive = 150 credits.
- Motion prompt: "One continuous 10-second shot from a premium Christmas TV commercial. Extremely slow, stabilized push-in (~15 cm over 10 s). Keep framing, faces, identities, anatomy, clothing, lighting consistent. 0-3s father reads card aloud, warm subtle smile; 3-6s daughter guesses with small gesture, son leans in, mother smiles softly; 6-10s father shows the card, brief genuine quiet laugh. Restrained micro-movements, natural blinking. Fire flickers, candle glows. Warm 2700K, natural skin texture. Sound: fire crackle + gentle laughter, no music. Negative: facial morphing, identity drift, exaggerated/frozen smiles, wide open mouths, distorted teeth, extra fingers, warped hands, floating cards, flickering faces, plastic skin, shake, sudden zoom, cuts, new objects, any book, any text."
- Edit: crop bottom 80px (watermark), clean cut at 10.0s to end frame, end frame 3.3s with very gentle 3.5% push (never static), audio carried 0.3s past cut then fades.
- Lessons: never put the product inside the AI scene (scale goes wrong); product only in the end frame. No slow-mo, no freeze, no pasted cover, no crop-zoom to hide errors.

## APPROVED by owner (2026-12-04) – christmas_parlor_ad_v9.mp4 (12.4s)
- Same GPT first frame, Kling 4.0 1080p 10s (150 cr) WITH native dialogue. Key fix vs take 1: a real game beat (clue → guess → confirm → laugh); guesser holds card facing out. Single-paragraph prompt (newlines get dropped by Kling's box!). Lines format: Daughter (playful, enthusiastic): "You put presents under it!" / Father (playfully excited): "A Christmas tree?" / Daughter (delighted): "You got it!"
- Have GPT critique the script as director before generating (free) – it caught the card-logic error.
- Verify: faster-whisper transcript (pip faster-whisper, base.en, pass numpy array) + lip frames.
- Edit: cut at the laugh peak before anyone leaves frame (7.7s), end frame 4.6s with gentle 4.5% push, Pixabay track (Content ID registered – mention), music 0.32 under dialogue → full at cut, fade last 1.1s.
