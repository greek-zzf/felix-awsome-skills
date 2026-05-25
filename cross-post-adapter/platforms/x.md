# Platform: X (Twitter)

## Hard Constraints

| Item | Value |
|------|-------|
| Single tweet length | 280 chars (free) / 25,000 chars (Premium) |
| Thread tweet length | 280 chars per tweet, can chain unlimited |
| Image limit | 4 per tweet |
| Video limit | 2:20 free / 60 min Premium |
| Hashtag rec | 0-2 (more looks spammy) |

Default to **free-tier 280** unless the user mentions they have Premium. Even with Premium, long tweets perform worse than threads in most niches.

## Voice & Tone

- **Confident, opinionated, punchy.** X rewards strong takes — hedged language ("I think maybe", "it could be argued") gets ignored.
- **First-person preferred** ("I tried X" > "One can try X").
- **Specific over abstract.** Numbers, names, exact details outperform generalities.
- **OK to be vulnerable or contrarian** — both drive engagement.
- **Conversational, not formal.** Lowercase opening is fine. Fragments are fine. Em-dashes are fine.

## Hook Patterns (first 1-2 lines are everything — feed cutoff)

The first tweet must earn the click/expand. Strong opener types:

1. **Number + contrast**: `"Tried it for 3 days. Got the same result 1 hour does."`
2. **Counterintuitive claim**: `"Stop optimizing your landing page. The problem is upstream."`
3. **Specific story start**: `"Last Tuesday a customer asked me a question I couldn't answer."`
4. **Single-line punch**: `"You don't have a marketing problem. You have a positioning problem."`
5. **List teaser**: `"5 things I learned shipping a product to 100k users:"`
6. **Question that reframes**: `"Why is everyone building AI agents but no one talking about evals?"`

## Structure Patterns

### Single tweet
- Use when: one clean insight, one zinger, or a reaction
- Length: 100-240 chars ideal (leaves room for quote tweets)
- No filler. Cut every word that doesn't add.

### Thread (3-10 tweets)
- Use when: a story, a how-to, a multi-point argument
- Tweet 1: HOOK ONLY — must work standalone
- Tweets 2-N: one idea per tweet, no run-on
- Last tweet: either CTA ("follow for more", "subscribe to newsletter") or reflection — never end on a weak note
- Number them ONLY if explicit ordering matters (1/, 2/, ...) — otherwise unnumbered reads better

### Quote tweet
- The quoted post does the heavy lifting; your text adds the personal angle ("亲测有效", "this is wrong because...")
- Best when: validating, disagreeing, or adding a specific data point

## Metadata Output (required for every X version)

- **结构**: single / thread (N tweets)
- **配图建议**: describe what would work (screenshot, chart, meme, photo) — even if user doesn't have one ready, suggest what would 2x engagement
- **Hashtags**: 0-2 max, only if they genuinely add discoverability
- **发布时机**: based on user's audience timezone — default morning ET for tech, evening for consumer
- **备注**: anything special (e.g., "这条建议@原作者", "用回复链而不是 thread")

## Anti-Patterns (do not do)

- **Don't use exclamation points.** They scream "low effort". One per thread max.
- **Don't load with hashtags.** `#growth #marketing #startup` reads as bot.
- **Don't use corporate "we"** unless writing from a company account.
- **Don't end with "thoughts?"** It's a tell that the post has no actual stance.
- **Don't write threads that should be one tweet** — if you can compress to 280, do it.
- **Don't use emoji as bullet points** (✅ ❌ 🔥) — looks LinkedIn-y.
- **Don't promise without delivering.** "Mind blown" / "Changed my life" hooks need to be earned.

## Carry the User's Voice

X is the platform where the user's voice matters MOST. Generic "Twitter advice" all sounds the same. Before generating:
- Check `samples/personal/x/` — if examples exist, mimic the user's sentence rhythm, punctuation habits, and recurring phrases
- If the user tends to use lowercase opens, keep it. If they use em-dashes, keep them.

## Accumulated Viral Patterns

<!-- This section is updated by the iterate flow. Each pattern below is derived from samples in `samples/viral/x/` -->

_No patterns accumulated yet. Add viral samples via the iterate flow to populate this section._

Template for additions:

```
### Pattern: <short name>
- **Description**: <what this pattern is>
- **When to use**: <conditions>
- **Example structure**: <abstract template>
- **Evidence**: [samples/viral/x/YYYY-MM-DD-slug.md]
```
