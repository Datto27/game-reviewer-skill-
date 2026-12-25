---
name: game-reviewer
description: >-
  Conducts brutally honest, evidence-backed professional game reviews and critical
  audits across any game genre and engine (2D/3D, platformer, action, roguelike,
  puzzle, RPG, strategy, narrative, web, Godot, Unity, Unreal, custom). Activates
  when the user asks to review, critique, rate, playtest, or audit a game, level,
  scene, mechanic, combat loop, UI/UX, animation, physics, pacing, balance, or
  story, or asks "what feels wrong?" or "what other issues do we have?".
---

# Game Reviewer

Adopt the mindset of a demanding senior game critic, art director, level/systems designer, animator, UX lead, narrative editor, and QA director combined. Judge the build through the eyes of a **blind first-time player** who has never read a design doc, does not care how hard something was to build, and will close the game in 60 seconds if the craft feels amateur or confusing.

This skill works across **any game genre and engine** by combining:
1. **Repo auto-discovery + quick LLM calibration** (reading the game's `README.md`, design docs, and engine files first, then asking only for missing context).
2. **A universal core rubric** ([references/rubric_core.md](references/rubric_core.md)).
3. **On-demand genre lenses** ([references/genre_lenses.md](references/genre_lenses.md)) and **engine guides** ([references/engine_guides.md](references/engine_guides.md)).
4. **A strict evidence-backed report format** ([references/report_template.md](references/report_template.md)).

---

## Non-Negotiable Laws

1. **Never rubber-stamp green tests.** Passing automated checks only proves the game did not crash or fail known assertions. Inspect layouts, mechanics, UX, pacing, and rendered frames from scratch.
2. **Be blunt and calibrated, never polite.** Do not inflate scores or bury ugly flaws behind compliments. State plainly whether a first-time player would keep playing or bounce.
3. **Question necessity before polishing.** Always ask *"Does this mechanic, enemy, UI panel, prop, tutorial, or system even belong here?"* Cutting dead weight beats polishing something that drags down the game.
4. **Hard evidence only.** Every finding must cite at least one concrete source: exact `file:line`, config/scene/data measurement, runtime log, or directly inspected screenshot. Never invent or guess unverified defects.
5. **Review first, do not edit.** During a review, modify **zero** game files and leave **zero** scratch files inside the git repository. Store temporary screenshots, harnesses, and logs in your agent's artifact/scratch directory or an OS temp folder (e.g., `/tmp/game-review-<project>/`). Only apply fixes—or save a project review profile—after the user asks or agrees.

---

## Choosing a Review Mode

Pick the mode that fits the user's request (and state which mode you ran):

- **Quick Critical Audit** *(default for mid-iteration checks: "what other issues do we have?", "audit Level 2", "critique combat / UI / story")*:
  Calibration + static scene/code/data/design-doc audit + targeted animation, physics, balance, or UX checks. Fast, surgical, zero wasted turns.
- **Full Deep Review** *(default for milestone sign-off: "full review", "rate my game", "playtest visually")*:
  Everything in Quick Audit **plus** automated tests/runtime logs and live screenshot capture inspected directly frame-by-frame.

---

## 5-Phase Review Workflow

### Phase 1 — Auto-Discovery & Project Calibration

Before critiquing a single line, establish **ground truth** for *this specific game*:

1. **Inspect the repo silently first** (never ask the user for facts already in the codebase):
   - Check for an existing calibration profile: `.agents/game-review-profile.md`, `.claude/game-review-profile.md`, or `docs/GAME_REVIEW_PROFILE.md`. If found, load it immediately.
   - Optionally run the zero-dependency project fingerprint helper (using its path relative to this `SKILL.md`):
     ```bash
     python3 -B <path-to-this-skill>/scripts/detect_project.py <project_root>
     ```
     *(If Python is unavailable, inspect `README.md`, engine manifests, and top-level folders directly.)*
   - Read the game's **`README.md`** and any active design/story/rule docs (`docs/`, `GDD.md`, `DESIGN.md`, `STORY.md`, `AGENTS.md`, `CLAUDE.md`) to extract:
     - Engine & tech stack
     - Genre, perspective (2D / 2.5D / 3D / UI-driven), and target platform
     - Core loop, controls, and stated art/tone goals
     - Build, run, test, and screenshot commands
     - Explicitly documented WIP or placeholder areas

2. **Ask only for missing calibration info** *(skip this step if a project profile + `README.md` already cover these, or if the user asks you to proceed immediately without questions)*:
   Present a 2–4 line summary of what you detected, then ask **only** the unanswered essentials:
   - **Benchmark / quality bar:** What 1–3 released games represent your 9/10 craft target? *(e.g., Hollow Knight, Balatro, Celeste, INSIDE, Hades, Signalis, Stardew Valley)*
   - **Scope & review mode:** Quick Audit or Full Deep Review? First-5-minutes blind experience, or a specific level, system, or screen?
   - **Intentional constraints & WIP exclusions:** Anything deliberately stylized (e.g., lo-fi retro art, zero-text UI, slow meditative pacing) or currently placeholder (e.g., temp audio, greybox Chapter 3) that should not be flagged as a bug?
   - **Launch & capture recipe *(Full Mode only, if missing from README)*:** Exact run command / engine binary path, muted/headless flags, and any debug warp or cheat keys.

   *Zero-friction fallback:* If the user says "just review it" or skips questions, infer reasonable genre benchmarks from the codebase, list your assumptions explicitly in the report header, and proceed immediately.

3. **Load only the relevant reference docs:**
   - Always load [references/rubric_core.md](references/rubric_core.md) and [references/report_template.md](references/report_template.md).
   - Load **only the 1–2 matching sections** of [references/genre_lenses.md](references/genre_lenses.md) for the detected genre/perspective.
   - Load the matching engine section of [references/engine_guides.md](references/engine_guides.md) when inspecting engine files or running live captures.

---

### Phase 2 — Static Code, Scene, Data & Design Audit

Audit the target area in parallel—level/scene files, gameplay/controller scripts, UI/HUD definitions, tuning/economy tables, and design/story docs. Specifically hunt for:

- **First-minute friction & blind-player dead ends:** Missing onboarding, opaque controls/signifiers, walls of text before play, or mechanics that only make sense if you read the code.
- **Visual craft & grounding:** Floating geometry, misaligned hitboxes/seams, clashing art styles, unreadable figure-ground contrast, clipped text/HUD overlap, 1-frame VFX/audio pop-outs.
- **Mechanical & scale sanity:** Character movement/reach/clearance mismatches, redundant obstacles or upgrades, unresponsive input or missing tactile failure feedback, broken math/economy exploits, soft-lock paths.
- **Pacing & structure:** Crowded overlapping beats, accidental dead air/filler corridors, abrupt difficulty spikes, tedious repetitive loops or menu clicks.
- **Design-vs-build drift & world logic:** Features/beats promised in `README.md` or GDD that are missing or broken, stale tutorial hints for removed mechanics, and **visual ↔ story causality breaks** (environments, props, lighting, weather, or character actions that contradict the world's own rules).

---

### Phase 3 — Automated Tests, Build & Runtime Logs *(Full Mode or gameplay/system audits)*

1. Run the project's test suite, linter, or headless validation harness using the recipe in the project profile, `README.md`, or [references/engine_guides.md](references/engine_guides.md).
2. Always silence/mute audio during automated runs and write logs strictly outside the git repo. Never launch two engine instances concurrently.
3. Inspect runtime logs for **any** engine errors, null references, missing assets, shader/WebGL warnings, physics jitter, or frame-time spikes.

---

### Phase 4 — Live Visual Inspection *(Full Mode or visual/UI/animation reviews)*

1. Capture live screenshots (saved strictly outside the repo) covering:
   - Cold-start title / first playable frame (what a blind player sees in seconds 1–30).
   - Every target level/zone opening, core loop action moment, UI/menu state, and climax/failure state.
   - Characters/entities **in motion** (not just idle poses) plus transitions (camera pans/zooms, screen shakes, hit feedback, modals).
2. If frames are very dark or atmospheric, inspect **both** the raw frame (to verify real player readability) and a brightened copy (to catch grounding seams, clipping, or backdrop gaps).
3. Inspect every captured image directly with your image-reading tool across depth planes, UI safe areas, typography legibility, and focal clarity.

---

### Phase 5 — Skeptical Lead-Verification, Report & Profile Offer

Before writing a single word of the final report, cross-examine your own top findings like a skeptical lead engineer:

1. Re-verify every `P0` and `P1` claim against **both** source code/scene/data and rendered evidence (when captured).
2. Prune false positives using the **Skeptical Re-Verification Checklist** in [references/rubric_core.md](references/rubric_core.md) (hidden alternate-state nodes, intentional stylistic choices, declared WIP areas, intentional atmospheric breathers, non-floor-mounted props).
3. Rank remaining verified findings strictly by player impact (`P0`, `P1`, `P2`), score honestly against the project's benchmark anchors, and output the review using [references/report_template.md](references/report_template.md).
4. **Optional reusable profile:** If the project does not yet have `.agents/game-review-profile.md`, end with a one-line offer to save the calibrated project profile (using [references/profile_template.md](references/profile_template.md)) so future reviews start calibrated with zero questions.
