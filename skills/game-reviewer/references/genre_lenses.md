# Genre-Specific Audit Lenses

Load **only the 1–2 sections** that match the game under review (for example, a 2D Metroidvania loads **Lens A + Lens B**; a 3D Survival Horror loads **Lens E + Lens C**). Do not apply metrics from an unrelated lens.

---

## Lens A — 2D Platformer, Metroidvania & Atmospheric Side-Scroller

- **Anatomical & Movement Ruler:** Measure every ledge, jump gap, ceiling tunnel, doorway, and cover spot against exact player dimensions, jump height, double-jump/dash/mantle reach, and crouch/crawl clearance. Flag redundant crates/blocks next to jumps the player can already clear directly.
- **Grounding & Silhouette Discipline:** Verify trees, posts, rocks, buildings, and props sit cleanly on—or sink into—the terrain across their entire horizontal footprint (no overhanging roots/edges on slopes, no unsealed roof-to-door air gaps).
- **Depth Planes & Parallax Integrity:** Inspect foreground, play plane, midground, and far background layers for parallax edge leaks, horizon seams, or foreground silhouettes accidentally obscuring hazards/ledges.
- **Jump Feel & Forgiveness:** Check coyote time, jump buffering, variable jump height, apex hang/gravity asymmetry, corner correction, and ledge-grab consistency (where expected by the game's benchmark comps).
- **Forward Sightlines & Beat Spacing:** During sprints, chases, or leaps of faith, verify the player has at least **0.8–1.0 s** of readable forward sightline before lethal hazards. Flag screens crowding two unrelated setpieces together or flat multi-screen stretches with no elevation change, landmark, or verb.

---

## Lens B — Action, Combat, Shooter & Roguelike

- **Telegraphing & Fair Readability:** Every dangerous enemy attack, projectile, or area hazard must have a distinct windup cue (silhouette, color/flash, or audio) readable inside chaotic screen clutter before active hit frames begin.
- **Hitbox vs. Hurtbox Fairness:** Generous player attacks + slightly forgiving player hurtboxes usually feel fair; flag invisible-air hits, lingering hitboxes after animations end, or projectiles clipping through thin cover.
- **Impact & Juice:** Evaluate hitstop, knockback, recoil, muzzle/impact flashes, damage numbers/flashes, recovery invulnerability frames (i-frames), and death feedback. Combat should feel weighty, not like sliding sprites deducting HP silently.
- **Enemy & Encounter Variety:** Do enemies force distinct positioning, timing, or target-priority decisions—or are they HP-inflated reskins? Check spawn fairness (no off-screen instant hits or spawning directly on top of the player).
- **Build Synergy & Run Pacing *(Roguelikes)*:** Hunt for "math-only" dead upgrades, trap choices, runaway multiplicative exploits, brutal early-run RNG walls, and restart latency (time from death to back in action should be near-instant).

---

## Lens C — Puzzle, Narrative & Adventure

- **Learn Safe → Escalate → Twist:** Verify each puzzle rule is introduced in isolation with unmistakable cause-and-effect, then combined, then twisted—without requiring external hints or trial-and-error brute force.
- **Physical Friction Over Single-Click Magic:** Prefer tactile manipulation (combining, positioning, timing, routing, observing) over walking up to a hotspot and pressing Interact once to trigger an automatic solution.
- **Zero-Text Signposting & Anti-Moon-Logic:** Can a blind player deduce *what* is interactive, *what* changed when a switch fired, and *why* a clue connects to a lock? Flag obscure pixel-hunts or arbitrary leaps of logic.
- **Soft-Lock & Reset Safety:** Verify that dropping/consuming a key item, moving a block into a corner, failing a timed state, or saving mid-puzzle can never permanently brick progression—and that undo/reset restores visuals + logic together.
- **Narrative-vs-Visual Causality:** Cross-check story claims, dialogue, and environmental storytelling against what is actually drawn on screen. Flag props, signs, lighting, weather, or character decisions that break the story's own internal rules.

---

## Lens D — Strategy, Tactics, RPG, Deckbuilder & Sim

- **Information Hierarchy & Tooltip Honesty:** Can the player see exact numbers, turn order, range/threat zones, status effects, and outcomes *before* committing an irreversible action? Flag vague wording ("slightly increases"), hidden formulas, or tooltips buried 3 clicks deep.
- **Input & Click Economy:** Count the clicks/keystrokes required for the most common loop action (playing a card, moving a unit, crafting, equipping, ending a turn). Flag unnecessary confirmation dialogs, slow unskippable animations, or tedious inventory juggling.
- **Economy & Strategy Sanity:** Inspect cost curves, resource sinks/faucets, action economy, and dominant strategies. Hunt for infinite loops, trivially optimal spam tactics, dead stats/classes, or unwinnable death spirals hidden 20 minutes before defeat.
- **Pacing & Late-Game Tedium:** Check early-game onboarding friction vs. late-game micromanagement bloat (winning positions that take 15 tedious turns to clean up).
- **State Clarity Across Turns/Days:** Make changes between turns/ticks unmistakably legible (what triggered, what expired, why resources changed).

---

## Lens E — 3D First-Person, Third-Person & Open-Area Games

- **Camera Craft & Motion Comfort:** Check camera collision against walls/ceilings (no clipping into void or violently snapping behind tight geometry), FOV defaults, mouse/stick sensitivity curves, aim acceleration, head-bob intensity, and lock-on/orbit readability.
- **3D Scale & Spatial Anchoring:** Compare doorways, ceilings, furniture, props, and NPCs against camera eye height and character capsule dimensions. Oversized empty rooms and cramped snagging hallways are classic 3D craft tells.
- **Lighting, Contrast & Wayfinding:** In 3D spaces, lighting *is* level design. Check whether landmarks, light pools, leading lines, and contrast guide navigation naturally—or leave the player lost in uniform grey corridors or pitch-black corners.
- **Geometry, Nav & Collision Integrity:** Hunt for floating decals, missing backfaces, z-fighting planes, unsealed terrain seams, climbable-looking slopes that repel the player, stuck spots between colliders, and AI snagging on corners.
- **Performance & Rendering Stability:** Check draw-call/overdraw hotspots, harsh LOD or shadow-cascade pop-in, shader compilation stutter, and post-processing blur/bloom washing out gameplay readability.

---

## Lens F — Arcade, Racing, Rhythm, Cozy & Casual

- **Instant Restart & Zero Friction:** In short-session arcade/rhythm/racing loops, death/finish → retry must be under 1–2 seconds with minimal menu barriers.
- **Timing, Sync & Precision:** For rhythm/racing/arcade games, verify input latency, audio-visual beat alignment, drift/traction readability, clear track/lane boundaries, and fair scoring/combo rules.
- **Escalation & Risk-Reward Curve:** Does speed, density, or scoring temptation ramp smoothly into flow state—or plateau into boredom / spike into unfair chaos?
- **Cozy & Tactile Satisfaction *(Cozy / Casual)*:** Even without combat stakes, demand high craft: crisp interaction feedback, zero UI clutter, forgiving pacing without pointless waiting timers, legible goals, and charming environmental responsiveness.
