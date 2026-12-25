# Universal Critical Game Review Rubric

Use these six universal pillars on **every** game regardless of genre, dimension (2D/3D/UI-driven), or engine, then combine them with the matching lens from [genre_lenses.md](genre_lenses.md). Calibrate scores against the project's declared target quality bar (its 1–3 reference benchmark games, or genre-standard indie/commercial craft if unspecified).

---

## Pillar 1 — First-60-Seconds Hook, Onboarding & Blind-Player Clarity

- **Cold-Boot to Agency:** How quickly does a first-time player understand what the game *is*, what they control, and what their immediate goal is? Flag bloated logos, unskippable walls of lore, or menus that hide the "Play" action.
- **Zero-Wiki Test:** Put yourself in the shoes of a player who has never read `README.md`, a GDD, or source code. Can they deduce core verbs, hazards, goals, and win/loss conditions purely through gameplay, visuals, and concise prompts?
- **Safe Introduction Before Stakes:** Core mechanics should be teachable in a low-punishment context before they become lethal or irreversible.
- **Failure Readability:** When the player dies, takes damage, loses a resource, or fails an action, is it immediately obvious *why* it happened and what they could do differently?
- **Stale Hints & Contradictory Tutorials:** Flag prompts referencing removed mechanics, wrong keybindings, controller/keyboard mismatches, or already-completed tasks.

---

## Pillar 2 — Visual Craft, Readability & Art-Direction Cohesion

- **Figure-Ground & Gameplay Readability:** The player, enemies/hazards, interactive objects, and traversable space must separate cleanly from decorative backgrounds. Flag low-contrast soup, visual noise during action, or props that look interactive when they are not (and vice versa).
- **Grounding, Seams & Alignment:** Objects must sit firmly where physics/architecture expects them—no floating props, disconnected roofs/doors, clipped meshes, z-fighting, misaligned tile edges, or UI elements overflowing/overlapping at standard aspect ratios.
- **Art-Style & Asset Cohesion:** Spot jarring clashes between high-craft assets and crude placeholder shapes, mismatched pixel densities (mixels), inconsistent lighting models, or default engine fonts dropped into a stylized UI.
- **Palette, Lighting & Focal Hierarchy:** Check whether color, value contrast, and lighting guide the eye toward what matters instead of pulling attention toward unimportant clutter.
- **VFX & Transition Continuity:** Flag anything that vanishes, teleports, or snaps in 1 frame (particles/hazards disappearing without decay, instant state swaps, abrupt screen cuts without easing).

---

## Pillar 3 — Controls, Game Feel, Animation & UI/UX Tactility

- **Input Responsiveness & Honesty:** Check startup latency, inertia/acceleration feel, input buffering, dead zones, camera responsiveness, and whether player intent translates cleanly to on-screen action.
- **Tactile Feedback & Failure States:** Every input—including invalid ones (locked doors, empty ammo, unplayable cards, unaffordable actions)—should give crisp visual, kinetic, or audio feedback (rattle, shake, flash, click, subtle pushback) rather than silently doing nothing.
- **Animation & Motion Craft:** Check pose readability, transitions between states (idle ↔ move ↔ action ↔ hit ↔ recovery), foot sliding, weight/gravity curves, and quality drops between polished primary cycles and stiff secondary actions.
- **UI/UX Friction & Legibility:** Audit menu depth, clicks-per-common-action, hover/focus clarity, keyboard/gamepad/mouse consistency, font size at 1080p/720p, and whether critical HUD state sits where the player's eyes already are.
- **Cut vs. Polish Law:** If a secondary mechanic, animation, or screen feels stiff, adds no distinct decision or joy, and only justifies itself once, recommend **cutting** it cleanly rather than spending hours patching weak dead weight.

---

## Pillar 4 — Core Loop, Mechanics, Pacing & Balance

- **Verb Necessity & Dead Weight:** Every core mechanic, enemy type, item, obstacle, or UI panel should earn its screen time. Flag redundant obstacles, trap upgrades, filler collectibles, or systems that can be ignored without consequence.
- **Pacing Rhythm (Crowding vs. Dead Air):** Flag both sensory/beat overcrowding (unrelated events competing for attention simultaneously) and accidental dead air (empty stretches, slow unskippable animations, tedious backtracking, or repetitive grind). Distinguish intentional atmospheric breathers from hollow filler.
- **Escalation & Risk-Reward:** Check whether challenges evolve cleanly (introduce → combine → twist) instead of repeating the same test unchanged or spiking unfairly out of nowhere.
- **Soft-Locks, Exploits & Degenerate Loops:** Check whether losing/throwing an item, triggering events out of order, spamming one move/strategy, dying mid-sequence, or corner-trapping can soft-lock progression or trivially break the game's tension.

---

## Pillar 5 — World-Logic, Narrative, Audio & Atmospheric Coherence

- **Diegetic Justification ("Why Is This Here?"):** Structures, props, enemies, encounters, and resources should make sense inside the game's own world—not feel arbitrarily dropped by a level designer solely to block a hallway or justify a puzzle.
- **Visual ↔ Story & Rules Causality:** Cross-check what the game *claims* (in `README.md`, design docs, dialogue, or lore) against what the build *actually shows*:
  - Do timelines, weather, damage/decay, and lighting match the setting?
  - Do character actions match their established physical/narrative capabilities?
  - Are promised narrative beats, breadcrumbs, or mechanics actually implemented and coherent?
- **Audio & Silence Discipline:** *(When audio is audited)* Check volume balance, SFX fatigue on repeated actions, hard-cut audio loops, missing impact/UI cues, and whether silence is used deliberately or accidentally left empty. *(If audio was muted/untested, note it explicitly under Coverage Gaps.)*

---

## Pillar 6 — Technical Stability, State Integrity & Performance

- **Zero Silent Errors:** Flag runtime exceptions, null references, missing resources, broken shaders, console/log warnings, and physics/NaN instability.
- **Collision & Hitbox Honesty:** Check for invisible walls, phantom hits outside visible art, snagging corners, tunneling through thin geometry, or camera clipping through walls.
- **State, Save & Restart Integrity:** Verify that restarting a level, respawning at a checkpoint, reloading a save, pausing/resuming, or resizing the window resets all visual, audio, AI, and logic state cleanly without ghosts or desyncs.
- **Frame Pacing & Scaling:** Note obvious stutters, GC/allocation hitches in hot loops, unbounded particle/entity leaks, or broken aspect-ratio/DPI scaling.

---

## Calibrated 1–10 Scoring Anchors

Score each report pillar independently against the project's **declared benchmark games** (or genre-standard commercial indie craft if none were specified). Never average upward out of politeness.

| Score | Band | What a Demanding First-Time Player Feels |
| :--- | :--- | :--- |
| **1–4** | **Broken / Prototype** | Crashes, soft-locks, unreadable visuals/UI, broken physics/controls, or unplayable gaps. Player closes the game within 60 seconds. |
| **5–6** | **Functional Draft** | Playable start-to-finish with a visible idea, but rough pacing, placeholder visuals/UI, stiff feel, weak onboarding, or obvious balance/logic flaws. Feels like an early vertical slice or jam build. |
| **7.0–7.5** | **Solid Indie, Rough Edges** | Clear identity and genuinely enjoyable moments, but 2–5 noticeable craft flaws (clunky UI/setpieces, pacing troughs, readability dips, or logic gaps) repeatedly break immersion. |
| **8.0–8.5** | **Strong Craft / Near-Ship** | Cohesive art direction, crisp feel, smart signposting, tight pacing, and strong player hook. Only minor polish items remain; players willingly finish and recommend it. |
| **9.0–10** | **Genre Benchmark** | Stands alongside the project's top reference games: zero dead weight, effortless clarity, extraordinary feel/craft, and lasting resonance. Reserved strictly for exceptional work. |

---

## Severity Levels

- **P0 — Ship-Blocker / Immersion-Breaker / Soft-Lock:**
  Crashes, engine errors, progression soft-locks, broken core controls/physics, glaring visual breakage (floating foreground geometry, unreadable UI/hazards, severe clipping), 1-frame snap pop-outs in key moments, or severe world/rule contradictions that immediately shatter disbelief.
- **P1 — Craft, Pacing, Feel, Balance & Design Gap:**
  Dead air or crowded beats, weak blind-player signposting, redundant mechanics/obstacles, frustrating UI friction, unbalanced spikes or dominant exploits, unmotivated level/story elements, mismatched asset quality, or missing tactile feedback.
- **P2 — Polish & Detail Pass:**
  Lighting/color refinements, secondary VFX/micro-props, subtle camera/animation easing, minor audio layering, tooltip phrasing, and quality-of-life niceties.

---

## Skeptical Re-Verification Checklist (Mandatory Before Reporting)

Challenge every candidate `P0` and `P1` finding before writing the report:

1. **Verified, not guessed?** Did I confirm this in actual code, scene/data files, logs, or rendered frames—rather than inferring from a filename or variable name?
2. **Hidden or alternate state?** Is this node/object intentionally inactive (`visible = false`, disabled prefab, conditional spawn) until a trigger swaps it in?
3. **Intentionally stylized or declared WIP?** Did the user, `README.md`, or project profile explicitly mark this aesthetic choice (e.g., lo-fi art, deliberate silence, slow pacing) or area as intentional/WIP?
4. **Correct mounting/attachment?** Is a prop intentionally mounted to a wall, ceiling, vehicle, or water surface rather than grounded on the floor?
5. **Intentional breather vs. dead air?** Is a quiet segment an intentional mood/exhale moment with strong framing/audio, or hollow empty space?
6. **Safe cut?** If recommending cutting a mechanic/prop/screen, does removing it preserve progression, teaching flow, and payoff?

Document 1–3 dropped candidates briefly under **Pruned False Positives** in the report so the developer sees your rigor.
