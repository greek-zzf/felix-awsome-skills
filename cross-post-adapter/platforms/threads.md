# Platform: Threads

## Hard Constraints

| Item | Value |
|------|-------|
| Post length | 500 chars |
| Image limit | 10 per post |
| Video limit | 5 min |
| Hashtag rec | 1-3 (less suppressed than IG, more than X) |
| Link behavior | Links suppressed less than IG, but still — put links in replies or bio |

## Voice & Tone

- **More casual than X.** Threads attracts a slower, more "thoughtful internet" crowd.
- **Less hot-take, more share-and-discuss.** Polarizing content does worse than on X.
- **Conversational, almost diary-like.** First-person experiences resonate.
- **Lower irony density** than X. Earnestness works.
- **Mid-paragraph asides are OK** — Threads allows more "stream of consciousness".

## Hook Patterns

Threads doesn't have the same brutal feed cutoff as X — the algorithm shows ~3 lines before truncation. So the hook can breathe a bit more:

1. **Observation + small reveal**: `"Noticed something weird while shipping today. Every time I add a feature flag, the team takes 2x longer to merge."`
2. **Honest confession**: `"I've been pretending I understand RAG for 6 months. Finally sat down to read the original paper. Here's what I missed."`
3. **Soft contrarian**: `"Maybe hot take but: most 'productivity tools' just move the bottleneck elsewhere."`
4. **Story with sensory detail**: `"There's a coffee shop near my office where the WiFi is so bad that I get more deep work done there than anywhere else."`

## Structure Patterns

### Standalone post (most common)
- One coherent thought
- 200-450 chars ideal — uses Threads' extra room compared to X
- Can wander a bit, end with a question or open thought

### Mini-thread (2-4 posts)
- Use sparingly — Threads users don't expand threads as aggressively as X users
- Each post stands alone better than X thread tweets
- Don't number them (very un-Threads)

### Reply chains
- Threads' reply UX is better than X's — engaging in replies under your own post extends visibility
- Plan to write 1-2 follow-up replies under your own post

## Metadata Output (required for every Threads version)

- **结构**: standalone / mini-thread (N posts)
- **配图建议**: not required but helpful — Threads tolerates text-only posts better than IG
- **Hashtags**: 1-3 if relevant
- **发布时机**: avoid clashing with X post of similar content (stagger by 2-4 hours)
- **备注**: if there's an X version of the same content, note whether to cross-link in replies

## Anti-Patterns (do not do)

- **Don't just copy-paste the X version.** Threads users notice. Adjust tone toward warmer/more reflective.
- **Don't write Threads like LinkedIn.** ("I have a controversial opinion. Here are 5 things..." with line breaks between each line). It's clear it was written for engagement-farming.
- **Don't use the same hashtags as Instagram.** Threads' tag ecosystem is different.
- **Don't be too short.** 50-character posts feel like wasted Threads bandwidth. Use the extra room.
- **Don't start with "Hot take:" or "Unpopular opinion:"** — Threads punishes performative confrontation more than X does.

## Carry the User's Voice

Threads is where the user's "honest voice" works best — less polished than LinkedIn, more reflective than X. If `samples/personal/threads/` exists, prioritize matching the user's natural pacing.

If only `samples/personal/x/` exists (no Threads samples yet), use X samples as voice reference but **slow the pace down** — Threads sentences run longer, paragraphs less choppy.

## Accumulated Viral Patterns

<!-- Updated by iterate flow. -->

_No patterns accumulated yet. Add viral samples via the iterate flow to populate this section._

Template for additions:

```
### Pattern: <short name>
- **Description**: <what this pattern is>
- **When to use**: <conditions>
- **Example structure**: <abstract template>
- **Evidence**: [samples/viral/threads/YYYY-MM-DD-slug.md]
```
