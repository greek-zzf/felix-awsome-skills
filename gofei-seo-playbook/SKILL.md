---
name: gofei-seo-playbook
description: Use when the user asks how to grow or diagnose a new website's Google SEO while building sites, including no impressions after launch, indexing vs ranking confusion, GSC clicks/impressions/CTR/average position, keyword and KGR selection, long-tail strategy, backlinks/referring domains, title/meta CTR, traffic drops, SEO stage planning, or prioritizing next SEO actions.
---

# Gofei SEO Playbook

## Overview

Use this as a practical new-site SEO operating model. Treat rankings as the result of three engines working together: a high-quality page that deserves to rank, enough authority from healthy referring domains, and user behavior that proves the page satisfies the search intent.

When applying this skill, diagnose from Google Search Console signals first. Do not let Ahrefs/SEMrush volume estimates override real GSC data from the site.

## First Response Pattern

For SEO questions, start by stating:

- **Assumptions**: site age, page type, target market, keyword type, and any missing data.
- **Likely stage**: 起步期, 验证期, 扩张期, or 攻坚/稳态期.
- **Primary bottleneck**: page quality, indexation/crawlability, authority/backlinks, keyword selection, CTR/title-meta, or user-intent mismatch.
- **Next actions**: give the smallest set of actions that can change the next GSC signal.

If data is missing, ask for the smallest useful dataset: site age, target keyword/page, GSC last 7/28 days clicks/impressions/CTR/average position, top queries, top pages, indexed-page status, and backlink/referring-domain state.

## Core Mental Models

### Three Engines

- **精品页 / On-page**: gives Google something worth ranking. Check intent match, title, meta description, H1/H2 structure, useful content or tool functionality, internal links, indexability, and whether the page truly solves the query.
- **外链 / 权重**: lets the page compete. Early sites need healthy referring-domain breadth more than one isolated high-authority link.
- **用户行为**: decides whether rankings can hold. Users must click, stay, solve the task, and avoid immediately returning to the SERP.

Avoid advice that optimizes only one engine while ignoring the others.

### Indexing Is Not Ranking

Being indexed is only the entry ticket. A new page ranking around position 50-80 may produce almost no impressions because few users reach that far into SERP pages. Use `site:domain.com` or GSC URL Inspection to check indexing, then use GSC performance data to evaluate ranking and coverage.

### New-Site Testing Window

For a new site, the first 0-14 days can show scattered impressions or clicks because Google may test new pages with a small audience. Treat this as an opportunity window, not stable proof of SEO strength. If data drops after this period, do not call it a penalty unless other evidence supports that.

### Coverage Rate

Tool search volume is not the same as available impressions. Google may only show a new or low-authority site to a small subset of searchers. Rising impressions with a slightly worse average position can be a good sign because the site is being shown to a wider audience.

## Diagnosis Workflow

### 1. Classify the Keyword

Decide whether the target is a new/trending query or an old established query.

- **New/trending query**: prioritize speed, fast page launch, and tight intent match. New terms often have low `intitle` competition before tools report reliable volume.
- **Old established query**: expect months of authority-building. Do not judge progress by the first two weeks.
- **Long-tail query**: preferred starting point for new sites. It can create the first stable GSC signals and later strengthen broader terms.
- **Big head term**: usually defer until the site has multiple long-tail wins and authority.

Use KGR when choosing terms:

```text
KGR = Google intitle result count / monthly search volume
EKGR = intitle result count * (1 + KD / 100) / monthly search volume
```

- `KGR < 0.25`: new-site opportunity.
- `0.25 <= KGR <= 1.0`: medium; try after early traction or strong relevance.
- `KGR > 1.0`: defer for new sites unless business value is unusually high.

Do not dismiss "zero-volume" keywords if the query is business-relevant and `intitle` competition is low.

### 2. Identify the SEO Stage

Use GSC signals, not a calendar deadline.

- **起步期**: near-zero data, scattered new-site test impressions, volatile average position. Focus on one excellent page, sitemap/GSC/GA4, indexability, internal links, and low-KGR long-tail pages.
- **验证期**: stable long-tail impressions, a few first-page appearances, early clicks. Expand from actual GSC queries into adjacent terms and improve titles/meta for low CTR.
- **扩张期**: multiple long-tail terms in top 10, impressions rising, clicks growing, authority improving. Continue long-tail pages and begin related medium-difficulty terms.
- **攻坚 / 稳态期**: medium terms rank, stable backlinks and clicks, plateau risk. Add new content, new keyword clusters, new countries/languages, and stronger backlinks before chasing big terms.

When unsure, choose the earlier stage. Earlier-stage actions are usually safer and higher ROI.

### 3. Read GSC Correctly

Always evaluate the four GSC metrics together:

- **Clicks**: real visits from search.
- **Impressions**: SERP appearances, including cases where users did not click.
- **CTR**: clicks divided by impressions.
- **Average position**: weighted by impressions, not a simple average.

Useful interpretations:

- Average position worsens while impressions and clicks rise: usually coverage expansion, often good.
- Average position improves while impressions and clicks fall: may mean Google is showing the page to fewer people.
- High average position with low impressions: often low coverage, not necessarily a bad page.
- Impressions high with CTR low: title/meta or intent mismatch opportunity.
- Position 11-15 with meaningful impressions: high-ROI target for content, internal links, and selective backlinks.
- Position 20+: usually lower ROI until authority improves.

For exact tables, use [diagnosis-tables.md](references/diagnosis-tables.md).

### 4. Slice GSC by the Right Dimension

Use each dimension to answer one question:

- **Queries**: which keywords actually bring exposure, clicks, or underperforming CTR?
- **Pages**: which pages are cash cows, and which pages are under-matched to their queries?
- **Countries**: does traffic geography match the business target? If not, adjust language, localization, or targeting.
- **Devices**: does mobile underperform desktop? If yes, inspect speed, layout, tap targets, and above-the-fold clarity.
- **Dates**: is there a real trend, sudden drop, or isolated fluctuation?

Prefer paired filters such as "United States + mobile + last 28 days" when a broad average hides the issue.

### 5. Prioritize Actions

Use this priority order unless the user's situation clearly points elsewhere:

1. **Can Google crawl and index the page?** Check robots.txt, sitemap, canonical, noindex, URL Inspection, and `site:` checks.
2. **Does the page deserve the query?** Match intent, improve the tool/content, make the result useful immediately, and add internal links from related pages.
3. **Is the keyword realistic for this stage?** Prefer KGR < 0.25 and adjacent terms found in GSC.
4. **Can CTR improve?** Rewrite title/meta for high-impression, low-CTR queries and test for at least a week.
5. **Does authority need work?** Build healthy referring domains through guest posts, relevant directories, resource/listicle placements, link exchanges, launches, and community posts.

For new sites in stages 1-2, spend roughly 90% of SEO effort on long-tail精品页 and 10% on brand/foundation. Do not split attention across big head terms too early.

## Backlink Rules

Early backlink strategy should prefer breadth across healthy referring domains, not a single prestigious link.

Good sources:

- Guest posts on real, relevant sites.
- AI/tool directories when the product fits.
- Resource pages and listicles with real traffic and healthy link profiles.
- Link exchanges with relevant sites at a similar level.
- Product Hunt, Reddit, IndieHackers, Hacker News, and GitHub when there is a real product or story worth sharing.

Hard no:

- PBNs, link farms, spam domains, bulk comment links, forum signature links, and "$5 for 1000 backlinks" offers.
- Any domain Ahrefs marks as spam or whose link profile is dominated by low-quality links.

Before buying or pursuing a link, check whether the target domain has healthy "Best Links" and topical relevance. If unavailable, state the uncertainty and avoid strong claims.

## Website-Building Checklist

When advising during implementation, ensure these basics are included:

- Every important page has a unique title, meta description, H1, canonical, and indexable URL.
- `robots.txt` does not block important pages.
- `sitemap.xml` exists and contains canonical indexable URLs.
- Homepage can reach important pages within two clicks.
- Related pages link to each other with descriptive anchors.
- First useful page or tool is strong before launch; do not rush weak pages just to publish more URLs.
- GSC and GA4 are installed before or immediately after launch.
- The page provides a clear answer or working tool above the fold, especially on mobile.

## Output Style

Keep recommendations concrete and staged:

- **Now**: one to three fixes that unblock crawling, indexing, quality, or CTR.
- **This week**: one content or backlink action that can change GSC signals.
- **Watch**: the exact GSC metric and time window to evaluate next.

Do not overpromise rankings or traffic. Present the new-site testing window and middle-stage boosts as observed SEO patterns, not guaranteed Google commitments.
