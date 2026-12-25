# Game Review Report Template

Use this exact structure (omitting only optional sections that genuinely do not apply—such as the Design/World-Logic table during a pure performance or shader audit). Keep prose crisp, blunt, concrete, and evidence-backed—no fluff, no hedging.

---

```markdown
# Critical Review — <Game / Target Name>

**Mode:** Quick Critical Audit | Full Deep Review  
**Scope:** <Level(s), system(s), scripts, docs, and/or screenshots inspected>  
**Stack & Lens(es):** <Engine> · <Genre Lens(es) applied>  
**Benchmark Bar:** <Reference game(s) / target quality bar>  
**Calibration Source:** <`.agents/game-review-profile.md` | `README.md` + user calibration | Inferred assumptions: list briefly>

---

## Verdict & Scores

| Pillar | Score (/10) | Brutally Honest Read |
| :--- | :---: | :--- |
| **Look & Craft** | X.X | <1-line sharpest truth covering readability, grounding, and cohesion> |
| **Core Loop, Play & Balance** | X.X | <1-line sharpest truth covering mechanics, puzzles/combat, and pacing> |
| **Feel, Controls & UI/UX** | X.X | <1-line sharpest truth covering responsiveness, animation, feedback, and UX> |
| **World, Logic & Atmosphere** | X.X | <1-line sharpest truth covering immersion, narrative/causality, and mood> |
| **Audio & Mix** *(omit if untested)* | X.X | <1-line sharpest truth> |

> **First-Time Player Verdict:** <2 blunt sentences: Would a demanding blind player stay past the first 60 seconds, where does immersion or clarity break, and what keeps this below 8.5/10?>

---

## What Already Works (Protect These)
- <2–4 genuinely strong mechanics, visuals, beats, or UX choices that fixes must not regress.>

---

## P0 — Ship-Blockers, Immersion-Breakers & Soft-Locks
| # | Issue | Location / Evidence | Player Impact | Recommended Fix (or Cut) |
| :-: | :--- | :--- | :--- | :--- |
| 1 | <Short title> | `<file:line>` / metric / log / screenshot | <What breaks for the player> | <Concrete fix or cut> |

*(If none verified, write: "None verified in this pass.")*

---

## P1 — Craft, Pacing, Feel, Balance & Logic Gaps
| # | Issue | Location / Evidence | Player Impact | Recommended Fix (or Cut) |
| :-: | :--- | :--- | :--- | :--- |
| 1 | <Short title> | `<file:line>` / metric / screenshot | <Why it weakens craft, clarity, or retention> | <Concrete fix or cut> |

---

## P2 — Polish & Detail Pass
- **<Item>** (`<location>`): <Brief actionable refinement.>

---

## Design-Doc, World-Logic & Causality Gaps *(optional — include when GDD/README/narrative claims were audited)*
| Area / Element (`location`) | Intended Design / World Logic | What the Build Actually Shows | Gap / Fix (or Cut) |
| :--- | :--- | :--- | :--- |
| <Mechanic, beat, prop, or UI claim> | <Promised behavior or in-world cause-and-effect> | <Implemented / Partial / Missing / Contradicts> | <Concrete alignment, rework, or cut> |

---

## Recommended Fix Order (Highest Impact First)
1. **<Step 1>** — <Why fix or cut this first>
2. **<Step 2>** — <...>
3. **<Step 3>** — <...>

---

## Evidence, Coverage Gaps & Pruned False Positives
- **Audited:** <Commands run, files/docs read, screenshots/frames inspected.>
- **Not Tested / Coverage Gaps:** <Explicitly list anything unverified, e.g., audio muted during capture, gamepad input untested, late-game levels out of scope.>
- **Pruned False Positives:** <1–3 candidate flags investigated and dropped, with brief reason.>
```
