---
name: carousel
description: Design social media carousels (Instagram, LinkedIn, Facebook) for Aftab Ahmed in the look of iamaftabahmed.com. Use whenever the owner asks for a carousel, slides for a post, a swipe post, cover slide, or gives a carousel style or reference to follow.
---

# Carousels for Aftab Ahmed

Aftab builds AI receptionists, lead follow-up and ads. The carousels bring in **home service owners first** (HVAC, plumbing, roofing, electrical, junk removal, dumpster rental, septic, tree service, trash bin cleaning), then **doctors and dentists**, then **law firms**. All in the US.

## 1. The style comes first
1. If `STYLE.md` exists next to this file, follow it. It is the owner's chosen carousel style.
2. If it does not exist, ask for the style (screenshots, a link or a description) before designing. Do not invent one.
3. When the style arrives, study it: grid, type sizes, how much text per slide, image use, cover formula, how slides connect. Copy the **layout ideas**, never another creator's logo, photos, artwork or wording. Use Aftab's colors, fonts, photo and logo unless the owner asks to change them.
4. Make one cover and one inside slide first and show them. After the owner approves, write the rules into `STYLE.md` so every later carousel matches.

## 2. Brand kit (from the live website)
Everything is in `brand.css`. Start each deck with `<link rel="stylesheet" href="...brand.css">` and one `<section class="slide">` per slide.

| Item | Value |
|---|---|
| Background | near-black `#0A0A0A`, cards `#141414`, lines `#2E2E2E` |
| Red | `#ED1825` (fills), `#FF5A63` (small red text on black) |
| Text | white, soft `#D9D9D9`, muted `#B2B2B6` |
| Headlines | Archivo, wide and heavy: `.display` (900, uppercase) and `.h` (800). The key phrase goes in `<em>`: light italic with a red underline |
| Body | Plus Jakarta Sans |
| Logo | text wordmark `<span class="wm"><b>aftab</b><em>ahmed</em><i></i></span>` with the red square |
| Photo | `images/aftab-cutout.webp` (transparent, 1312 x 1199, cap and black shirt), round one: `images/aftab-avatar.webp` |
| Icons | red, white and black 3D icons: `python3 .claude/skills/carousel/scripts/icon.py` lists them, add a name to print the SVG |
| Signature pieces | red glow behind the photo (`.glow`), tilted red strip (`.strip`), dot grid (`.dots`), chat bubbles, big round corners, pill buttons |

`examples/website-look.html` shows the website look at slide size. It is an example, not the carousel style. For anything not covered here, look at `index.html` and `assets/home/*.css`.

**What the owner likes:** bold type, black and red, his photo large, real-looking phone and chat scenes, 3D icons, one clear idea at a time.
**What he has rejected:** white backgrounds, green, clutter and long text, generic "AI slop" (stock gradients, purple, emoji rows, identical card grids), and also designs that are too plain.

## 3. Writing rules
- Plain words a busy owner understands. US spelling. No em dashes, no hype words, no jargon without explaining it.
- One idea per slide. Aim for 25 words or fewer; a slide with an example text message may run longer.
- Slide 1 names the reader or their problem in 10 words or fewer. The last slide has one action: "Book a free 30-minute call" with iamaftabahmed.com, or one comment or follow request.
- Get topics and facts from this repo: `blog/` posts, `_tools/KEYWORDS.md` (words owners type), `_tools/social/` (existing captions), `_tools/SEO_AGENT_BRIEF.md` (one trade per week, so carousels can match that week's post).

**Never make up** results, clients, quotes, statistics or experience. Facts that can be used: 1,500+ projects, 8+ years in design and marketing, plans at $297 (Standard, with a 24/7 AI receptionist, no setup fee, cancel anytime), $997 (Premium, 90 days to start) and from $2,497 (Custom) a month with the ad budget separate. The website testimonials are not confirmed yet, so do not use them or their numbers (such as "3x more booked calls") until the owner confirms them. The case studies have no result numbers. Use outside statistics only with a checked source named on the slide. Label sample companies and messages as examples. No guarantees.

## 4. Size and export
- 1080 x 1350 (4:5) for every slide, up to 20 slides. 6 to 9 is a good length.
- Keep text at least 90px from the edges. The Instagram profile grid shows a 3:4 crop, which trims about 34px from each side, so check the cover.
- Smallest text 28px. White on red only for large or bold text.

```
NODE_PATH=$(npm root -g) node .claude/skills/carousel/scripts/render.js <deck.html> <output folder>
```
This saves `01.png`, `02.png` and so on, `carousel.pdf` (LinkedIn uses the PDF) and `overview.png`. It warns about text near the edge, text that is too small and missing files. It cannot see text hidden behind a photo, so always open `overview.png` and look before sending.

## 5. Working with the owner
1. Show the slide text and the cover first for a new topic. Then make the full set.
2. Send the slides as images in the chat, the PDF if it is for LinkedIn, and a short caption (first line is the hook, no more than 5 hashtags).
3. Keep each deck's source in `_tools/carousels/<YYYY-MM-DD>-<topic>/deck.html`. PNG files are ignored by git, so send them in chat.
4. Nothing is posted anywhere without the owner saying so. If he wants to edit in Canva, use the Canva connector.
5. Do not change website pages and never push to `main`: that publishes the live site. Another chat ("Personal Website") looks after it.

Accounts: Instagram @itsaftab.ahmed, YouTube @ItsAftab_Ahmed, TikTok @itsaftab_ahmed, LinkedIn iamaftabahmed.
