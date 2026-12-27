# Carousel style (owner's direction, 2026-12-27; grain and deep red approved)

A mix of two references he sent (kallawaymarketing "Story Diamond", tom__youngs "micro-cult"). Copy the look, never their words or artwork.

**Owner's rules**
- Always ask him about ideas first. List ideas in `_tools/carousels/ideas.md`, let him pick, then design. Mix in very generic posts made for engagement.
- Never put Aftab (photo or name in the headline) in a carousel. The small wordmark in the footer is fine.
- Every carousel is about one customer type and one topic, named on the cover ("plumbers, text this after a missed call").
- 100% helpful: the reader can use it without hiring anyone. End with "save this", not a sales pitch.
- Animated slides (MP4). 4 to 5 slides each. Single images are generic and shareable (a joke or a hard truth any owner knows).

- On 2026-12-27 he also asked for versions for any small business. Those use everyday scenes (desk phone, shop front) and no trade words: `_tools/carousels/build_smb.py`.

- 2026-12-27: "do not cover too much space, easier to read". Use the airy layout for all new decks: add `air` to `.slide` and copy the helpers in `build_smb.py`. Headline about 150px, side margins 110px, body 48px, texts 52px, one idea and about 20 words per slide, nothing crossing over words, bold handwriting (Caveat), clear empty space between headline and content.

**Look** (`style.css`, loaded after `brand.css`)
- Slides alternate flat near-black and flat deep red `#B8111C` (`.slide.r`, chosen 2026-12-28; the bright brand red was "too much" as a background, so keep `#ED1825` for small accents and glow) with soft moving TV / film grain over the whole slide. Barely noticeable. No gradients. He rejected crumpled paper, halftone dots and worn poster textures (2026-12-27). `scripts/texture.py` makes the grain.
- Headline: `.lo` (Archivo, lowercase, tight) plus one huge italic word or phrase `.se` (Playfair). Red with `.neon` glow on black, white on red.
- Handwriting `.hw` for short side notes only. Few words.
- One hand-drawn picture from the customer's world per cover (burst pipe, storm-hit roof, forgotten quote): white wobbly outline, black fill, hatch shading, red glow.
- Text messages sit in dark phone frames. Footer: wordmark left, arrow right; last slide shows the website.
- Label example companies, charts and numbers.

**Motion**
- Covers loop and look complete on the first frame. Inside slides build up in reading order, finish by about 4.5 s, then hold.

**Files:** `_tools/carousels/build.py` makes all decks. Reuse its helpers (`sec`, `foot`, `boil`, `hatch`, `hand`, `steps`, `save`).
`NODE_PATH=$(npm root -g) node .claude/skills/carousel/scripts/animate.js <deck.html> <out>` makes the MP4s and still PNGs. Run decks at the same time. Use `render.js` for single images.
Fonts Playfair Display and Reenie Beanie are both under the open OFL license.
