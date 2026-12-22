# Monthly SEO & AI-visibility check

Runs once a month. Goal: keep the site technically clean, connect it to every profile that mentions Aftab, and keep content fresh. Follow the "Quality rules" in `blog/WRITING_GUIDE.md` for any text you write.

## 1. Find profiles and mentions, and connect them
- Use web search for: `"iamaftabahmed.com"`, `"Aftab Ahmed" AI automation`, and `"Aftab Ahmed"` on clutch.co, upcity.com, designrush.com, goodfirms.co, expertise.com, sortlist.com.
- For every profile that clearly belongs to Aftab (it links to iamaftabahmed.com or matches the name, services and email), add its URL to the `sameAs` lists in the homepage JSON-LD (both the `Person` and the `ProfessionalService` entries) and to the `Person` on `about/index.html`. Don't add duplicates. Never add a profile you can't confirm is his.
- Record what was found (and what wasn't) in the log below.

## 1b. AI-answer visibility check
- Web search these and note whether iamaftabahmed.com or Aftab Ahmed appears in results or AI summaries: "ai receptionist for small business", "missed call text back", "facebook ads cost small business", "speed to lead", "law firm client intake", plus the main query of the two newest posts.
- Note which pages win those queries instead and what they have that ours lacks (data, comparison tables, video, more sources). Add one improvement idea per query to the log, and use the best one in step 3.
- In the summary, ask the owner to try 3 of these questions in ChatGPT and Perplexity and send screenshots.


## 1d. AI recommendation test and "cited vs chosen" (owner step, monthly)
- Ask the owner to run the 10 questions in `_tools/AI_TEST_SET.md` in Google AI Mode, Gemini and ChatGPT and fill in the table (shown or not, which customer we were matched to, strengths and weaknesses mentioned, sources cited). Remind them answers change, so the same questions are re-run every month.
- When an answer describes Aftab wrongly, open the sources it cites and list what we control and should fix (old profile text, directory listings, an outdated page).
- Track three things separately in the summary: **cited** (our page used as a source), **recommended** (Aftab named as an option) and **action** (calls booked and leads from the CRM and analytics). Ask the owner to check Search Console for any AI features or generative AI performance report and send the numbers. Traffic and citations are early signs; booked calls and clients are the score.
## 1c. Keyword plan
- Keyword plan: review `_tools/KEYWORDS.md` against Search Console queries; add new long-tail topics to `blog/topics.md` for phrases with impressions but no dedicated page.

## 2. Technical check
- Run the Playwright check over every page in the sitemap: no horizontal scroll at 390px, one H1, valid JSON-LD, no broken internal links, no JS errors. Fix anything that fails.
- Confirm every published page is in `sitemap.xml` and every sitemap URL exists.
- Confirm `robots.txt`, `llms.txt` and `feed.xml` are consistent with the published pages (every blog post and industry page listed in llms.txt).

## 3. Refresh one older post
- Pick the oldest blog post not refreshed in the last 3 months (see log).
- Improve it: sharpen the answer under each heading, add one useful FAQ or example, update anything outdated on the platforms, and add internal links to newer posts and the matching industry page.
- Update its `dateModified` (JSON-LD), the sitemap lastmod, and note it in the log.

## 4. Finish
- Commit as `Monthly SEO check: <month YYYY>` and push to the working branch and `main` (`git push origin HEAD:main`).
- IndexNow ping (best effort) for any changed URLs, same format as in the writing guide.
- Reply with a short summary: profiles found/connected, issues fixed, post refreshed.

## Log
- 2026-10-02: set up. Directory profiles created by owner (Clutch, UpCity, DesignRush, GoodFirms, Expertise.com); not yet indexed by search, so not yet in sameAs.
- 2026-10-05: monthly run 1. Profiles: none of the directory profiles are indexed by search yet (searched name + domain + each directory); nothing added to sameAs. Not added: YouTube @AftabAIAgent and @iamaftabahmed (not confirmed as Aftab's). Technical: all 19 pages pass (no overflow at 390px, one H1, valid JSON-LD, no broken links); sitemap, llms.txt and feed.xml all consistent. Refresh: all posts are under a week old, so did an internal-linking refresh of facebook-ads-clicks-but-no-calls (links to the new follow-up scripts and no-shows posts + industries hub), dateModified 2026-10-05.
- 2026-10-12: one-time directory check. Searched "iamaftabahmed.com" and "Aftab Ahmed" with each directory (Clutch, UpCity, DesignRush, GoodFirms, Expertise.com): none indexed yet, nothing added to sameAs. Other "Aftab Ahmed/Ahmad" profiles found (Fiverr, LinkedIn, Cal.com) belong to other people and were not added. Next check: monthly run on Nov 5.
- 2026-10-19: refreshed facebook-ads-cost-small-business (top page in Search Console: "facebook ads cost", "facebook advertising cost", "facebook ads pricing"). New title/H1/meta aimed at those queries, added monthly budget section with example table, CPM/CPC/cost per lead explainer with Ads Manager steps and worked example, management cost section, 3 new FAQs, links to speed-to-lead, missed-call-text-back and industries hub; author url fixed to /about/; dateModified 2026-10-19.
- 2026-10-25: GEO/AEO upgrade. Added verified sources boxes + JSON-LD citation to all 12 posts (IRS, FTC, HHS, ABA, CTIA, Google, Meta, HBR), an About the author box, per-post 1200x630 share images (images/og, generated by _tools/og.js), 4 comparison topics in the queue, and step 1b (AI-answer visibility check) to this routine. Fixed mobile overflow on two older post tables.
- 2026-11-05: monthly run. Profiles: still no directory profile indexed (searched "iamaftabahmed.com" and name + Clutch/UpCity/DesignRush/GoodFirms/Expertise/Sortlist); the site's About page is indexed. X account @iAftabAhmed found but not confirmed as Aftab's, not added. AI visibility: site not in top results for "ai receptionist for small business", "facebook ads cost small business", "automated lead follow up", "law firm client intake" (vendor blogs dominate). Ideas: AI receptionist post needs a clear monthly price range table (competitors show $50-500/mo); law firm intake post could cite Clio Legal Trends Report answer-rate data; follow-up post could add a downloadable sequence template; Facebook cost post is fine, keep updating benchmarks. Technical: 34 pages pass; sitemap, llms.txt, feed.xml consistent. Refresh: reduce-dental-no-shows (cleaned table markup, new-patient section linking Facebook ads for dentists, link to automated follow-up post, new FAQ on repeat no-shows, Related updated), dateModified 2026-11-05.

- 2026-12-05: monthly run. Profiles: searched "iamaftabahmed.com" and the name with Clutch/UpCity/DesignRush/GoodFirms/Expertise/Sortlist: still no directory profile indexed; only other people named Aftab Ahmed found (LinkedIn, Goodreads, Archinect), nothing added to sameAs. AI visibility: "no show rate how to calculate" is won by vendor pages (Zocdoc, OWOX, Curogram, Weave, Koalendar calculator); idea: our post already has AAFP/Annals/MGMA sources, add a short "denominator" comparison (scheduled vs completed+no-shows) since several winners explain it. Technical: all 54 sitemap pages pass at 390px (one H1, valid JSON-LD, no JS errors, no overflow), 54 internal links all 200, sitemap/llms.txt/feed.xml consistent. Bug fixed: real-estate-follow-up-scripts showed a literal "{faqhtml}" instead of its FAQ (template placeholder); FAQ restored. Refresh: real-estate-follow-up-scripts (FAQ restored with self-contained answers plus a new after-showing question, section openings name their subject, 30-day table moved to the site table style, Zillow 7-day plan added as a source, links to lead response time and Facebook ads for real estate posts, free-tool box now the speed to lead calculator), dateModified 2026-12-05. Free tools: Google Ads budget calculator launched Dec 4, not indexed yet.

- **Free tools check (monthly):** search for each tool's main phrase from `_tools/TOOLS_GUIDE.md`, note whether the tool page appears, and write one improvement idea per tool in the report. If the owner shares Search Console data, list which tools get impressions and clicks.

## Home services targets (report every month, US data, last 28 days)
Ask the owner for a fresh Search Console export first. Targets and stop rules: `_tools/SEO_AGENT_BRIEF.md`, section 9.
| Measure | Sep 30 to Dec 20, 2026 | Goal by Mar 21, 2027 |
|---|---|---|
| Home service terms showing | 5 | 40 |
| Home service impressions | 13 in 12 weeks | 300 a month |
| Home service terms in the top 20 | 0 | 6 |
| US clicks | 2 in 12 weeks | 20 a month |
| Sites linking here | 2 | 10 |
| Case studies with a real result | 0 of 10 | 3 |

US average position went from 78.3 (week of Oct 12) to 24.6 (week of Dec 14), partly because the site now shows for more specific questions.

## Analytics baseline (Search Console + GA4, pulled 2026-12-12 by the owner's Chrome session)
- Search Console, Sep 30 to Dec 9: 5 clicks, 1.79K impressions, 0.3% CTR, average position 56; 242 queries, none with a click (all 5 clicks anonymized/branded). Last 28 days: 4 clicks, 887 impressions, position 45.1.
- Best positions to push next (Thursday runs and backlinks first): "calculate patient no-show rate" 15.7 and "how to calculate no show rate" 26.8 (`/blog/no-show-rate/`, 31.5); "facebook ads for dentists" variants 22 to 41 (`/blog/facebook-ads-for-dentists/`, 45.7); `/blog/insurance-lead-follow-up/` 40.1; `/blog/hvac-missed-calls/` 37.9.
- Biggest impression pages sit at 64 to 72 (missed-call-text-back, facebook-ads-cost, lead-response-time, real-estate-follow-up-scripts): they need authority (backlinks), not more words. missed-call-text-back, facebook-ads-cost and real-estate scripts dropped sharply in the last 28 days; owner to run URL Inspection.
- Indexing: 52 indexed. Never crawled: `/pricing/`, `/industries/`, `/blog/ai-receptionist-cost/` (owner to request indexing). Backlinks: 5, all from one site.
- GA4, Sep 13 to Dec 11: 478 sessions, 75% direct, homepage 67% of views; no AI referrals yet. generate_lead fired 3 times, book_call_click 30, but no key events are set.
- Fixed on the site (2026-12-12): calculator and quiz events (`tool_used`, `tool_result_shared`, `calculator_cta`, `plan_cta`) were only pushed to the dataLayer, which GTM does not forward; they now go to GA4 with `gtag('event', ...)`. Stray `/ai-receptionist-cost-calculator` now redirects to the tool. `/blog/ai-receptionist-cost/` linked from the missed-calls solution page and the AI receptionist vs answering service post.
- Owner actions (GA4 and Search Console settings, not code): mark generate_lead, book_call_click and whatsapp_click as key events; define internal traffic and turn on the filter; link Search Console to GA4; request indexing for the 3 uncrawled URLs; add utm_medium to the Product Hunt link.
