# Critical Game Review Rubric (9 Pillars)

Use these nine pillars to audit every frame, script, level segment, and narrative beat. Aim for an **8.5/10+** prestige indie benchmark (*LIMBO* / *INSIDE* / *Little Nightmares*): every silhouette grounded, every animation earned, every screen purposeful, every visual causally logical, and every story beat felt without text dumps.

---

## Pillar 1 — Visual Craft, Grounding & Silhouette Discipline

- **Zero Floating Geometry:** Every tree, stump, root lobe, rock, post, barrel, fence, and prop must sit firmly on—or sink cleanly into—the ground surface beneath its entire horizontal foot. Never accept a root tip or log end hanging over a slope drop-off.
- **Architectural Integrity:** Check roof eaves vs. walls, door tops vs. headers/roofs (no floating 50 px voids above doorways), chimneys, window jambs/sills/mullions, drainpipes entering gutters/barrels, and pilings touching water beds.
- **Art-Style Consistency:** Spot jarring clashes between high-craft traced/hand-drawn art and crude procedural rectangles, flat untextured polygons, or untrimmed placeholder shapes.
- **Silhouette Contrast & Readability:** The protagonist, hazards, and interactive clues must separate cleanly from the background on the play plane. Flag dark-on-dark soup where the player loses track of their character, traps, or ledges.
- **Depth Planes & Horizon Discipline:** Check foreground/play/midground/far parallax seams, sky or backdrop cutouts leaking at screen edges, and flat untextured haze bands.
- **Palette & Light Discipline:** Enforce the game's intentional color rules (e.g., strict monochrome + sole warm accent; no accidental RGB tints or stray bright whites that compete with core signifiers).
- **VFX / Audio Pop-Outs:** Flag anything that vanishes or snaps in 1 frame (fire walls cutting off instantly, water disappearing, props teleporting from standing to fallen, sounds hard-cutting without decay).

---

## Pillar 2 — Real-World Scale, Physics & Mechanical Sanity

- **Anatomical Ruler:** Compare every human/animal silhouette, wall shadow, doorway, table, bench, tree trunk, and vehicle against the protagonist's real-world height. Reject giant or miniature shadows/props that break physical believability.
- **Clearances & Cover:** Verify crawl tunnels, jump gaps, mantle ledges, and refuge ditches against exact character bounding boxes (e.g., if the player must shelter in a ditch from overhead fire, can their standing head stick out above the rim? Can they accidentally survive standing?).
- **Collision vs. Visual Alignment:** Flag invisible walls, floating hitboxes, ledges where feet stand on air, or spikes/traps that kill before visible contact.
- **Obstacle Necessity Math:** Check whether every crate, switch, or bridge is actually required by the jump/mantle math. If a crate sits beside a step the protagonist can already jump or climb directly, it is dead weight.
- **Natural Physics Motion:** Falling trees, collapsing floors, swinging ropes, and toppling props must follow credible gravity/torque curves (slow tip → accelerating fall → heavy impact + splash/dust/camera thud), never linear tween swaps or rigid teleport flips.

---

## Pillar 3 — Character Animation, Controls & Tactile Feel

- **Style Cohesion Across States:** Spot jarring quality drops between traced/rotoscoped cycles (walk, run, crawl) and crude procedural IK/limb poses (slides, pushes, climbs, reactions).
- **Transitions & Foot Planting:** Check start/stop inertia, turn-arounds, foot skating, landing compression, ledge mantle snaps, and sudden pose pops (e.g., run → crouch/crawl, jump → land).
- **Responsive Reactivity:** Does the character visibly react to world shocks (flinching/covering ears on close thunder, bracing against wind, ducking under heat/sparks, struggling against locked doors)?
- **Tactile Failure Feedback:** Locked doors, stuck levers, empty mechanisms, and unpushable props must react physically (rattle, metallic click, dust puff, subtle pushback) rather than silently ignoring input.
- **Cut vs. Polish Law:** If a mechanic (like floor-sliding) looks stiff, adds no unique puzzle verb, and only exists for one token obstacle, recommend **cutting** it cleanly rather than spending hours patching a weak verb.

---

## Pillar 4 — Spatial Pacing, Elevation & Camera Choreography

- **One Major Beat Per Screen (Anti-Crowding):** Avoid stacking two unrelated puzzles, wall memories, or hazards inside the same viewport (`< 400–500 px` apart) unless they form one unified setpiece.
- **Zero Accidental Dead Corridors:** Flag stretches `> 1,500–1,600 px` (`> 8 seconds` of uninterrupted walking) that contain no visual landmark, environmental storytelling beat, elevation change, or mechanical interaction. Distinguish intentional meditative breathers (with strong vista/audio framing) from hollow empty flats left after cutting content.
- **Elevation Storytelling:** Flat horizontal floors across thousands of pixels feel like test gyms. Check for meaningful slopes, mounds, dips, steps, gullies, and vertical sightline changes.
- **Camera Framing & Sightlines:**
  - Verify smooth zoom transitions without sudden snaps.
  - During chases, hazards, or high-speed sprints, ensure the player has at least **0.8–1.0 seconds** of readable forward sightline before every lethal obstacle.
  - Ensure key reveal moments (landmarks, looming silhouettes, narrative vistas) sit cleanly in frame rather than clipped at the viewport edge.

---

## Pillar 5 — Puzzle Design & Blind First-Time Player Test

- **Learn Safe → Escalate → Twist:** Every core verb or hazard should be introduced safely (e.g., an already-sprung trap before a live one), then combined with tension, then twisted.
- **Physical Friction Over Single-Click Magic:** Prefer puzzles that require manipulating the world (throwing, pushing, timing, light-bouncing, weighting, dodging) over walking up and pressing `E` once to trigger a cutscene.
- **Zero-Text Visual Signposting:** Put yourself in a blind player's shoes with no hint overlay. Can they deduce *what* is interactive, *what* a wall shadow is pointing to, and *why* a door is locked purely from visual composition ("then & now" spatial alignment)?
- **Soft-Lock & Checkpoint Integrity:** Check whether throwing an item into a pit, flipping a switch early, dying mid-sequence, or backtracking can permanently trap the player—or reset visual state out of sync with logic state.
- **Stale Prompts & Hints:** Verify no tutorial hint references removed mechanics, wrong keys, or already-completed tasks.

---

## Pillar 6 — Story, Lore & Emotional Coherence

- **Contextual Justification ("Why Is This Here?"):** Every wall shadow, corpse, prop, animal, or trap must have a grounded in-world reason for occupying that exact spot. A man's shadow on a bedroom wall makes intuitive sense; a random shadow floating on a blank forest slab without a believable light-flash source and surface context feels arbitrary.
- **Bible-vs-Build Cross-Check:** Compare the playable level beat-for-beat against the story and location docs. Flag dropped emotional beats, reversed sequences, missing breadcrumbs (like chalk guide marks vanishing halfway through a chapter), or un-foreshadowed gear/tools (e.g., a rope conveniently pre-hung in a gully instead of earned or placed logically).
- **Cut Lore-Breaking Leftovers:** Flag prototype hazards or enemies that directly contradict the narrative tone or explicit location notes.
- **Emotional Arc:** Check whether the chapter has a true rise, dread, climax, and exhale—not just a string of isolated obstacles.

---

## Pillar 7 — World-Logic & Visual-Story Causality

Treat the world like a real place governed by cause and effect, not a stage set assembled to justify mechanics. Interrogate **every** intersection between what the story claims and what the art/level actually shows:

- **Biome & Architectural Plausibility:** Ask *"Why does this structure, wall, fence, pipe, or machine exist in this exact spot?"* Flag isolated plastered walls in deep wilderness, concrete infrastructure with no road/water source, or structures that only exist to hold a puzzle or shadow without belonging to the landscape.
- **Shadow, Light & Event Causality:** For flash-burned shadows, scorch marks, craters, fallen trees, or blast debris, verify physical cause-and-effect: Does the direction, occlusion, indoor/outdoor shelter, and distance from the event make sense? (e.g., a flash shadow cannot logically imprint on an interior wall with no window/line-of-sight, nor face away from the blast unless a specific secondary light/memory rule explains it.)
- **Timeline, Decay & Weather Continuity:** Check whether visual wear matches how much time has passed and what the weather/environment is doing right now:
  - Scorched/ashy biomes should not contain pristine untouched props unless deliberately protected.
  - Heavy rain/storm zones should not show dry dust puffs or untouched delicate chalk marks without cover.
  - Wildlife (crows, deer, animals) must behave logically around loud storms, collapsing trees, or encroaching wildfire.
  - Adjacent screens must maintain coherent time-of-day, horizon glow, smoke, and weather transitions.
- **Protagonist Capability & Agency Logic:** Ask *"Would this character realistically do this, and could they physically pull it off?"* Flag a small child effortlessly moving massive weight without leverage/tools, ignoring terrifying events without a flinch, or stumbling onto conveniently pre-rigged escape gear (like a pre-hung ravine rope) with no logical owner or setup.
- **Visual-vs-Narrative Contradiction Audit:** Actively hunt for places where **what is drawn contradicts what the story says** (e.g., narrative claims an area is long-abandoned/lifeless while props look freshly staged, or claims a tool was carried from home while it already sits waiting in the level).

---

## Pillar 8 — Calibrated 1–10 Scoring Anchors

Score each category independently (**Look & Craft**, **Play & Puzzles**, **Animation & Feel**, **Story, Logic & Atmosphere**; optionally add an **Audio** note if audio was audited). Never average upward out of kindness.

| Score | Meaning | What a Demanding First-Time Player Feels |
| :--- | :--- | :--- |
| **1–4** | **Broken / Prototype** | Obvious floating art, soft-locks, unreadable silhouettes, flat test-box geometry, or jarring animation bugs. Player quits in under 60 seconds. |
| **5–6** | **Functional Draft** | Playable start-to-finish, some nice ideas, but rough pacing (empty stretches), placeholder props, stiff transitions, weak signposting, or uneven story beats. Feels like a student build or early vertical slice. |
| **7.0–7.5** | **Solid Indie, Rough Edges** | Cohesive mood and clear vision, mostly grounded visuals, engaging moments—but 2–5 noticeable craft flaws (a clunky setpiece, a dead corridor, unmotivated shadows, or flat secondary zones) break immersion. |
| **8.0–8.5** | **Strong Craft / Near-Ship** | Memorable atmosphere, consistent art direction, tactile animations, smart wordless signposting, and tight pacing. Only minor polish items left; players willingly finish and recommend it. |
| **9.0–10** | **Genre Benchmark** | *LIMBO* / *INSIDE* / *Little Nightmares* caliber: zero dead space, breathtaking framing, seamless physics/animation craft, and devastating narrative resonance. Reserved strictly for exceptional work. |

---

## Pillar 9 — Severity Classification & Skeptical Re-Verification

### Severity Levels
- **P0 — Ship-Blocker / Immersion-Breaker / Soft-Lock:**
  Crashes, engine errors, soft-locks, impossible/broken physics, blatantly floating foreground trees/structures, unreadable dark-on-dark hazards, 1-frame snap pop-outs in climax sequences, glaringly broken character animations, or blatant story-vs-visual logic contradictions that immediately shatter disbelief. Must fix before calling the chapter acceptable.
- **P1 — Craft, Pacing, Design, Animation, Logic & Story Gap:**
  Dead corridors (`> 1,600 px`), redundant puzzles/crates, weak blind-player signposting, unmotivated shadow or structure placements, weather/timeline/capability logic gaps, missing story beats or foreshadowing, mismatched procedural vs. traced art, missing character reactions (flinches, tactile rattle), or unsealed architectural gaps.
- **P2 — Polish & Detail Pass:**
  Subtle lighting tweaks, extra micro-props, minor ambient layering, parallax tuning, camera easing refinements, and secondary sound/particle richness.

### Skeptical Re-Verification Checklist (Mandatory Before Reporting)
Before outputting your report, challenge every P0 and P1 finding:
1. **Did I actually verify this in code/scene/screenshot, or am I assuming from a node name?**
2. **Is this node hidden (`visible = false`) until a puzzle swaps it in?** (Don't flag inactive alternate-state art as floating or overlapping.)
3. **Is this silhouette intentionally mounted on a wall, ceiling, or piece of furniture rather than the floor?**
4. **Is this quiet stretch an intentional atmospheric vista (e.g., an opening mood shot or post-climax exhale) rather than an accidental dead corridor?**
5. **If I recommend cutting something, does removing it break progression, mission goals, or narrative payoff?**

List any discarded suspects briefly under **Pruned False Positives** so the user sees your rigor.
