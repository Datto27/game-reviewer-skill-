# Game Review Report Template

Use this exact structure (omitting only sections that genuinely do not apply, such as the Story-vs-Build table during a pure animation review). Keep prose crisp, concrete, and evidence-backed—no fluff, no hedging.

---

```markdown
# Critical Review — <Target Name>

**Mode:** Quick Critical Audit | Full Deep Review  
**Scope:** <Scene(s), scripts, docs, and/or screenshots inspected>

## Verdict & Scores

| Pillar | Score (/10) | Brutally Honest Read |
| :--- | :---: | :--- |
| **Look & Craft** | X.X | <1-line sharpest truth> |
| **Play & Puzzles** | X.X | <1-line sharpest truth> |
| **Animation & Feel** | X.X | <1-line sharpest truth> |
| **Story, Logic & Atmosphere** | X.X | <1-line sharpest truth covering narrative + visual causality> |

> **First-Time Player Verdict:** <2 blunt sentences: Would a demanding player stay past the first minute, where does immersion break, and what keeps this below 8.5/10?>

## What Already Works (Protect These)
- <2–4 genuinely strong beats, visuals, or mechanics that fixes must not regress.>

## P0 — Immersion-Breakers, Bugs & Soft-Locks
| # | Issue | Location / Evidence | Player Impact | Recommended Fix (or Cut) |
| :-: | :--- | :--- | :--- | :--- |
| 1 | <Short title> | `[file](file:///...)` / `x=...` / screenshot | <What breaks for the player> | <Concrete fix or cut> |

*(If none verified, write: "None verified in this pass.")*

## P1 — Pacing, Design, Animation & Story Gaps
| # | Issue | Location / Evidence | Player Impact | Recommended Fix (or Cut) |
| :-: | :--- | :--- | :--- | :--- |
| 1 | <Short title> | `[file](file:///...)` / `x=...` | <Why it weakens craft or clarity> | <Concrete fix or cut> |

## P2 — Polish & Detail Pass
- **<Item>** (`location`): <Brief actionable refinement.>

## Story, World-Logic & Visual Causality Gaps *(for chapters / scenes)*
| Area / Element (`location`) | Intended Logic / Story (`STORY_NEW.md` / in-world physics) | What the Build Actually Shows | Gap / Fix (or Cut) |
| :--- | :--- | :--- | :--- |
| <Beat, shadow, prop, or biome detail> | <Expected narrative beat or physical cause-and-effect> | <Implemented / Partial / Missing / Contradicts Logic> | <Concrete alignment, visual rework, or cut> |

## Recommended Fix Order (Highest Impact First)
1. **<Step 1>** — <Why fix/cut this first>
2. **<Step 2>** — <...>
3. **<Step 3>** — <...>

## Evidence & Pruned False Positives
- **Audited:** <Commands run, scripts/docs read, frames inspected (note any uninspected areas explicitly, e.g., audio muted during headless run).>
- **Pruned False Positives:** <1–3 candidate flags investigated and dropped, with brief reason.>
```
