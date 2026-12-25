# Engine Inspection, Test & Live Capture Guides

Use only the section matching the detected game engine. Always obey **Law #5**: store logs, temporary test harnesses, and screenshots strictly outside the git repository (in your agent scratch/artifact directory or `/tmp/game-review-<project>/`), silence audio during automated runs, and never run two engine instances concurrently.

---

## Godot (3.x / 4.x)

- **Key Files to Audit:** `project.godot` (viewport size, stretch mode, input map, physics ticks, autoloads), `.tscn` scene trees (node transforms, collision layers/masks, `visible = false` alternate states, camera limits), `.tres` resources, and `.gd` / `.cs` scripts.
- **Headless Tests / Validation:**
  ```bash
  <godot_bin> --headless --path <project_root> --script <test_script.gd>
  ```
  *(Check for GUT, GdUnit4, or custom `tests/` harnesses first.)*
- **Windowed Live Capture (Muted):**
  ```bash
  <godot_bin> --path <project_root> --audio-driver Dummy --log-file /tmp/game-review/godot.log
  ```
  Check `godot.log` for `SCRIPT ERROR`, `ERROR:`, missing `res://` loads, and physics warnings.
- **Common Godot Traps to Watch For:** Unscaled `CollisionShape2D/3D` (non-uniform scale breaks physics), mismatched `collision_layer` vs. `collision_mask`, `process` vs. `physics_process` movement jitter, missing `stretch_mode` handling across resolutions, `CanvasLayer` HUD clipping.

---

## Unity

- **Key Files to Audit:** `ProjectSettings/` (`ProjectVersion.txt`, `InputManager.asset` / Input Actions `.inputactions`, `DynamicsManager.asset`, `QualitySettings.asset`), `.unity` scenes, `.prefab` YAML files, `ScriptableObject` `.asset` data tables, and C# scripts under `Assets/`.
- **Headless Test Runner:**
  ```bash
  <unity_bin> -batchmode -nographics -projectPath <project_root> -runTests -testPlatform EditMode -testResults /tmp/game-review/results.xml -logFile /tmp/game-review/unity.log
  ```
  *(Swap `EditMode` for `PlayMode` when PlayMode tests exist.)*
- **Live Visual Capture:** Use existing PlayMode capture utilities or launch a built player with `-logFile /tmp/game-review/player.log`; inspect `Player.log` / `Editor.log` for `NullReferenceException`, missing script GUIDs, and shader errors.
- **Common Unity Traps to Watch For:** Physics logic in `Update()` instead of `FixedUpdate()`, per-frame `GetComponent`/`Find`/LINQ GC spikes, `CanvasScaler` breaking on 16:10 or ultrawide, missing `Time.deltaTime`, unreferenced prefab overrides, rigidbody interpolation jitter.

---

## Unreal Engine

- **Key Files to Audit:** `*.uproject`, `Config/DefaultEngine.ini`, `DefaultInput.ini`, `DefaultGame.ini`, C++ `Source/` files, DataTables, and Blueprint references.
- **Automated Tests & Logs:** Run Unreal Automation tests via `UnrealEditor-Cmd` with `-NullRHI -nosound -ExecCmds="Automation RunTests ...; Quit"` and inspect logs under `Saved/Logs/` (or an explicit `-ABSLOG=/tmp/game-review/ue.log`).
- **Live Capture:** Use built-in `HighResShot` or automation screenshot helpers; watch for lighting build warnings, missing collision hulls, navmesh gaps, shader compile hitches, and input-mode focus traps (`GameOnly` vs. `UIOnly`).

---

## Web / HTML5 (Phaser, Three.js, PixiJS, Babylon.js, KAPLAY, Vanilla Canvas/WebGL)

- **Key Files to Audit:** `package.json` (dev/build/test scripts), `index.html`, canvas/renderer initialization, game loop (`requestAnimationFrame`, fixed vs. variable timestep), asset preloader, input listeners, and CSS/viewport layout.
- **Build & Test Checks:** Run `npm test` / `npm run build` (or project equivalent) to catch TypeScript/bundler errors and missing asset URLs.
- **Live Visual Capture:** Start the local dev server and inspect/capture frames via headless browser or Playwright (muted audio by default), checking:
  - Browser console for uncaught exceptions, 404 asset loads, and WebGL warnings.
  - Resize & HiDPI (`devicePixelRatio`) sharpness, scrollbars/focus stealing on Space/Arrow keys, and Web Audio autoplay unlock behavior on first user gesture.
  - Tab-switch delta-time clamping (switching tabs for 10 seconds shouldn't teleport entities through walls).

---

## Python, Rust, Lua, C/C++ & Custom Engines (Pygame, Arcade, Bevy, Macroquad, LÖVE2D, SDL, Raylib, GameMaker, Defold)

- **Key Files to Audit:** Main entry point (`main.py`, `src/main.rs`, `main.lua`, `game.project`, `*.yyp`), level/map files (`.tmx` Tiled, `.ldtk`, JSON/CSV data tables), entity/physics/state-machine modules, and asset/font loaders.
- **Silent Automated Runs:**
  - SDL / Pygame / LÖVE: set `SDL_AUDIODRIVER=dummy` (and `SDL_VIDEODRIVER=dummy` for headless logic tests).
  - Rust / Bevy: run `cargo test` and check system scheduling/ordering ambiguity warnings.
- **Common Custom-Engine Traps:** Unclamped `dt` (frame-rate dependent physics/jumps), hardcoded pixel coordinates breaking on non-16:9 or Retina displays, unbounded entity/particle arrays, missing asset-path portability (case-sensitive Linux paths vs. macOS/Windows), and state leaks on level restart.

---

## Universal Live Screenshot Inspection Rules

1. **Capture real gameplay, not just idle title screens:** Always include cold-boot first frame, active motion/combat/interaction frames, HUD/menu overlays, and a failure/retry screen.
2. **Dark or low-key games:** Inspect **both** the raw image (what the player actually sees—catching dark-on-dark unreadability) and a brightness-boosted temp copy (catching hidden seams, floating props, or parallax edge gaps).
3. **Check legibility at real viewing size:** View full frames as a player would—tiny unreadable text, cramped icons, or off-screen indicators are real UX bugs even if readable at 400% zoom.
