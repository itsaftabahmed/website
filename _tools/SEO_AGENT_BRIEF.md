# SEO brief for the agent: rank iamaftabahmed.com in US home services

> **HOLD (Dec 30, 2026):** the new homepage and pricing page are on the working branch and wait for the owner's OK. Until this note is removed, do scheduled work in a separate worktree made from `origin/main` and push only that commit to `main`. Never push this branch's HEAD to `main`.

Written 2026-12-22 from two sources: Google Search Console (Sep 30 to Dec 20, 2026) and the code in `itsaftabahmed/website` at commit `7ba7fb4`.

**Goal (owner, 2026-12-22):** rank on Google in the USA for home service businesses, across all home service trades. The reader is the business owner (HVAC, plumbing, roofing and so on), not the homeowner.

**How to use this file**
1. Save it as `_tools/SEO_AGENT_BRIEF.md`.
2. Follow the site's existing guides: `blog/WRITING_GUIDE.md`, `_tools/INDUSTRY_GUIDE.md`, `_tools/MONTHLY_SEO.md`. This brief sets priorities. It does not cancel their quality, honesty or testing rules.
3. Do section 4 first, then follow the calendars in sections 5 and 6.
4. If the repo has changed since `7ba7fb4`, check each task against the current file before you edit.
5. Never do the items in section 8. Send the items in section 7 to the owner.

---

## 1. Where the site stands

| Measure (Sep 30 to Dec 20, 2026) | Value |
|---|---|
| Clicks / impressions, all countries | 6 / about 2,210 |
| Clicks / impressions, US | 2 / 1,353 |
| US average position, week of Oct 12 → week of Dec 14 | 78.3 → 24.6 |
| Search terms listed | 259 |
| Terms that mention home services | 5, with 13 impressions, positions 51.8 to 68.2 |
| Terms that name a trade (HVAC, plumbing, roofing...) | 0 |
| Outside sites linking here | 2 |
| Pages indexed | 56 |

What the data says about search length:

| Words in the search | Terms | In the top 10 |
|---|---|---|
| 1 to 5 | 179 | 0 |
| 6 to 8 | 53 | 2 |
| 9 or more | 24 | 6 |

Most long terms had only one or two impressions, so treat this as a direction and not as proof. Google has said its January 2027 core update looks at content for longer, more complex questions, including freshness. That points the same way.

---

## 2. The gaps, biggest first

| # | Gap | Evidence | Who can close it |
|---|---|---|---|
| G1 | **No first-hand experience in the posts** | `_tools/OWNER_QUESTIONS.md` has 11 post questions waiting and 0 answered | Owner answers, agent adds |
| G2 | **No proven results** | All 10 case studies say what was tracked. None gives a number. | Owner supplies, agent adds |
| G3 | **Testimonials cannot be checked** | 9 homepage quotes with a name and role, but no company, photo or link | Owner confirms |
| G4 | **Almost no links from other sites** | 2 linking sites | Owner |
| G5 | **Home services is under-covered** | 13 of 131 queued topics are for home services. They name only HVAC, plumbing and flooring. | Agent: section 5 |
| G6 | **The home services page has no trade detail and no prices** | `/industries/home-services/` lists trades by name only and shows no price. The flooring case study is not on it. | Agent: T2 |
| G7 | **The homepage does not link the two best home service posts** | "Latest guides" shows the 3 newest posts. `hvac-missed-calls` and `facebook-ads-for-home-services` are not linked from the homepage. | Agent: T3 |
| G8 | **Posts miss the words owners type** | "follow up on an estimate" appears 0 times in the text scripts post. The Facebook ads cost post never names a trade. | Agent: section 6 |
| G9 | **Calculators treat all trades as one** | Both calculators have a single "HVAC, plumbing & home services" preset | Agent: T5 |
| G10 | **Two pages were never crawled** | `/industries/` and `/blog/ai-receptionist-cost/` | Owner requests indexing. Agent: T4 |

**Not gaps. Do not spend time here.** Checked on every page: one H1, title of 60 characters or fewer, canonical, valid JSON-LD, sitemap complete, no broken links between pages. `/shorts/` returns 404, but nothing in the code links to it, and a 404 for a deleted page is normal. `http` and `www` addresses in the "not indexed" report are normal. So is `feed.xml`.

---

## 3. Where the site can win, and where it cannot yet

Checked on Google with US settings, 2026-12-22. "Open" means forums, videos and small sites hold page one. There are no volume or difficulty numbers behind this.

**Go for these**

| Search | Page one today | Chance |
|---|---|---|
| missed call text back for contractors | Reddit first, then six small vendors | Open |
| how to get epoxy flooring leads | Reddit, Facebook, YouTube, companies selling leads | Open |
| google ads for tree service | YouTube videos, small niche agencies | Open |
| do facebook ads work for plumbers | Reddit, YouTube, small agencies | Open |
| facebook ads for junk removal | Facebook groups, Reddit, YouTube, three small sites | Open |
| how to professionally follow up on an estimate | Reddit first, then small software blogs | Open |
| how to get roofing leads without door knocking | Reddit, Forbes, Facebook, small sites | Medium |
| gohighlevel for hvac | GoHighLevel's own site, then agency guides | Medium |
| facebook ads for home service business | Reddit, Facebook, YouTube, four agencies | Medium |

**Do not chase these as a main phrase yet**

| Search | Why |
|---|---|
| ai receptionist for hvac, ai receptionist for plumbers | Eight software companies hold page one for plumbers |
| missed call text back, lead response time, facebook ads cost | The site sits at positions 64 to 83. It needs links, not more words. |
| "roofing leads", "concrete leads" and other bare "leads" terms | Lead sellers rank, and many searchers want to buy a list |

The full list of 248 searches across 28 trades is in the owner's workbook "SEO data and long-tail keywords", tab "Long-tail keywords". Use that tab for wording. The calendar below replaces its "Trade plan" tab.

---

## 4. One-time tasks for the agent

Do these now, before the January 2027 core update starts. Once it is rolling out, finish anything half done and hold the rest until it completes.

### T1. Reorder the blog queue
File: `blog/topics.md`
- Put these 12 lines at the top of the queue, in this order:

```
- [ ] Missed call text back for contractors and plumbers: setup and message examples | missed call text back for contractors
- [ ] How to get epoxy flooring leads without buying shared lists | how to get epoxy flooring leads
- [ ] Roofing estimate follow-up texts: what to send, and what to send during a claim | roofing estimate follow up text
- [ ] Google Ads for tree service companies: jobs to bid on and jobs to skip | google ads for tree service
- [ ] Do Facebook ads work for plumbers? When they do and when they don't | do facebook ads work for plumbers
- [ ] Facebook ads for junk removal: offers, photos and a starter budget | facebook ads for junk removal
- [ ] How to get roofing leads without door knocking | how to get roofing leads without door knocking
- [ ] GoHighLevel for HVAC companies: what to set up first and what to skip | gohighlevel for hvac
- [ ] Facebook ads for a painting business: interior, exterior and slow months | facebook ads for painting business
- [ ] Facebook ads for bathroom and kitchen remodeling: fewer, better leads | facebook ads for bathroom remodeling
- [ ] Google Ads for electricians: panels, EV chargers and repair calls | google ads for electricians
- [ ] Facebook ads for a cleaning business: win repeat clients, not one-offs | facebook ads for cleaning business
```

- Delete "Missed call text back examples for contractors, dental offices and law firms". The first new line and `/tools/missed-call-text-back-generator/` cover it.
- Delete "How contractors can follow up on quotes and win more jobs". The text scripts post covers it (section 6).
- "Google Ads vs Facebook Ads for local service businesses" is queued twice with the same phrase. Keep one. Merge "Google Ads vs Facebook ads: which is better for leads?" into it.
- Move "AI receptionist for HVAC and home service businesses" below the 12 lines.
- Record the change and the date in `_tools/KEYWORDS.md`.

**Done when:** the first unchecked line is the contractors post, and no two queued lines share a phrase.

### T2. Make the home services page the hub for every trade
File: `_tools/gen_industries.py` (the `home-services` dict and `IND_PROJ`). Never edit the generated HTML.
1. Change `'home-services': ['hvac', 'roofing']` to `['hvac', 'roofing', 'flooring']`.
2. Add a "By trade" section. Give each trade 2 or 3 sentences about how calls and jobs work in that trade, plus a link to its post once the post is live. Start with HVAC, plumbing, roofing and flooring. Add a trade only when its post is published.
3. Add these three FAQs. Write each answer so that it makes sense when copied out alone:
   - **How much does this cost for a home service business?** Facts, from `/pricing/`: (updated Dec 30, 2026, source `_tools/plans.py`) Standard $297, Premium $997, Custom from $2,497 a month. Standard has no setup fee and can be canceled anytime. Premium and Custom start with 90 days. The ad budget is separate and paid straight to Google or Meta. Link to `/pricing/`.
   - **Is an AI receptionist or an answering service better for after-hours calls to an HVAC or plumbing company?** Give a direct pick for each case. Link to `/blog/ai-receptionist-vs-answering-service/`.
   - **How should a contractor follow up on an estimate that goes quiet?** Link to `/blog/home-service-follow-up-text-scripts/`.
4. Run `python3 _tools/gen_industries.py`, then update the sitemap `lastmod`.

**Done when:** the page shows a price, three case studies, four trade blocks and nine FAQs, and passes the site check at 390px.

### T3. Pin home service guides on the homepage
File: `_tools/chrome.py`, function `guides_html()`.
Show 3 cards: `hvac-missed-calls`, `facebook-ads-for-home-services`, then the newest post. If the newest post is one of the two, show the next newest. Run `python3 _tools/chrome.py`.

**Done when:** both posts are linked from `index.html`.

### T4. Give `/blog/ai-receptionist-cost/` stronger links
It has 6 internal links. Add one from `/pricing/` and one from `/blog/hvac-missed-calls/`, each where a reader would want it. `/industries/` already has 59 internal links, so more links will not help it. Ask the owner to request indexing for both.

### T5. Add trade presets to two calculators
Files: `tools/missed-call-calculator/index.html` (no generator script found, so edit it directly) and `_tools/gen_tool_gads.py`.
Add HVAC, Plumbing, Roofing, Electrical, and Flooring & remodeling to the business type list. Keep the existing `home` value working, because shared links may use it. The page calls its starting numbers examples and not statistics. Keep that label, and ask the owner for realistic job values before you publish.

**Done when:** each preset loads, and both pages pass the site check.

### T6. Add the missing touch icon
Many pages link to `/apple-touch-icon.png`, and the file does not exist. Add a 180 x 180 PNG of the logo at the site root.

---

## 5. Monday posts, December 28 to March 15

One new post a week, as the owner decided on 2026-11-23. **All 12 are home services.** Dental and law keep their turns in the improvement runs.

| Monday | Phrase | URL slug | What makes this post different | Question for the owner |
|---|---|---|---|---|
| Dec 28 | missed call text back for contractors | `missed-call-text-back-for-contractors` | Emergency call against quote call, with a separate text for each | What do callers usually reply to the first text? |
| Jan 4 | facebook ads for junk removal | `facebook-ads-for-junk-removal` | Pricing from a photo, same-day slots, before and after pictures | Have you worked with a junk removal company? |
| Jan 11 | how to get epoxy flooring leads | `epoxy-flooring-leads` | Garage photos, square footage and floor condition before the visit; shared leads against your own | What brought the best leads for a flooring client? |
| Jan 18 | roofing estimate follow up text | `roofing-estimate-follow-up-texts` | Texts for a retail job and for an open insurance claim | How long do roofing customers take to decide? |
| Jan 25 | google ads for tree service | `google-ads-for-tree-service` | Storm and hazard work against trimming; searches to block, such as DIY and jobs | Have you run ads for a tree company? What surprised you? |
| Feb 1 | do facebook ads work for plumbers | `do-facebook-ads-work-for-plumbers` | A straight yes or no by job type; leaks need search ads | Which plumbing offer worked or failed on Facebook? |
| Feb 8 | how to get roofing leads without door knocking | `roofing-leads-without-door-knocking` | Channels compared by speed and cost, with an order to try them | Which channel gave your roofing client the best jobs? |
| Feb 15 | gohighlevel for hvac | `gohighlevel-for-hvac` | Screenshots of a real pipeline, and what GoHighLevel does badly for dispatch | Can you share screenshots of an HVAC setup? |
| Feb 22 | facebook ads for painting business | `facebook-ads-for-painting-business` | Interior work in slow months; quotes from photos and room counts | Which photo or video style gets the most replies? |
| Mar 1 | facebook ads for bathroom remodeling | `facebook-ads-for-bathroom-remodeling` | Budget question in the form; long decisions; covers kitchens too | What budget question do you put in the form? |
| Mar 8 | google ads for electricians | `google-ads-for-electricians` | Panel and EV charger jobs against small repairs | Which electrical jobs were worth the click cost? |
| Mar 15 | facebook ads for cleaning business | `facebook-ads-for-cleaning-business` | Repeat clients against one-off cleans; office walk-throughs | What offer turned one-offs into repeat clients? |

Ask the owner question **the week before**, so that the answer is in the post on day one.

**Rules for each post, on top of `WRITING_GUIDE.md`**
- Answer the phrase in the first two sentences.
- Use at least three H2s that are full questions of nine words or more, written the way an owner would ask them.
- **Swap test:** replace the trade name with another trade. If most of the post still reads true, it is not ready. Add trade detail, or fold it into the home services page.
- If the owner has not worked in that trade, say so plainly or leave experience out. Never imply it.
- Link to `/industries/home-services/`, one matching tool and one related post. Add the trade block to the hub page (T2) on the same day.

After March 15, continue in this order, one a week: dumpster rental, septic, trash bin cleaning, landscaping, pressure washing, lawn care, pest control, garage doors, moving, handyman, solar, window cleaning, carpet cleaning, gutters, fencing, concrete, water damage, appliance repair, locksmiths, pools. At one a week, all 30 trades are covered by early August 2027.

**Changed 2026-12-22 (owner: include niche trades such as garbage and junk removal):** junk removal moved from Feb 1 to Jan 4, the next four posts moved back one week, and dumpster rental, septic and trash bin cleaning now come first after March 15. Page one for trash bin cleaning ads is mostly general cleaning guides and old press releases.

**Separate trade pages stay paused** (owner decision, 2026-11-22). Propose one, for example `/industries/roofing/`, only when all three are true:
1. The trade's post got 100 or more US impressions in 28 days.
2. There is a real client result for that trade.
3. The owner says yes.

---

## 6. Thursday improvements

If an owner answer is waiting, add that first. Otherwise:

| Thursday | Page | What to add |
|---|---|---|
| Dec 24 | `/blog/home-service-follow-up-text-scripts/` | An H2, "How do you follow up on an estimate without being pushy?", answered in one sentence and then with texts. Use "follow up after sending an estimate" once, naturally. |
| Dec 31 | `/blog/facebook-ads-for-home-services/` | An FAQ, "Do Facebook ads work for contractors?", and a table by trade: job type, offer, and Facebook or Google. Link to trade posts as they go live. |
| Jan 7 | `/blog/ai-receptionist-vs-answering-service/` | An H2, "Is an AI receptionist or an answering service better for after-hours calls?" A close version of this search already shows at position 8. |
| Jan 14 | `/blog/lead-response-time/` | A one-sentence direct answer above the list under "What is a good lead response time?" Link to `/tools/speed-to-lead-calculator/` with the words "lead response time calculator". Those searches show at positions 11 and 20. |
| Jan 21 | `/blog/facebook-ads-cost-small-business/` | An H2 on what Facebook ads cost for home service businesses. Use sourced ranges, or examples labelled as examples. |
| Jan 28 on | The normal rotation | Pages at positions 8 to 30 first |

Leave `/blog/hvac-missed-calls/` alone until mid-January. It was improved on December 17 and needs time to show a result.

---

## 7. Only the owner can do these

Send this list to Aftab. Remind him once a week, and do not act for him.

1. ~~Check the new Search Console owner added on 2026-12-22.~~ Done: Aftab confirmed on 2026-12-23 that he added it. Do not ask again.
2. **Answer the 11 waiting questions** in `_tools/OWNER_QUESTIONS.md`. One or two lines each, or one voice note for all.
3. **Give one real number for each home service case study:** HVAC in Austin, roofing in Denver, flooring in Charlotte. For example, booked calls per week before and after. If nothing was recorded, say so and use a screenshot of the setup.
4. **Confirm each of the 9 homepage testimonials.** For each one: is this a real client, did they agree to be quoted, and can the site show their company, photo or a link to the original? Take down any he cannot confirm. US consumer rules ban fake testimonials.
5. **Request indexing** for `/industries/` and `/blog/ai-receptionist-cost/`, using URL Inspection in Search Console.
6. **Get links and mentions:** a link from the About page of each agency brand he runs, a link on every social and freelance profile, and client reviews on the directory profiles he already created (Clutch, UpCity, DesignRush, GoodFirms).
7. **Record one short video per trade post** and send the YouTube link. YouTube held page-one spots for 6 of the 11 searches checked.
8. **Check search volume** for the 12 phrases in Google Keyword Planner.

---

## 8. What cannot be improved, or must not be tried

| Item | Why | Do this instead |
|---|---|---|
| Ranking by a fixed date | Google decides. Some changes take months. | Judge trends every 28 days |
| Forcing Google to index a page | You can only request it | Make the page worth indexing |
| Broad terms such as "ai receptionist" | Software companies hold them, and this site has 2 linking sites | Win trade questions first |
| A Google Business Profile or map rankings | Profiles are for businesses that meet customers in person. This one works remotely. | Skip local listings |
| City pages or a US address | Doorway pages break Google's spam policy | One national page per need |
| Click-rate tuning | 6 clicks are too few to learn from | Wait for 1,000 US impressions a month |
| Core Web Vitals reports | Too few visitors for Google to show data | Keep pages light |
| More schema, `llms.txt`, AI-only rewrites | Google says they are not needed for its AI results | Better answers |
| Publishing faster | `_tools/SEARCH_UPDATES.md` notes that sites publishing AI content in bulk were hit hardest in November 2026 | One strong post a week |

**Never:** invent results, quotes, clients or statistics. Buy links. Change dates without a real update. Post on Reddit or in groups as the owner. Publish a page for every keyword variation.

---

## 9. Measure and report

Report to the owner on the first Monday of each month, using US data for the last 28 days.

| Measure | Now | Goal by March 21, 2027 |
|---|---|---|
| Home service search terms showing | 5 | 40 |
| Home service impressions | 13 in 12 weeks | 300 a month |
| Home service terms in the top 20 | 0 | 6 |
| US clicks | 2 in 12 weeks | 20 a month |
| Sites linking here | 2 | 10 |
| Case studies with a real result | 0 of 10 | 3 |
| Owner questions answered | 0 of 11 | 11 |

These are goals, not forecasts.

**Stop and rethink when:**
- Three new posts in a row are still not indexed after four weeks. Pause new posts and only improve old ones.
- A trade post has fewer than 10 US impressions after eight weeks. Do not write a second post for that trade. Improve it or fold it into the hub page.
- A core update is rolling out. Make no site-wide changes. Compare results a week after it completes.

**Report format:** what changed, the table above, the three terms that moved most, one thing that did not work, and what is needed from the owner. Keep it under one page.
