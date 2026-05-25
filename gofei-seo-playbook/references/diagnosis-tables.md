# Gofei SEO Diagnosis Tables

Use this reference when a task involves GSC interpretation, keyword prioritization, backlink planning, or deciding the next SEO action for a new website.

## Keyword Selection

| Signal | Interpretation | Action |
| --- | --- | --- |
| `KGR < 0.25` | Strong new-site opportunity | Prioritize if relevant and page can be excellent |
| `KGR 0.25-1.0` | Medium difficulty | Try after some long-tail traction or strong topical relevance |
| `KGR > 1.0` | Crowded SERP | Defer for new sites |
| Tool volume is `0`, `intitle` is low, business relevance is high | Possible new keyword gap | Do not reject solely because tools show zero volume |
| SERP top 10 has weak/thin pages | Competitors may be beatable | Create a better page or tool with stronger intent match |
| SERP top 10 is dominated by old strong domains | Authority gap | Start with adjacent long-tail terms |

Formulas:

```text
KGR = Google intitle result count / monthly search volume
EKGR = intitle result count * (1 + KD / 100) / monthly search volume
```

## SEO Stages

| Stage | GSC / authority signals | Main job | Avoid |
| --- | --- | --- | --- |
| 起步期 | Near-zero data, scattered 0-14 day test impressions, volatile rank | Build one excellent page, submit sitemap, request indexing, fix crawlability, choose KGR < 0.25 long tails | Judging the site from first-week data |
| 验证期 | Stable long-tail impressions, a few first-page tests, early clicks | Expand from actual GSC queries into adjacent terms; improve title/meta; add internal links | Jumping to big head terms |
| 扩张期 | Multiple long tails in top 10, impressions rising, clicks growing, DR roughly 10+ if measured | Continue long tails and test related medium terms | Treating worse average position as failure when clicks rise |
| 攻坚 / 稳态期 | Medium terms rank, clicks stable, authority/backlinks established, plateau possible | Add new clusters, countries/languages, stronger links, or selective big terms | Trying to squeeze growth only from old pages |

## GSC Metric Combos

| Pattern | Likely meaning | Action |
| --- | --- | --- |
| Impressions up, clicks up, average position slightly worse | Coverage expanded; often good | Continue; optimize CTR and pages ranking 11-15 |
| Average position better, impressions down, clicks down | Google may be showing the page to fewer people | Check content quality, intent match, indexation, and recent changes |
| Impressions high, CTR low | SERP snippet or intent mismatch | Rewrite title/meta; compare SERP intent; test for 7-14 days |
| Average position 1-5, impressions low | Low coverage or low-volume query | Keep monitoring; expand adjacent queries |
| Average position 11-15, impressions meaningful | Highest ROI ranking zone | Add content depth, internal links, and selective backlinks |
| Average position 20+ | Low immediate return | Usually deprioritize until authority grows |
| Sudden impressions drop for 3+ days | Possible technical issue, algorithm update, or quality problem | Check GSC coverage, security/manual actions, robots/noindex/canonicals, uptime, and recent deploys |
| All metrics flat for 2+ months | Plateau | Add new content, new keyword clusters, new links, or new markets |

## CTR Benchmarks by Ranking

These are rough directional averages, not promises.

| Rank | Typical CTR |
| --- | --- |
| 1 | ~30% |
| 2 | ~15% |
| 3 | ~10% |
| 4 | ~7% |
| 5 | ~5% |
| 6-10 | ~2-3% |
| 11-20 | ~1% |
| 21+ | <0.5% |

The practical threshold is top 10. Position 9 vs 12 can matter more than position 30 vs 50.

## GSC Slices

| Dimension | Question | Common action |
| --- | --- | --- |
| Query | Which terms actually drive exposure, clicks, or low CTR? | Create adjacent pages or rewrite title/meta |
| Page | Which URLs are cash cows or underperformers? | Add internal links from winners; improve mismatched pages |
| Country | Does traffic match business target? | Localize or adjust content/language |
| Device | Is mobile or desktop underperforming? | Fix mobile layout, speed, tap targets, and above-fold clarity |
| Date | Is the site improving, dropping, or plateauing? | Investigate anomalies; plan new content/link pushes |

## Backlink Quality

| Source | Use when | Caution |
| --- | --- | --- |
| Guest post | Need controllable early referring domains | Check topical relevance and link quality before buying |
| AI/tool directories | Product is an AI/tool site and directory is real | Paid acceleration can be fine; avoid spam directories |
| Resource/listicle placement | Page naturally fits a recommendation list | Many charge; evaluate value and link profile |
| Link exchange | Similar niche and site quality | Avoid irrelevant exchange networks |
| Product Hunt/community post | There is a real launch/story/tool | Unreliable; treat as optional upside |
| GitHub open source | A useful repo can earn attention | Requires real utility; do not create a thin repo just for a link |

Never recommend PBNs, spam domains, bulk comments, forum signature spam, or cheap bulk-link packages.
