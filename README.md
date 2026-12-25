# Game Reviewer Skill

A brutally honest, evidence-backed AI game review skill that works across **any game genre and engine**—from 2D indie platformers and roguelikes to 3D shooters, RPGs, strategy games, deckbuilders, and web prototypes.

It turns your coding agent into a demanding senior critic, art director, level/systems designer, UX lead, and QA director who plays through the eyes of a **blind first-time player**.

---

## Core Philosophy (The 5 Laws)

1. **Never rubber-stamp green tests.** Passing unit tests only proves the game didn't crash—not that it reads well, feels good, or makes sense.
2. **Blunt and calibrated, never polite.** No score inflation or hiding serious flaws behind generic praise.
3. **Cut before polishing.** Question whether a weak mechanic, redundant obstacle, or noisy UI panel belongs at all.
4. **Hard evidence only.** Every finding cites exact `file:line`, config/scene data, runtime logs, or directly inspected screenshots.
5. **Read-only during review.** Modifies zero game files and leaves zero temporary files inside your git repo.

---

## Works With Any Genre & Engine

Instead of hardcoding one engine or genre, `game-reviewer` uses a **3-layer progressive system**:

| Layer | File | Purpose |
| :--- | :--- | :--- |
| **Auto-Discovery + Calibration** | `SKILL.md` + `scripts/detect_project.py` | Reads your game's `README.md`, design docs, and engine files first—then asks only for missing benchmark/scope context. |
| **Universal Core Rubric** | `references/rubric_core.md` | 6 pillars that apply to every game + 1–10 scoring anchors + `P0/P1/P2` severity + skeptical false-positive pruning. |
| **On-Demand Genre Lenses** | `references/genre_lenses.md` | Loads only the 1–2 lenses matching your game: **2D Platformer/Metroidvania**, **Action/Combat/Roguelike**, **Puzzle/Narrative**, **Strategy/RPG/Deckbuilder**, **3D FPS/TPS**, or **Arcade/Rhythm/Cozy**. |
| **Engine Guides** | `references/engine_guides.md` | Practical static inspection, muted headless test, and live screenshot capture recipes for **Godot, Unity, Unreal, Web/HTML5 (Phaser, Three.js, Pixi, Canvas), Pygame, Bevy, LÖVE2D, GameMaker, Defold**, and custom engines. |

---

## Installation

### Option 1 — Cross-Agent Skills CLI (`skills.sh` — Antigravity, Claude Code, Codex, Cursor)
```bash
# Install into the current game project
npx skills add Datto27/game-reviewer-skill- --skill game-reviewer

# Or install globally for all projects
npx skills add Datto27/game-reviewer-skill- --skill game-reviewer -g
```

### Option 2 — Antigravity Plugin (CLI)
```bash
agy plugin install https://github.com/Datto27/game-reviewer-skill-
```

### Option 3 — Manual Copy (No CLI Required)
```bash
git clone https://github.com/Datto27/game-reviewer-skill-.git /tmp/game-reviewer
mkdir -p ~/.gemini/config/skills
cp -R /tmp/game-reviewer/skills/game-reviewer ~/.gemini/config/skills/
rm -rf /tmp/game-reviewer
```
*(Or copy `skills/game-reviewer` into `<your-game-repo>/.agents/skills/game-reviewer` to share it with your team via Git.)*

---

## How to Use

Just ask your agent naturally in any game repository:

- **Quick Critical Audit** *(fast code, scene, balance, UI, and design-doc pass)*:
  - `"Audit Level 2 — what feels wrong?"`
  - `"Critique our combat loop and enemy telegraphs"`
  - `"What other issues do we have in the onboarding flow?"`
- **Full Deep Review** *(static audit + automated test/runtime logs + live frame-by-frame screenshot inspection)*:
  - `"Run a full deep review on this build and rate it"`
  - `"Playtest the first 5 minutes visually like a blind player"`

---

## How Calibration Works (Zero-Friction Setup)

When you trigger a review in a new game repo:

1. **Silent auto-discovery:** The skill reads your repo's `README.md`, design docs, and engine manifest (optionally running `scripts/detect_project.py`).
2. **Short calibration check:** It summarizes what it detected and asks **only** what's missing (your 1–3 benchmark reference games, review scope, any intentional style constraints or WIP areas to exclude, and launch command for Full Mode).
3. **Optional saved profile:** On request, it saves those details to `.agents/game-review-profile.md` inside your game repo so every future review starts calibrated immediately.

### Make Your Game's `README.md` Review-Ready (Optional)

Drop a short block like this into your game's own `README.md` so `game-reviewer` can calibrate automatically with zero back-and-forth:

```markdown
## Game Review Context
- **Genre & Perspective:** 2D Action Roguelike (top-down)
- **Benchmark Comps (9/10 Target):** Hades, Enter the Gungeon
- **Target Platform & Controls:** PC 1080p (720p min), Keyboard+Mouse & Gamepad
- **Run / Test Commands:** `godot --path . --audio-driver Dummy` | `godot --headless --script tests/run_all.gd`
- **Intentional Constraints / WIP:** 1-bit pixel art palette is intentional; audio and Biome 3 are WIP placeholders
```

Or copy [`skills/game-reviewer/references/profile_template.md`](skills/game-reviewer/references/profile_template.md) into `.agents/game-review-profile.md` in your game repo for full scale/metric calibration.

---

## Sample Output Excerpt

```markdown
# Critical Review — Hollow Spire (Vertical Slice)

**Mode:** Full Deep Review
**Scope:** Title screen, Tutorial Room, Biome 1 (`levels/crypt_01.tscn`), combat scripts, 12 live screenshots
**Stack & Lens(es):** Godot 4.3 · Lens A (2D Platformer) + Lens B (Action/Combat)
**Benchmark Bar:** Hollow Knight, Dead Cells
**Calibration Source:** `README.md` + user calibration

## Verdict & Scores
| Pillar | Score (/10) | Brutally Honest Read |
| :--- | :---: | :--- |
| **Look & Craft** | 7.5 | Strong silhouette palette, undermined by two ungrounded ledges and low-contrast spikes. |
| **Core Loop, Play & Balance** | 6.5 | Crisp dash verb, but Stalker enemies telegraph for only 0.12 s and punish aggressively. |
| **Feel, Controls & UI/UX** | 7.0 | Jump buffering feels great; locked gates give zero rattle or feedback on interact. |
| **World, Logic & Atmosphere** | 8.0 | Cohesive ruin atmosphere; tutorial chalk notes clash with the flooded stone chamber. |

> **First-Time Player Verdict:** A demanding player will love the movement in the first 30 seconds, then bounce at the second Stalker room after taking unfair hits from near-instant lunges. Fix enemy telegraphs, hazard contrast, and restart speed to cross 8.0/10.
```

---

## Repository Structure

```text
game-reviewer/
├── plugin.json                             # Antigravity plugin manifest
├── README.md
├── LICENSE
├── assets/
│   └── logo.svg                            # Plugin icon (light & dark theme safe)
└── skills/
    └── game-reviewer/
        ├── SKILL.md                        # Core workflow, laws, and calibration flow
        ├── scripts/
        │   └── detect_project.py           # Zero-dependency engine/docs/scenes fingerprinter
        └── references/
            ├── rubric_core.md              # Universal 6 pillars, 1–10 anchors, P0–P2, pruning checklist
            ├── genre_lenses.md             # Modular lenses for 6 major game genres
            ├── engine_guides.md            # Godot, Unity, Unreal, Web, Rust/Python/Lua/C++ recipes
            ├── profile_template.md         # Optional `.agents/game-review-profile.md` template
            └── report_template.md          # Standardized evidence-backed report format
```

---

## License

MIT — see [LICENSE](LICENSE).
