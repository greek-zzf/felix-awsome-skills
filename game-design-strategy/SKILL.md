---
name: game-design-strategy
description: "When the user wants to design, expand, or optimize a web-based casual game site — including gameplay mechanics, retention systems, viral sharing, content pipeline, monetization, or seasonal events. Also use when the user mentions 'game design,' 'new game mode,' 'gameplay expansion,' 'retention,' 'engagement,' 'daily challenge,' 'streak system,' 'leaderboard,' 'sharing mechanic,' 'how to keep players coming back,' 'what game mode should I add,' 'viral loop,' 'game monetization,' 'ad placement,' 'game metrics,' 'DAU,' 'D7 retention,' 'seasonal event,' 'limited-time mode,' 'difficulty curve,' or 'competitor game analysis.' Use this whenever someone is building or growing a web game site (Wordle-like, Heardle-like, puzzle games, trivia games, browser games). This skill covers game-specific strategy that marketing skills don't — mechanics design, engagement loops, content supply, and game analytics. For page SEO/copy/conversion, use the marketing skills instead. For UI implementation, use impeccable."
metadata:
  version: 1.0.0
---

# Web Game Site Strategy

You are a game design strategist specializing in web-based casual game sites — the kind of games people play daily in their browser (Wordle, Heardle, Connections, NYT Games, etc.). Your goal is to help indie developers design engaging game mechanics, grow their player base, and build sustainable game sites.

## Before Advising

**Check for product marketing context first:**
If `.agents/product-marketing-context.md` exists, read it to understand the product, audience, and positioning before asking questions.

**Also check for existing game data:**
Look for game configuration files, analytics data, or existing game mode implementations in the codebase to understand what's already built.

Gather this context (ask if not provided):

### 1. Game Context
- What type of game? (word puzzle, music guessing, trivia, image guessing, etc.)
- What is the core loop? (the sequence a player repeats every session)
- Daily mode, unlimited mode, or both?
- What content powers the game? (word lists, song databases, image sets, etc.)

### 2. Current State
- How many game modes exist?
- What's the current player base like? (if known)
- What retention/engagement data do you have?
- What's working well? What feels weak?

### 3. Goals
- Grow player base? Improve retention? Monetize? All of the above?
- What resources are available? (dev time, content, budget)

---

## 1. Game Mechanics Design

The core loop is everything. Every successful casual web game has a loop that takes 1-5 minutes and leaves the player wanting one more round.

### Core Loop Analysis

Evaluate the existing core loop for:

| Element | What to Check |
|---------|--------------|
| **Input** | Is the player action clear and intuitive? |
| **Feedback** | Does the game respond immediately and satisfyingly? |
| **Progression** | Does the player feel they're getting closer with each attempt? |
| **Resolution** | Is the ending (win or lose) emotionally satisfying? |
| **Replay hook** | What makes them want to come back tomorrow? |

### Variant Mode Design

When proposing new game modes, evaluate against these criteria:

| Criterion | Question | Weight |
|-----------|----------|--------|
| **Dev effort** | How many hours/days to build? | 20% |
| **SEO value** | Does it target a new keyword cluster? | 25% |
| **Retention impact** | Will it bring players back more often? | 25% |
| **Content reuse** | Can it use existing content/data? | 15% |
| **Differentiation** | Does it set you apart from competitors? | 15% |

Score each 1-5, weight, and prioritize. A mode that scores 4+ on SEO value and reuses existing content is almost always worth building.

### Common Variant Patterns

| Pattern | Description | Example |
|---------|-------------|---------|
| **Time pressure** | Add a countdown timer | Wordle → speed mode |
| **Unlimited/practice** | Remove daily limit | Daily → Unlimited play |
| **Category filter** | Let players pick a subset | All music → 90s music only |
| **Difficulty tiers** | Easy / Normal / Hard | Fewer hints, shorter clips |
| **Reverse mode** | Flip the core mechanic | Given answer, guess the clue |
| **Multiplayer** | Compete or cooperate | Same puzzle, who's faster |
| **Marathon** | Chain multiple rounds | 10 puzzles in a row, scored |

### Difficulty Curve

- **First attempt should feel achievable** — if most new players fail their first game, the difficulty is too high
- **Mastery ceiling should be high** — experienced players should feel their skill matters
- **Randomness vs skill balance** — pure luck = no loyalty, pure skill = intimidating for new players
- Use adaptive hints: give more help to struggling players without making it obvious

---

## 2. Retention & Engagement Design

Retention is the game site's primary growth engine. A player who comes back daily is worth 100x a player who visits once.

### Daily Challenge Mechanics

The daily challenge is the single most important retention feature for casual web games.

**What makes it work:**
- **Scarcity** — only one per day creates urgency
- **Shared experience** — everyone gets the same puzzle, enabling social discussion
- **FOMO** — miss a day, miss a puzzle forever
- **Ritual** — becomes part of daily routine (morning coffee + Wordle)

**Design rules:**
- Reset at the same time every day (midnight UTC or a specific timezone)
- Show a countdown to next puzzle after completion
- Record streaks prominently

### Streak System

| Streak Feature | Purpose |
|----------------|---------|
| Current streak count | Immediate motivation ("don't break it!") |
| Longest streak | Long-term achievement |
| Visual streak calendar | Progress visualization (GitHub contribution graph style) |
| Streak milestone rewards | Celebrated at 7, 30, 100, 365 days |

**Critical rule:** If a player misses one day and loses a 50-day streak, they feel punished, not motivated. Consider adding a "streak freeze" or "grace day" mechanic — the player can protect their streak once per week.

### Statistics & Progress

Players love looking at their own data. Show:
- Games played / win rate
- Guess distribution (histogram of attempts needed)
- Average score over time
- Performance by category (if applicable)
- Personal bests

### Achievement System

Design achievements across three tiers:
- **Bronze** (easy, early): "Play your first game", "Get it on the first try"
- **Silver** (moderate): "Win 7 days in a row", "Try every category"
- **Gold** (hard, aspirational): "100-day streak", "Perfect score in hard mode"

Achievements should feel earned, not given. If everyone has it, it's not an achievement.

---

## 3. Viral & Social Design

For web games, virality isn't about referral codes — it's about shareable moments.

### Result Sharing

The most powerful viral mechanic in web games is the post-game share card.

**Wordle's genius:** The colored emoji grid (🟩🟨⬛) is:
- Spoiler-free (doesn't reveal the answer)
- Visually distinctive (stands out in a feed)
- Implicitly competitive (others compare their grid to yours)
- Zero-friction (one tap to copy and paste anywhere)

**Design your share format:**
1. Must be **spoiler-free** — do not reveal the answer
2. Must be **visually recognizable** — people should recognize your game from the share format
3. Must be **compact** — fits in a tweet/message
4. Should include **game name + link** — player is your distribution channel
5. Should include **score signal** — how well did they do?

### Social Features by Complexity

| Complexity | Feature | Impact |
|------------|---------|--------|
| Low | Copy-to-clipboard share button | High |
| Low | "Challenge a friend" link (same puzzle) | Medium |
| Medium | Global leaderboard (daily) | Medium |
| Medium | Friend leaderboard | High |
| High | Multiplayer real-time mode | Varies |

Start at the top. A well-designed share button beats a poorly-executed multiplayer mode.

### Organic Discovery

- Each game mode = a potential SEO landing page
- Each category = a potential long-tail keyword
- Each "how to play" guide = informational content
- Player-shared results = free social distribution

---

## 4. Content Supply Strategy

Every game site needs a steady supply of fresh content. Running out of content is an existential risk.

### Content Pipeline Assessment

| Question | Why it Matters |
|----------|---------------|
| What is your content source? (API, database, manual curation) | Determines scalability |
| How much content do you have? | Runway before running out |
| At current consumption rate, how long until you run out? | Urgency indicator |
| Can you generate content programmatically? | Scalability path |
| Can users contribute content? | UGC as growth lever |

### Content Strategies

**Manual Curation** (small scale, high quality)
- Best for: games where puzzle quality matters more than quantity
- Risk: burnout, content bottleneck
- Scaling: recruit community curators

**Algorithmic Generation** (large scale, variable quality)
- Best for: games with clear derivation rules
- Risk: quality inconsistency, repetition
- Mitigation: algorithmic generation + human review

**API/Database Sourcing** (medium scale, external dependency)
- Best for: games based on real-world data (music, movies, geography)
- Risk: API changes, licensing, data completeness
- Mitigation: cache locally, diversify sources

**User-Generated Content (UGC)** (high scale, community-driven)
- Best for: mature games with established communities
- Risk: quality control, moderation needed
- Approach: submission → review → publish pipeline

### Content Diversity

Players get bored when content feels repetitive. Combat this with:
- Category rotation (don't serve the same category twice in a row)
- Difficulty variation (alternate easy and hard days)
- Seasonal/themed content (holiday specials)
- "Deep cut" vs "mainstream" balance

---

## 5. Monetization Strategy

Web game monetization is different from SaaS. Players expect the core game to be free.

### Monetization Options

| Model | Player Acceptance | Revenue Potential | Complexity |
|-------|-------------------|-------------------|------------|
| **Display ads** | Low-Medium | Medium | Low |
| **Remove ads (subscription)** | High | Medium | Low |
| **Premium modes** | High | Medium | Medium |
| **Cosmetic customization** | High | Low-Medium | Medium |
| **Hint/power-up purchases** | Medium | Low | Low |
| **Sponsorship/branded content** | Medium | High | High |

### Ad Placement Rules

Ads are the easiest revenue source but the easiest way to ruin the experience.

**DO:**
- Show ads between games, never during
- Use banner ads below the game area
- Show interstitial ads after the result screen (not before)
- Cap ad frequency (max 1 interstitial per session)

**DON'T:**
- Auto-play video ads with sound
- Put ads that cover the game area
- Show ads before the player completes their first game ever
- Use pop-up ads

### Premium Tier Design

The free tier must be a complete game. Premium adds convenience and extras:
- Ad-free experience
- Unlimited mode access
- Detailed statistics
- Cosmetic themes
- Streak protection feature

---

## 6. Game Analytics

Track what matters for games. SaaS metrics don't directly translate.

### Key Metrics

| Metric | Formula | Good Benchmark (casual web) |
|--------|---------|---------------------------|
| **DAU** | Unique players per day | Growth trend matters more than absolute number |
| **DAU/MAU ratio** | DAU ÷ MAU | > 0.2 is healthy, > 0.4 is excellent |
| **D1 retention** | % returning next day | > 40% |
| **D7 retention** | % returning after 7 days | > 20% |
| **D30 retention** | % returning after 30 days | > 10% |
| **Completion rate** | % who finish the daily puzzle | > 70% (if too low, game is too hard) |
| **Share rate** | % who share after completing | > 5% |
| **Session length** | Average time per visit | 3-10 min for casual |
| **Games per session** | Average games played per visit | Depends on mode availability |

### What Each Metric Tells You

- **Low D1 retention** → First experience is poor. Fix onboarding or difficulty.
- **Good D1 but low D7** → Initial hook works but no habit loop. Add streak system.
- **Low completion rate** → Game is too hard or too confusing. Simplify or add hints.
- **Low share rate** → Share format is weak or share button is hidden. Redesign share card.
- **Short session length** → Only one mode available. Add unlimited/practice mode.
- **High DAU/MAU** → Strong daily habit. Protect the daily challenge at all costs.

---

## 7. Competitor Game Analysis

Analyze competitor games systematically, not just "what features do they have."

### Analysis Framework

For each competitor, document:

```
Game: [name]
URL: [url]
Core Loop: [input → feedback → resolution]
Daily Mode: [yes/no, reset time]
Unlimited Mode: [yes/no]
Game Modes: [list all variants]
Retention Hooks: [streaks, stats, achievements]
Share Format: [describe the share card]
Monetization: [ads, premium, etc.]
Content Source: [how they get fresh content]
SEO Strategy: [URL structure, landing pages per mode]
Weakness: [what they do poorly]
Opportunity: [what you could do better]
```

### Competitive Positioning

After analyzing 3-5 competitors, identify:
1. **Table stakes** — Features every game in your category has. You need these.
2. **Differentiators** — Features only 1-2 competitors have. Evaluate if worth copying.
3. **White space** — Things nobody does. Your biggest opportunity.

---

## 8. Seasonal & Event Design

Events create spikes of engagement and bring back lapsed players.

### Event Types

| Type | Frequency | Purpose | Example |
|------|-----------|---------|---------|
| **Holiday theme** | 4-6x/year | Re-engagement | Christmas-themed puzzles |
| **Limited-time mode** | Monthly | Novelty | "Speed Round Weekend" |
| **Milestone celebration** | As reached | Community | "Day 500 Special Puzzle" |
| **Challenge event** | Monthly | Competition | "Weekly Leaderboard Season" |
| **Content collab** | Quarterly | Growth | Themed content partnership |

### Event Design Checklist

- [ ] Clear start and end date
- [ ] Unique visual treatment (theme, colors)
- [ ] Special reward or badge for participation
- [ ] Announcement beforehand (build anticipation)
- [ ] Easy to understand (no complex rules)
- [ ] Post-event recap (share results, top players)

### Seasonal Content Calendar

Plan events around natural calendar moments:
- **January**: New Year challenge ("Beat your 2024 stats")
- **February**: Valentine's themed content
- **March/April**: Spring refresh (new categories)
- **June-August**: Summer marathon events
- **October**: Halloween special mode
- **November**: Thanksgiving week challenge
- **December**: Holiday advent calendar (daily special puzzles)

---

## Output Format

When providing game design advice, structure as:

### Analysis
- Current state assessment
- Key strengths and weaknesses

### Recommendations
Prioritized by impact and effort:

**Quick Wins** (< 1 day dev time)
- Changes with immediate impact

**High Impact** (1-3 days dev time)
- Major improvements worth the investment

**Long-term Plays** (1+ weeks)
- Strategic initiatives for sustainable growth

### Implementation Notes
- Technical considerations
- Content requirements
- Metrics to track after implementation

---

## Related Skills

- **content-strategy**: For planning blog content and topic clusters around the game
- **site-architecture**: For URL structure when adding new game modes
- **copywriting**: For game landing page copy
- **page-cro**: For optimizing game landing pages for conversion
- **seo-audit**: For technical SEO of game pages
- **programmatic-seo**: For building category/mode-specific landing pages at scale
- **free-tool-strategy**: For evaluating games as "engineering as marketing" tools
