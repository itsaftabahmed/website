# Measuring SEO and AI visibility

## Google Search Console
- Performance: queries, pages, CTR, position. Use the branded vs non-branded filter (Nov 2025) to watch brand growth. AI Mode traffic is counted inside "Web" totals; the generative AI report (Jun 2026, all sites since Aug 31, 2026) shows AI Overviews and AI Mode together, with clicks and CTR next to impressions since Dec 1, 2026. Also reported: query groups with an impression-share range in Insights, a `generativeAi` type in the API, and a GA4 report when Search Console is linked. A missing report usually means too few AI impressions.
- Platform properties (Jul 2026): a YouTube, Instagram, TikTok or X account can be added as its own property (Add property, pick the platform, authorize) to see how that content does on Google Search. It does not count views inside the platform.
- Connecting tools: use the official Search Console API or exports. The unannounced `searchconsole.googleapis.com/mcp` server found in Dec 2026 is not official; Google said it will be taken down. Do not build on it.
- Pages (indexing): "Alternate page with proper canonical tag" and "Page with redirect" are normal; "Crawled/Discovered – currently not indexed" usually resolves as the site gains trust and internal links.
- Sitemaps: submit once; Google re-reads on its own. Resubmit only if the URL changes or to force a re-read.
- URL Inspection → Request indexing for important new pages (~10/day).
- Refresh targets: pages at positions 8–30 or with high impressions and low CTR.

## Bing Webmaster Tools
- Import from Search Console, submit sitemap, check AI Performance (Copilot/Bing AI citations, cited pages, grounding queries; no clicks).

## ChatGPT (watch)
- Nov 2026: OpenAI reportedly building a Search Console-style tool for businesses to track visibility in ChatGPT. When it launches, verify the site and add it to the monthly checks.

## GA4: AI search channel (step by step)
1. Admin → Data display → Channel groups → Create new channel group (copy of default), e.g. "Channels with AI".
2. Add new channel "AI search": Source matches regex
   `.*(chatgpt|openai|perplexity|claude\.ai|anthropic|gemini\.google|bard\.google|copilot\.microsoft|copilot\.com|meta\.ai|deepseek|grok|you\.com|phind|mistral).*`
3. Save channel → click **Reorder** → drag "AI search" above "Referral" → Apply → Save group. (If it's below Referral it never matches.)
4. Reports → Acquisition → Traffic acquisition → switch the primary dimension to the new channel group.
Treat counts as a floor: many AI apps strip referrers (Claude rarely passes one). AI referrals were ~0.3% of web traffic in 2025–26 studies.

Watch: Google was reported (Oct 2, 2026) testing URL tracking parameters on links in AI Overviews and AI Mode. If it rolls out, AI Overview clicks may become identifiable in GA4 by those parameters; update the channel group when confirmed.

## Manual AI visibility panel (monthly)
- Fixed list of 20–50 buyer prompts ("best AI automation consultant for dental practices", "how much does an AI receptionist cost"…).
- Run each several times in ChatGPT, Perplexity, Gemini, Google AI Mode, Copilot and Claude; log whether the brand is mentioned, which pages are cited, and which competitors/sources appear. AI answers rarely repeat exactly (SparkToro: <1 in 100 chance of the same list twice), so track share of mentions over time.
- Paid trackers if budget allows: Semrush AI Toolkit, Ahrefs Brand Radar, Profound.

## Leading indicators to report
- Indexed pages (Google and Bing), impressions trend, branded search growth, Copilot citations, directory profiles indexed and review counts, third-party mentions, panel mention share, AI-channel sessions and conversions (forms, bookings).

## Sanity checks
- Don't double-count GA4 (direct gtag plus a GA4 tag in GTM).
- Add a "How did you hear about us?" free-text field to booking/contact forms; people often say "ChatGPT".
