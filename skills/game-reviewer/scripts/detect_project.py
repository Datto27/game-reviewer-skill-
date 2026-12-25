#!/usr/bin/env python3
"""Zero-dependency game project fingerprinter for the game-reviewer skill.

Scans a game repository to detect engine(s), existing review profiles, README
and design docs, scene/level files, test harnesses, and asset folders so the
reviewer can auto-calibrate before asking the user redundant questions.

Usage:
    python3 -B detect_project.py /path/to/game-repo
    python3 -B detect_project.py /path/to/game-repo --json
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from pathlib import Path
from typing import Any

SKIP_DIRS = {
    ".git",
    ".hg",
    ".svn",
    ".godot",
    ".import",
    ".unity",
    ".vs",
    ".vscode",
    ".idea",
    ".venv",
    "venv",
    "__pycache__",
    "node_modules",
    "dist",
    "build",
    "builds",
    "target",
    "Library",
    "Temp",
    "Obj",
    "Logs",
    "Intermediate",
    "Saved",
    "DerivedDataCache",
    "Binaries",
    "Pods",
    ".next",
    ".nuxt",
    "coverage",
}

PROFILE_CANDIDATES = [
    ".agents/game-review-profile.md",
    ".claude/game-review-profile.md",
    "docs/GAME_REVIEW_PROFILE.md",
    "GAME_REVIEW_PROFILE.md",
]

DOC_PATTERNS = re.compile(
    r"(readme|gdd|design|story|lore|narrative|rules|mechanics|roadmap|agents|claude|review|changelog)",
    re.IGNORECASE,
)

SCENE_EXTS = {
    ".tscn": "Godot Scene",
    ".scn": "Godot Binary Scene",
    ".unity": "Unity Scene",
    ".umap": "Unreal Map",
    ".tmx": "Tiled Map",
    ".ldtk": "LDtk Level",
    ".ldtkc": "LDtk Level",
    ".yy": "GameMaker Asset",
    ".collection": "Defold Collection",
    ".rpy": "Ren'Py Script",
}

JS_GAME_LIBS = {
    "phaser": "Phaser",
    "three": "Three.js",
    "pixi.js": "PixiJS",
    "@babylonjs/core": "Babylon.js",
    "babylonjs": "Babylon.js",
    "kaplay": "KAPLAY",
    "kaboom": "Kaboom.js",
    "playcanvas": "PlayCanvas",
    "excalibur": "Excalibur.js",
    "kontra": "Kontra.js",
    "matter-js": "Matter.js",
    "planck": "Planck.js",
    "melonjs": "melonJS",
    "littlejsengine": "LittleJS",
}

RUST_GAME_CRATES = {
    "bevy": "Bevy",
    "macroquad": "Macroquad",
    "ggez": "ggez",
    "fyrox": "Fyrox",
    "tetra": "Tetra",
    "sdl2": "Rust SDL2",
    "raylib": "Rust Raylib",
}

PY_GAME_LIBS = {
    "pygame": "Pygame",
    "pygame-ce": "Pygame CE",
    "arcade": "Python Arcade",
    "ursina": "Ursina",
    "panda3d": "Panda3D",
    "pyglet": "Pyglet",
    "pyxel": "Pyxel",
    "renpy": "Ren'Py",
}


def read_text_safe(path: Path, max_bytes: int = 32768) -> str:
    try:
        with path.open("r", encoding="utf-8", errors="replace") as f:
            return f.read(max_bytes)
    except OSError:
        return ""


def detect_engines(root: Path) -> list[dict[str, str]]:
    engines: list[dict[str, str]] = []
    seen: set[str] = set()

    def add(name: str, detail: str = "") -> None:
        key = name.lower()
        if key not in seen:
            seen.add(key)
            engines.append({"engine": name, "detail": detail})

    # Godot
    godot_proj = root / "project.godot"
    if godot_proj.is_file():
        txt = read_text_safe(godot_proj)
        cfg_ver = re.search(r"config_version=(\d+)", txt)
        features = re.search(r'config/features=PackedStringArray\(([^)]+)\)', txt)
        detail = ""
        if features:
            detail = f"features={features.group(1)}"
        elif cfg_ver:
            detail = f"config_version={cfg_ver.group(1)}"
        add("Godot", detail)

    # Unity
    unity_ver = root / "ProjectSettings" / "ProjectVersion.txt"
    if unity_ver.is_file() or (root / "ProjectSettings").is_dir() and (root / "Assets").is_dir():
        txt = read_text_safe(unity_ver) if unity_ver.is_file() else ""
        m = re.search(r"m_EditorVersion:\s*(\S+)", txt)
        add("Unity", m.group(1) if m else "")

    # Unreal
    for uproj in root.glob("*.uproject"):
        txt = read_text_safe(uproj)
        m = re.search(r'"EngineAssociation"\s*:\s*"([^"]+)"', txt)
        add("Unreal Engine", m.group(1) if m else uproj.name)

    # GameMaker
    for yyp in root.glob("*.yyp"):
        add("GameMaker", yyp.name)

    # Defold
    if (root / "game.project").is_file():
        add("Defold", "game.project")

    # LÖVE2D
    if (root / "conf.lua").is_file() or (
        (root / "main.lua").is_file()
        and "love." in read_text_safe(root / "main.lua", 8192)
    ):
        add("LÖVE2D", "Lua")

    # Ren'Py
    if (root / "game").is_dir() and any((root / "game").glob("*.rpy")):
        add("Ren'Py", "game/*.rpy")

    # Web / JS / TS
    pkg_json = root / "package.json"
    if pkg_json.is_file():
        try:
            pkg = json.loads(read_text_safe(pkg_json, 65536))
            deps: dict[str, Any] = {}
            deps.update(pkg.get("dependencies") or {})
            deps.update(pkg.get("devDependencies") or {})
            matched = [label for k, label in JS_GAME_LIBS.items() if k in deps]
            if matched:
                add("Web / JS", ", ".join(sorted(set(matched))))
            elif (root / "index.html").is_file():
                add("Web / HTML5", "package.json + index.html")
        except json.JSONDecodeError:
            add("Web / JS", "package.json (unparsed)")
    elif (root / "index.html").is_file():
        html = read_text_safe(root / "index.html", 8192)
        if "<canvas" in html.lower() or "webgl" in html.lower():
            add("Web / Canvas", "index.html")

    # Rust
    cargo = root / "Cargo.toml"
    if cargo.is_file():
        txt = read_text_safe(cargo)
        matched = [
            label
            for crate, label in RUST_GAME_CRATES.items()
            if re.search(rf"(?m)^\s*{re.escape(crate)}\s*=", txt)
        ]
        if matched:
            add("Rust", ", ".join(sorted(set(matched))))

    # Python
    py_text = ""
    for fname in ("pyproject.toml", "requirements.txt", "setup.cfg"):
        p = root / fname
        if p.is_file():
            py_text += "\n" + read_text_safe(p)
    if py_text:
        lower = py_text.lower()
        matched = [label for pkg, label in PY_GAME_LIBS.items() if pkg in lower]
        if matched:
            add("Python", ", ".join(sorted(set(matched))))

    # C / C++ / CMake
    cmake = root / "CMakeLists.txt"
    if cmake.is_file():
        txt = read_text_safe(cmake).lower()
        libs = [lib for lib in ("sdl", "raylib", "sfml", "glfw", "vulkan", "opengl", "bgfx") if lib in txt]
        if libs:
            add("C/C++", ", ".join(sorted(set(libs))))

    return engines


def extract_readme_summary(root: Path) -> dict[str, Any]:
    for name in ("README.md", "readme.md", "Readme.md", "README.txt"):
        p = root / name
        if p.is_file():
            txt = read_text_safe(p, 16384)
            headings = re.findall(r"(?m)^#{1,3}\s+(.+)$", txt)[:12]
            lines = [ln.strip() for ln in txt.splitlines() if ln.strip()]
            preview = lines[:10]
            return {
                "path": str(p.relative_to(root)),
                "headings": headings,
                "preview_lines": preview,
            }
    return {"path": None, "headings": [], "preview_lines": []}


def extract_npm_scripts(root: Path) -> dict[str, str]:
    pkg = root / "package.json"
    if not pkg.is_file():
        return {}
    try:
        data = json.loads(read_text_safe(pkg, 65536))
        scripts = data.get("scripts")
        if isinstance(scripts, dict):
            return {str(k): str(v) for k, v in list(scripts.items())[:15]}
    except json.JSONDecodeError:
        pass
    return {}


def scan_repo(root: Path, max_files: int = 8000) -> dict[str, Any]:
    profiles = [c for c in PROFILE_CANDIDATES if (root / c).is_file()]
    engines = detect_engines(root)
    readme = extract_readme_summary(root)
    npm_scripts = extract_npm_scripts(root)

    docs: list[str] = []
    scenes_by_type: dict[str, list[str]] = {}
    test_files: list[str] = []
    ext_counts: dict[str, int] = {}
    scanned = 0
    truncated = False

    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = sorted(
            d for d in dirnames if d not in SKIP_DIRS and not (d.startswith(".") and d not in {".agents", ".claude"})
        )
        rel_dir = Path(dirpath).relative_to(root)
        for fname in sorted(filenames):
            scanned += 1
            if scanned > max_files:
                truncated = True
                break
            rel_path = (rel_dir / fname).as_posix() if str(rel_dir) != "." else fname
            ext = Path(fname).suffix.lower()
            if ext:
                ext_counts[ext] = ext_counts.get(ext, 0) + 1

            # Docs
            if ext in {".md", ".txt", ".rst"}:
                if (
                    len(rel_path.split("/")) <= 3
                    and (DOC_PATTERNS.search(fname) or rel_path.startswith("docs/"))
                    and not rel_path.startswith((".agents/skills/", ".claude/skills/"))
                ):
                    docs.append(rel_path)

            # Scenes / levels
            if ext in SCENE_EXTS:
                label = SCENE_EXTS[ext]
                scenes_by_type.setdefault(label, []).append(rel_path)

            # Tests / harnesses
            low = rel_path.lower()
            if (
                ("test" in low or "spec" in low or "harness" in low or "playtest" in low or "screenshot" in low)
                and ext in {".gd", ".cs", ".py", ".js", ".ts", ".rs", ".lua", ".sh", ".cpp"}
                and not low.startswith((".agents/skills/", ".claude/skills/"))
            ):
                test_files.append(rel_path)
        if truncated:
            break

    top_exts = sorted(ext_counts.items(), key=lambda kv: (-kv[1], kv[0]))[:12]
    top_dirs = sorted(
        p.name for p in root.iterdir() if p.is_dir() and p.name not in SKIP_DIRS and not p.name.startswith(".")
    )

    scene_summary = {
        label: {"count": len(paths), "samples": paths[:8]}
        for label, paths in sorted(scenes_by_type.items())
    }

    return {
        "project_root": str(root.resolve()),
        "existing_profiles": profiles,
        "detected_engines": engines,
        "readme": readme,
        "design_and_rule_docs": docs[:25],
        "scenes_and_levels": scene_summary,
        "test_and_capture_scripts": test_files[:20],
        "npm_scripts": npm_scripts,
        "top_level_dirs": top_dirs[:25],
        "top_file_extensions": dict(top_exts),
        "files_scanned": scanned,
        "scan_truncated": truncated,
    }


def print_human(info: dict[str, Any]) -> None:
    print(f"# Game Project Fingerprint: {info['project_root']}")
    print()

    engines = info["detected_engines"]
    if engines:
        eng_str = ", ".join(
            f"{e['engine']} ({e['detail']})" if e["detail"] else e["engine"] for e in engines
        )
    else:
        eng_str = "Unknown / Custom (inspect top-level dirs & extensions)"
    print(f"- **Detected Engine(s):** {eng_str}")

    profiles = info["existing_profiles"]
    print(f"- **Existing Review Profile:** {', '.join(profiles) if profiles else 'None found'}")

    readme = info["readme"]
    print(f"- **README:** {readme['path'] or 'None found'}")
    if readme["headings"]:
        print(f"  - Headings: {', '.join(readme['headings'][:8])}")

    if info["top_level_dirs"]:
        print(f"- **Top-Level Dirs:** {', '.join(info['top_level_dirs'][:15])}")

    if info["top_file_extensions"]:
        ext_str = ", ".join(f"{k}:{v}" for k, v in list(info["top_file_extensions"].items())[:10])
        print(f"- **Top Extensions:** {ext_str}")

    if info["design_and_rule_docs"]:
        print("\n## Docs & Rules Found")
        for d in info["design_and_rule_docs"][:15]:
            print(f"- {d}")

    if info["scenes_and_levels"]:
        print("\n## Scenes / Levels Found")
        for label, data in info["scenes_and_levels"].items():
            samples = ", ".join(data["samples"][:5])
            print(f"- **{label}** ({data['count']}): {samples}")

    if info["test_and_capture_scripts"]:
        print("\n## Test / Harness / Capture Scripts")
        for t in info["test_and_capture_scripts"][:15]:
            print(f"- {t}")

    if info["npm_scripts"]:
        print("\n## package.json Scripts")
        for k, v in info["npm_scripts"].items():
            print(f"- `{k}`: `{v}`")

    if info["scan_truncated"]:
        print(f"\n*(Note: scan capped at {info['files_scanned']} files.)*")


def main() -> int:
    parser = argparse.ArgumentParser(description="Detect game engine, docs, scenes, and test scripts.")
    parser.add_argument("project_root", nargs="?", default=".", help="Path to the game repository")
    parser.add_argument("--json", action="store_true", help="Output structured JSON")
    args = parser.parse_args()

    root = Path(args.project_root).resolve()
    if not root.is_dir():
        print(f"Error: directory not found: {root}", file=sys.stderr)
        return 1

    info = scan_repo(root)
    if args.json:
        print(json.dumps(info, indent=2))
    else:
        print_human(info)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
