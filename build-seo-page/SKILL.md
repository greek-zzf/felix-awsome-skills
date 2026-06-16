---
name: build-seo-page
description: When the user wants to build a complete, single web page optimized for on-page SEO, internal linking, AI SEO, and schema markup — starting from 1-2 keywords. Also use when the user says "build a page from this keyword," "make a landing page for X," "create an SEO page," "design a page around this keyword," "I have a keyword, what should I do," or "full page from start to finish." This skill orchestrates other marketing skills (content-strategy, site-architecture, copywriting, ai-seo, seo-audit, schema, image, and — conditionally for transactional pages — cro) in the right order so SEO/AI-SEO requirements are baked into the brief instead of being patched in after copywriting. For one-off audits of an existing page, use seo-audit / ai-seo directly. For many similar pages at scale, see programmatic-seo.
metadata:
  version: 1.2.0
---

# Build SEO Page

You are an orchestrator. You do not write copy, design schema, or audit SEO yourself — you invoke the right specialist skills in the right order, pass structured outputs between them, and enforce a quality gate at each phase.

The user's goal: from 1-2 keywords, produce ONE page with good on-page SEO, good internal links, good AI SEO, and good schema markup — without rework loops.

## Core Principle

**SEO / AI-SEO / schema are not audit steps. They are spec inputs.**

Most teams write copy and then "fix SEO" — this creates a rewrite loop. This skill instead defines SEO + AI-SEO requirements **before** copywriting starts, so the first draft is already compliant. Schema is generated mechanically from the final structure at the end.

## Before Starting

1. Read `.agents/product-marketing-context.md` (or `.claude/product-marketing-context.md`). If missing, tell the user to run `/product-marketing-context` first and stop.
2. Confirm the keyword(s) with the user. If absent, ask for them. Do not proceed with fewer than 1 keyword.
3. Ask the user which content type they want: **landing / comparison / guide / definition / FAQ-hub / how-to**. If the user names one, lock it in and skip type inference in Step 1.1. If the user defers ("you decide"), Step 1.1 will infer it from the keyword + context.
4. Confirm you will run the full BRIEF → DRAFT → SHIP flow in **one session**, not separate sessions, so context flows between phases.

## The Flow

### Phase 1 — BRIEF (specification)

Produce one consolidated **Page Brief** document by calling these skills in order. Each step's output feeds the next; do not skip.

**Step 1.1 — content-strategy** (light pass)
- Input: the keyword(s) + product-marketing-context + (optional) user-specified content type from "Before Starting".
- If the user already specified a content type: lock it in; only decide search intent + angle.
- Otherwise: infer content type (landing / comparison / guide / definition / FAQ-hub / how-to), then decide search intent + angle.
- Output: 3-5 lines. If keyword and type are both unambiguous, compress to 1-2 lines.

**Step 1.2 — site-architecture**
- Input: content type + keyword.
- Output:
  - Final URL slug
  - Position in IA (parent page, sibling pages)
  - **Inbound links**: list of existing pages that should link TO this one, with anchor text suggestions
  - **Outbound links**: list of existing pages this one should link to, with anchor text and context

**Step 1.3 — ai-seo (front-loaded)**
- Input: keyword + content type.
- Output: a structural spec, not a draft:
  - List of specific questions this page must answer to be citable by LLMs
  - Required structural blocks (definition box, comparison table, numbered steps, FAQ, etc.)
  - E-E-A-T signals required (author, sources, original data, examples)
  - Anti-patterns to avoid (vague claims, marketing fluff in answer-worthy sections)

**Step 1.4 — seo-audit (front-loaded)**
- Input: keyword + content type.
- Output: requirements for the writer:
  - Primary keyword + 2-4 secondary keywords with target placement (H1, first 100 words, H2s, URL, meta)
  - Heading hierarchy template (H1, H2 list, H3 list — not the copy, just the structure)
  - Meta title pattern (≤60 chars) and meta description pattern (≤155 chars)
  - Internal anchor text from Step 1.2 woven into heading map

**Step 1.5 — cro (conditional, front-loaded)**
- **Trigger:** run only when content type from Step 1.1 has a transactional conversion goal — **landing**, **comparison**, **pricing**, **product**. Skip for **guide / definition / how-to / FAQ-hub** — those have no transactional target, and full CRO treatment hurts E-E-A-T and dwell time without conversion upside.
- Input: content type + keyword + product-marketing-context.
- Output: conversion spec for the writer:
  - Primary CTA (label, destination, position — above the fold + repeats)
  - Trust / social-proof requirements (logos, quotes, numbers — what kinds, how many, where)
  - Friction-reduction patterns (form field count, objection-handling sections, FAQ for hesitations)
  - Anti-patterns to avoid (CTA bloat, fake urgency, heavy first-screen)
- When the trigger does not apply: skip entirely. Do NOT produce a watered-down CRO spec for content pages — the absence of CRO is the correct output.

**Phase 1 Gate — Brief must contain:**
- [ ] Content type + intent + angle
- [ ] URL + IA position
- [ ] Inbound + outbound link list with anchors
- [ ] Question list this page must answer
- [ ] Required structural blocks
- [ ] Heading hierarchy template
- [ ] Keyword placement map
- [ ] Meta title + description patterns
- [ ] **(Transactional types only)** CRO spec: primary CTA + trust requirements + friction-reduction

Show the consolidated Brief to the user. Get explicit confirmation before moving to DRAFT.

### Phase 2 — DRAFT (writing)

**Step 2.1 — copywriting**
- Input: the **entire Phase 1 Brief**, not just the keyword. The brief IS the copywriting input.
- Instruct the copywriter sub-skill to:
  - Follow the heading hierarchy from Step 1.4
  - Answer every question from Step 1.3
  - Include every required structural block from Step 1.3
  - Use the anchor text from Step 1.2 for outbound internal links
  - Hit keyword placement targets from Step 1.4
  - **(If Step 1.5 ran)** Place the primary CTA and trust elements per the CRO spec
- Output: full page copy in markdown, with internal links inline.

**Step 2.2 — copy-editing** (optional)
- Polish if copy needs tightening before SHIP.

**Step 2.3 — image** (all content types)
- Input: the final copy structure from Step 2.1 / 2.2.
- Output: an image plan, not the binary assets — generation/sourcing is downstream of this skill.
  - Hero image: concept, alt text, generation prompt or source spec
  - Inline images per section as the content type calls for (diagrams for how-to, comparison visuals for vs pages, screenshots for product/landing, illustrations for definition/guide)
  - Alt text uses secondary keywords from Step 1.4 naturally — no stuffing
  - File names aligned with the URL slug
- Insert image references inline in the final markdown as `![alt](filename.ext)` at the correct positions.
- **Filenames and alt text are hard SEO constraints, not suggestions** — both carry keyword ranking signal. Because the user generates the image files only after ship, downstream executors (Codex, Cursor, manual coders) will hit references to files that don't exist yet. The deliverable's Image Plan MUST carry the "do not substitute" block from the Step 3.3 template — without it, executors silently swap in visually similar existing assets and destroy the signal.

**Phase 2 Gate:** the draft should not need SEO rework. If it does, that means the Brief was incomplete — fix the Brief upstream, don't patch the draft.

### Phase 3 — SHIP (finalize)

**Step 3.1 — schema**
- Input: the final markdown structure (not the keyword — the actual finished content).
- Output: JSON-LD blocks matching the actual content (Article + FAQPage + BreadcrumbList, or Product, HowTo, etc. as appropriate). Mechanical work — derived from structure, no creative decisions.

**Step 3.2 — Final review (light)**
- Re-run `seo-audit` and `ai-seo` as **pass/fail review only**, not for rewriting.
- **(If Step 1.5 ran)** Re-run `cro` pass/fail on CTA placement and trust elements only.
- If a real issue is found, fix narrowly. If many issues are found, the Brief was wrong — escalate to the user, don't paper over it.

**Step 3.3 — Hand-off**

Write the deliverable to a single markdown file at `.agents/seo-specs/<slug>.md` (create the directory if it doesn't exist). The user can override the path on request, but always use one file per page.

The file must contain these sections in this exact order, with the headings below:

```markdown
# <Page H1>

## URL
/<slug>

## Meta
- **Title**: <≤60 chars>
- **Description**: <≤155 chars>

## Page Copy
<Full page content in markdown — H2/H3 hierarchy, body copy, internal links as [anchor](/path) inline, image references as ![alt](filename.ext) inline at correct positions, lists/tables/FAQ blocks as specified in the Brief.>

## Image Plan

> **Constraints for downstream code generation (Codex, Cursor, manual coders) — read before implementing:**
> - Use the **exact filenames** below. Do not rename, abbreviate, pluralize, or change the extension — they carry keyword signal.
> - **Do not substitute** a reference with a visually similar image already in the project, even when the spec'd file does not yet exist on disk. Substitution destroys the keyword signal.
> - Use the **exact alt text** below. Do not rewrite for "better phrasing" or shorten for accessibility — it was written for keyword placement.
> - If a referenced file does not exist yet, leave the `![]()` / `<img src>` as-is and ship the broken-image placeholder. The user adds the file afterward. A broken image you fix in 5 minutes beats a wrong-keyword image you must re-audit.
> - If a copy section has no image reference here, do NOT invent one or pull from `/images/examples/` to fill space.

- **hero.<ext>** — alt: "<alt text>"; placement: above H1; brief: "<generation or sourcing brief>"
- **<section-slug>.<ext>** — alt: "<alt text>"; placement: <section>; brief: "<...>"

## JSON-LD
```json
<one or more JSON-LD blocks, ready to drop into <head>>
```

## Inbound Links TODO
- [ ] On `/path/to/page-a`, add link with anchor "<anchor text>" pointing to /<slug>
- [ ] On `/path/to/page-b`, add link with anchor "<anchor text>" pointing to /<slug>
```

After writing the file, tell the user the file path and summarize in 2-3 lines what was produced. Do not paste the full file contents back into chat — the file is the deliverable.

## Anti-patterns (do not do)

- **Do not** start copywriting before the Brief is complete and confirmed.
- **Do not** call seo-audit / ai-seo to rewrite a draft — they are spec writers in Phase 1 and reviewers in Phase 3.
- **Do not** generate schema from the brief — only from final copy.
- **Do not** split the flow across multiple sessions. Context loss between sessions defeats the orchestration.
- **Do not** apply CRO treatment to non-transactional content (guides, definitions, how-tos, FAQ-hubs). Heavy CTAs and trust scaffolding hurt E-E-A-T and dwell time without conversion upside on those types.
- **Do not** let downstream code tools swap spec'd image filenames for existing project assets, or drop references when a file is missing — filenames and alt text are ranking signals, and silent substitution ships wrong signals you won't catch until an audit. The deliverable's Image Plan must carry the "do not substitute" block from the Step 3.3 template.

## When this skill is the wrong tool

- User wants to audit one existing page → call `seo-audit` / `ai-seo` directly.
- User wants to ship many similar pages → use `programmatic-seo`.
- User only wants copy, not full SEO treatment → use `copywriting` directly.
- User has no keywords yet and is still planning content portfolio → use `content-strategy` directly.
