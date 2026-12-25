# Project Calibration Profile — <Game Title>

> Save this file in your game repository at `.agents/game-review-profile.md` (or `.claude/game-review-profile.md`). The `game-reviewer` skill loads it automatically so every review starts calibrated to your exact game with zero repetitive questions.

---

## 1. Identity, Genre & Target Quality Bar

- **Game Title:** `<Title>`
- **Engine & Version:** `<e.g., Godot 4.3 / Unity 6 / Unreal 5.4 / Phaser 3 / Bevy 0.15>`
- **Genre & Perspective:** `<e.g., 2D Metroidvania / 3D First-Person Horror / Turn-Based Deckbuilder>`
- **Target Platform & Reference Resolution:** `<e.g., PC (1920×1080, 1280×720 min) + Steam Deck (1280×800), Keyboard + Gamepad>`
- **Benchmark Comps (9/10 Target):** `<1–3 released games representing your craft bar, e.g., Hollow Knight, Celeste, Balatro>`
- **Genre Lenses to Load:** `<Pick 1–2 from genre_lenses.md: Lens A–F>`

---

## 2. Authoritative Ground-Truth Documents

List which files are current truth vs. outdated/legacy so the reviewer never cross-checks against stale docs:
- **Overview & Controls:** `README.md`
- **Design / Mechanics Bible:** `<e.g., docs/DESIGN.md>`
- **Story / World Bible:** `<e.g., docs/STORY.md or N/A>`
- **Core Player / Loop Scripts:** `<e.g., src/player.gd, src/combat.cs>`
- **Ignore / Outdated Docs:** `<e.g., docs/old_prototype_notes.md>`

---

## 3. Scale, Controls & Core Metrics Ruler

List the exact physical, spatial, or numerical invariants the game must obey:

| Metric / Rule | Exact Value | Review Red Flags |
| :--- | :--- | :--- |
| `<e.g., Player height / eye height>` | `<e.g., 1.8 m or 64 px>` | `<e.g., Doorways < 2.1 m feel cramped>` |
| `<e.g., Move / sprint speed>` | `<e.g., 240 px/s>` | `<e.g., Empty corridors > 8 s of walking>` |
| `<e.g., Max jump / dash reach>` | `<e.g., 110 px vertical>` | `<e.g., Crates next to <= 110 px ledges are redundant>` |
| `<e.g., Base HP / damage / turn budget>` | `<e.g., 100 HP, 3 AP/turn>` | `<e.g., Single-turn uncounterable kills>` |

---

## 4. Intentional Style Constraints & WIP Exclusions

State deliberate design choices and unfinished areas so the reviewer does not waste your time flagging intended decisions:
- **Intentional Aesthetic / Tone Rules:** `<e.g., Strict 4-color palette; low-poly PS1 vertex snap; zero-text diegetic UI; deliberate quiet atmospheric openings>`
- **Non-Negotiable World / Design Rules:** `<e.g., Protagonist cannot fight directly; no map markers; permadeath on run end>`
- **Currently WIP / Out of Scope (Do Not Penalize):** `<e.g., Placeholder SFX/music; Levels 4–5 greyboxed; localization not started>`

---

## 5. Safe Run, Test & Visual Capture Recipes

- **Engine Binary / Dev Command:** `<e.g., godot / npm run dev / cargo run>`
- **Headless Test Command:** `<e.g., godot --headless --script tests/run_all.gd>`
- **Muted Windowed / Capture Command:** `<e.g., godot --audio-driver Dummy --path .>`
- **Debug Warp / Level Select / Cheat Keys:** `<e.g., F2 opens level select; --level=2 CLI flag>`
- **Known Test Blind Spots:** `<e.g., Automated tests run headless and cannot verify lighting, shaders, or animation smoothness>`
