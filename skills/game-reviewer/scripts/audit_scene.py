#!/usr/bin/env python3
"""Static Godot .tscn scene auditor for the game-reviewer skill.

Zero external dependencies (Python 3 stdlib only). Parses a Godot 4 text scene
(.tscn) and its referenced traced *_art.gd / replay_*.gd scripts to report
objective geometry, grounding, spatial pacing, scale, and structural sanity
metrics before manual visual/code review.

Usage:
    python3 -B .agents/skills/game-reviewer/scripts/audit_scene.py levels/ls_forest.tscn
    python3 -B .agents/skills/game-reviewer/scripts/audit_scene.py levels/ls_forest.tscn --json
"""

from __future__ import annotations

import argparse
import json
import math
import os
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any


# --- Calibration Constants (LITTLE SHADOW 90 px = 1.30 m) ---
WALK_SPEED_PX_S = 195.0
BOY_HEIGHT_PX = 90.0
BOY_CRAWL_MIN_PX = 48.0
BOY_JUMP_PX = 80.0
BOY_MANTLE_PX = 112.0

GROUND_GAP_WARN_PX = 4.0
OVERHANG_WARN_PX = 10.0
DEAD_CORRIDOR_WARN_PX = 1600.0
DEAD_CORRIDOR_HIGH_PX = 2200.0
CROWDED_BEAT_WARN_PX = 380.0
DITCH_MIN_DEPTH_PX = 95.0  # Must hide a 90 px standing boy below rim

WALL_MOUNTED_ART = {
    "DRAINPIPE",
    "WALL_CRACK",
    "WINDOW_OPEN",
    "WINDOW_CLOSED",
    "ANTLERS",
    "ROPE_RIG",
    "LINK_ROD",
    "CABLES",
    "TRAY",
    "TRAY_TORN",
    "LAMP",
    "SIGNAL",
    "CLOCK",
    "SIGN",
    "VENT",
    "VENTS",
    "PIPE",
    "WIRE",
    "SHELF",
    "WALLPAPER",
    "FACE",
    "GRILLE",
    "CHANDELIER",
    "PORTRAIT",
    "GAUGE",
    "HOOKS",
    "DRAWING",
    "CALENDAR",
    "TALLY",
    "LANTERN",
}

TREE_OR_LOG_ART_HINTS = (
    "PINE",
    "OAK",
    "BIRCH",
    "SPRUCE",
    "SNAG",
    "STUMP",
    "LOG",
    "FALLEN",
    "HOLLOW",
    "TREE",
)

# Scripts classified as major interactive or narrative beats for pacing analysis.
MAJOR_BEAT_SCRIPTS = {
    "shadow_replay.gd": "ShadowReplay",
    "door.gd": "Door",
    "bear_trap.gd": "BearTrap",
    "tall_shadow.gd": "TallShadow",
    "rope.gd": "Rope",
    "ls_rain_barrel.gd": "Puzzle:RainBarrel",
    "ls_teetering_pine.gd": "Puzzle:TeeteringPine",
    "ls_marsh_sluice.gd": "Puzzle:MarshSluice",
    "ls_rotten_plank.gd": "Hazard:RottenPlank",
    "ls_fire_run.gd": "Setpiece:FireRun",
    "ls_apple_ravine.gd": "Climax:AppleRavine",
    "ls_train_handbrake.gd": "Puzzle:TrainHandbrake",
    "ls_guards_van.gd": "Puzzle:GuardsVan",
    "ls_train_plunge.gd": "Setpiece:TrainPlunge",
    "ls_river_beach.gd": "Sanctuary:RiverBeach",
    "ladder.gd": "Ladder",
    "ls_sow_hollow.gd": "Encounter:SowHollow",
    "boar_ground.gd": "Encounter:Boar",
    "hunter.gd": "Encounter:Hunter",
    "dog.gd": "Encounter:Dog",
    "broken_bridge.gd": "Puzzle:BrokenBridge",
    "cage_lift.gd": "Puzzle:CageLift",
    "cable_ferry.gd": "Puzzle:CableFerry",
    "counterweight.gd": "Puzzle:Counterweight",
}

AMBIENT_BEAT_SCRIPTS = {
    "crow_flock.gd": "Ambient:CrowFlock",
    "chalk_sun.gd": "Signpost:ChalkSun",
    "dry_branch.gd": "Ambient:DryBranch",
    "pickup.gd": "Pickup",
    "throwable.gd": "Throwable",
}

# Paired components that naturally sit close to each other and should not trigger crowding.
COUPLED_PAIRS = {
    frozenset({"Door", "Puzzle:RainBarrel"}),
    frozenset({"ShadowReplay", "Door"}),
    frozenset({"ShadowReplay", "Puzzle:MarshSluice"}),
    frozenset({"Hazard:RottenPlank", "Puzzle:MarshSluice"}),
    frozenset({"Hazard:RottenPlank", "Hazard:RottenPlank"}),
    frozenset({"BearTrap", "BearTrap"}),
    frozenset({"Rope", "Setpiece:FireRun"}),
    frozenset({"ShadowReplay", "Puzzle:TrainHandbrake"}),
    frozenset({"ShadowReplay", "Obstacle:CrawlCeiling"}),
    frozenset({"ShadowReplay", "Puzzle:GuardsVan"}),
    frozenset({"ShadowReplay", "Sanctuary:RiverBeach"}),
    frozenset({"Puzzle:GuardsVan", "Setpiece:TrainPlunge"}),
    frozenset({"Setpiece:TrainPlunge", "Ladder"}),
    frozenset({"Ladder", "Ladder"}),
}


@dataclass
class SceneNode:
    name: str
    node_type: str
    parent: str
    instance_id: str | None = None
    props: dict[str, str] = field(default_factory=dict)
    world_pos: tuple[float, float] = (0.0, 0.0)
    path: str = ""


def find_project_root(scene_path: Path) -> Path:
    cur = scene_path.resolve().parent
    for _ in range(8):
        if (cur / "project.godot").exists():
            return cur
        if cur.parent == cur:
            break
        cur = cur.parent
    return Path.cwd()


def resolve_res_path(res_path: str, project_root: Path) -> Path:
    if res_path.startswith("res://"):
        return project_root / res_path[len("res://") :]
    return project_root / res_path


def parse_vec2(val: str) -> tuple[float, float] | None:
    m = re.search(r"Vector2\(\s*([-+0-9.eE]+)\s*,\s*([-+0-9.eE]+)\s*\)", val)
    if not m:
        return None
    return float(m.group(1)), float(m.group(2))


def parse_rect2(val: str) -> tuple[float, float, float, float] | None:
    m = re.search(
        r"Rect2\(\s*([-+0-9.eE]+)\s*,\s*([-+0-9.eE]+)\s*,\s*([-+0-9.eE]+)\s*,\s*([-+0-9.eE]+)\s*\)",
        val,
    )
    if not m:
        return None
    return float(m.group(1)), float(m.group(2)), float(m.group(3)), float(m.group(4))


def parse_packed_vec2(val: str) -> list[tuple[float, float]]:
    m = re.search(r"PackedVector2Array\((.*)\)", val, re.S)
    if not m:
        return []
    nums = [float(x) for x in re.findall(r"[-+]?\d*\.?\d+(?:[eE][-+]?\d+)?", m.group(1))]
    return [(nums[i], nums[i + 1]) for i in range(0, len(nums) - 1, 2)]


def parse_ext_id(val: str) -> str | None:
    m = re.search(r'ExtResource\(\s*"([^"]+)"\s*\)', val)
    return m.group(1) if m else None


def parse_string_name(val: str) -> str:
    val = val.strip()
    if val.startswith('&"') and val.endswith('"'):
        return val[2:-1]
    if val.startswith('"') and val.endswith('"'):
        return val[1:-1]
    return val


def parse_bool(val: str | None, default: bool = False) -> bool:
    if val is None:
        return default
    return val.strip().lower() == "true"


def parse_float(val: str | None, default: float = 0.0) -> float:
    if val is None:
        return default
    try:
        return float(val.strip())
    except ValueError:
        return default


def parse_tscn(path: Path) -> tuple[dict[str, dict[str, str]], list[SceneNode]]:
    ext_resources: dict[str, dict[str, str]] = {}
    nodes: list[SceneNode] = []
    current_node: SceneNode | None = None

    header_ext = re.compile(r'^\[ext_resource\s+(.*)\]$')
    header_node = re.compile(r'^\[node\s+(.*)\]$')
    attr_re = re.compile(r'(\w+)\s*=\s*(?:"([^"]*)"|ExtResource\("([^"]*)"\))')

    with path.open("r", encoding="utf-8") as fh:
        for raw_line in fh:
            line = raw_line.strip()
            if not line or line.startswith(";"):
                continue
            if line.startswith("["):
                current_node = None
                m_ext = header_ext.match(line)
                if m_ext:
                    attrs: dict[str, str] = {}
                    for k, v1, v2 in attr_re.findall(m_ext.group(1)):
                        attrs[k] = v1 if v1 != "" else v2
                    if "id" in attrs:
                        ext_resources[attrs["id"]] = attrs
                    continue
                m_node = header_node.match(line)
                if m_node:
                    attrs = {}
                    for k, v1, v2 in attr_re.findall(m_node.group(1)):
                        attrs[k] = v1 if v1 != "" else v2
                    node = SceneNode(
                        name=attrs.get("name", ""),
                        node_type=attrs.get("type", ""),
                        parent=attrs.get("parent", ""),
                        instance_id=attrs.get("instance"),
                    )
                    nodes.append(node)
                    current_node = node
                continue
            if current_node is not None and "=" in line:
                key, val = line.split("=", 1)
                current_node.props[key.strip()] = val.strip()

    # Compute full paths and accumulated world positions.
    by_path: dict[str, SceneNode] = {}
    for idx, node in enumerate(nodes):
        if idx == 0 and node.parent == "":
            node.path = "."
        elif node.parent in ("", "."):
            node.path = node.name
        else:
            node.path = f"{node.parent}/{node.name}"
        by_path[node.path] = node

    for node in nodes:
        local = parse_vec2(node.props.get("position", "")) or (0.0, 0.0)
        px, py = local
        parent_path = node.parent
        while parent_path and parent_path != ".":
            pnode = by_path.get(parent_path)
            if not pnode:
                break
            pl = parse_vec2(pnode.props.get("position", "")) or (0.0, 0.0)
            px += pl[0]
            py += pl[1]
            parent_path = pnode.parent
        node.world_pos = (px, py)

    return ext_resources, nodes


def parse_art_polygons(art_file: Path) -> dict[str, list[tuple[float, float]]]:
    """Extract const NAME: PackedVector2Array = [ Vector2(...), ... ] from *_art.gd."""
    if not art_file.exists():
        return {}
    text = art_file.read_text(encoding="utf-8")
    out: dict[str, list[tuple[float, float]]] = {}
    pattern = re.compile(
        r"const\s+([A-Z0-9_]+)\s*:\s*PackedVector2Array\s*=\s*\[(.*?)\]",
        re.S,
    )
    vec_re = re.compile(r"Vector2\(\s*([-+0-9.eE]+)\s*,\s*([-+0-9.eE]+)\s*\)")
    for name, body in pattern.findall(text):
        pts = [(float(x), float(y)) for x, y in vec_re.findall(body)]
        if pts:
            out[name] = pts
    return out


def parse_replay_bounds(replay_file: Path) -> tuple[float, float, float, float] | None:
    if not replay_file.exists():
        return None
    text = replay_file.read_text(encoding="utf-8")
    m = re.search(
        r"const\s+BOUNDS\s*:?=\s*Rect2\(\s*([-+0-9.eE]+)\s*,\s*([-+0-9.eE]+)\s*,\s*([-+0-9.eE]+)\s*,\s*([-+0-9.eE]+)\s*\)",
        text,
    )
    if not m:
        return None
    return float(m.group(1)), float(m.group(2)), float(m.group(3)), float(m.group(4))


def poly_bbox(pts: list[tuple[float, float]]) -> tuple[float, float, float, float]:
    xs = [p[0] for p in pts]
    ys = [p[1] for p in pts]
    return min(xs), min(ys), max(xs), max(ys)


def extract_upper_segments(poly: list[tuple[float, float]]) -> list[tuple[float, float, float, float]]:
    """Return left-to-right upper surface segments (x1, y1, x2, y2) of a ground Polygon2D."""
    if len(poly) < 3:
        return []
    _, min_y, _, max_y = poly_bbox(poly)
    bottom_cutoff = max_y - 40.0
    segs: list[tuple[float, float, float, float]] = []
    n = len(poly)
    for i in range(n):
        x1, y1 = poly[i]
        x2, y2 = poly[(i + 1) % n]
        # Ignore deep bottom closing edge and near-vertical side closures at bottom.
        if y1 >= bottom_cutoff and y2 >= bottom_cutoff:
            continue
        if abs(x2 - x1) < 1e-4:
            continue
        if x1 < x2:
            segs.append((x1, y1, x2, y2))
        else:
            # Check if polygon is wound CCW; keep top-facing segments with y < bottom_cutoff
            if y1 < bottom_cutoff and y2 < bottom_cutoff:
                segs.append((x2, y2, x1, y1))
    # Deduplicate overlapping segments by taking the highest (smallest y) surface later during queries.
    return segs


def ground_y_at(segments: list[tuple[float, float, float, float]], x: float) -> float | None:
    best: float | None = None
    for x1, y1, x2, y2 in segments:
        if x1 <= x <= x2 and abs(x2 - x1) > 1e-6:
            t = (x - x1) / (x2 - x1)
            y = y1 + (y2 - y1) * t
            if best is None or y < best:
                best = y
    return best


def point_in_bbox(x: float, y: float, bbox: tuple[float, float, float, float], pad: float = 0.0) -> bool:
    return (bbox[0] - pad) <= x <= (bbox[2] + pad) and (bbox[1] - pad) <= y <= (bbox[3] + pad)


def audit_scene(scene_path: Path) -> dict[str, Any]:
    project_root = find_project_root(scene_path)
    ext_res, nodes = parse_tscn(scene_path)

    def node_script_path(node: SceneNode) -> str:
        sid = parse_ext_id(node.props.get("script", ""))
        if sid and sid in ext_res:
            return ext_res[sid].get("path", "")
        return ""

    def node_instance_path(node: SceneNode) -> str:
        if node.instance_id and node.instance_id in ext_res:
            return ext_res[node.instance_id].get("path", "")
        return ""

    # 1. Extract terrain floor segments, roofs/ceilings, walls, and water.
    floor_polys: list[tuple[str, list[tuple[float, float]]]] = []
    ceiling_polys: list[tuple[str, list[tuple[float, float]], tuple[float, float, float, float]]] = []
    wall_bboxes: list[tuple[str, tuple[float, float, float, float]]] = []
    support_bboxes: list[tuple[str, tuple[float, float, float, float]]] = []
    water_spans: list[tuple[float, float]] = []
    ground_segments: list[tuple[float, float, float, float]] = []

    for node in nodes:
        script = node_script_path(node)
        if script.endswith("water.gd"):
            wx, _ = node.world_pos
            size = parse_vec2(node.props.get("size", ""))
            if size:
                water_spans.append((wx - 8.0, wx + size[0] + 8.0))
        if node.parent == "Ground" and node.node_type == "Polygon2D":
            pts = parse_packed_vec2(node.props.get("polygon", ""))
            if len(pts) < 3:
                continue
            wx, wy = node.world_pos
            wpts = [(p[0] + wx, p[1] + wy) for p in pts]
            min_x, min_y, max_x, max_y = poly_bbox(wpts)
            w, h = max_x - min_x, max_y - min_y
            lname = node.name.lower()
            if "border" in lname:
                continue
            if "roof" in lname or "ceiling" in lname or (max_y <= -10.0 and h < 140.0):
                ceiling_polys.append((node.name, wpts, (min_x, min_y, max_x, max_y)))
            elif max_y >= 150.0 and w > 120.0:
                floor_polys.append((node.name, wpts))
                ground_segments.extend(extract_upper_segments(wpts))
            else:
                # Ground obstacle / log hurdle collider
                support_bboxes.append((node.name, (min_x, min_y, max_x, max_y)))

        script = node_script_path(node)
        if script.endswith("weathered_wall.gd"):
            pts = parse_packed_vec2(node.props.get("polygon", ""))
            if len(pts) >= 3:
                wx, wy = node.world_pos
                wpts = [(p[0] + wx, p[1] + wy) for p in pts]
                wall_bboxes.append((node.name, poly_bbox(wpts)))

        if node.node_type == "Polygon2D" and node.parent != "Ground":
            pts = parse_packed_vec2(node.props.get("polygon", ""))
            if len(pts) >= 3:
                wx, wy = node.world_pos
                wpts = [(p[0] + wx, p[1] + wy) for p in pts]
                bb = poly_bbox(wpts)
                lname = node.name.lower()
                if any(k in lname for k in ("roof", "cap", "eaves", "header")):
                    ceiling_polys.append((node.name, wpts, bb))
                if any(k in lname for k in ("foundation", "piling", "wall", "window")):
                    support_bboxes.append((node.name, bb))

    # 2. Parse Silhouette nodes & check grounding/overhang.
    art_cache: dict[str, dict[str, list[tuple[float, float]]]] = {}
    silhouettes: list[dict[str, Any]] = []
    grounding_issues: list[dict[str, Any]] = []

    for node in nodes:
        if not node_script_path(node).endswith("silhouette.gd"):
            continue
        visible = parse_bool(node.props.get("visible"), default=True)
        art_name = parse_string_name(node.props.get("art", ""))
        art_id = parse_ext_id(node.props.get("art_script", ""))
        if not art_id or art_id not in ext_res or not art_name:
            continue
        art_res = ext_res[art_id].get("path", "")
        if art_res not in art_cache:
            art_cache[art_res] = parse_art_polygons(resolve_res_path(art_res, project_root))
        polys_map = art_cache[art_res]

        raw_polys: list[list[tuple[float, float]]] = []
        if art_name in polys_map:
            raw_polys.append(polys_map[art_name])
        k = 1
        while f"{art_name}_{k}" in polys_map:
            raw_polys.append(polys_map[f"{art_name}_{k}"])
            k += 1
        if not raw_polys:
            continue

        scale = parse_float(node.props.get("art_scale"), 1.0)
        flip = parse_bool(node.props.get("flip"), False)
        rot = parse_float(node.props.get("rotation"), 0.0)
        cos_r, sin_r = math.cos(rot), math.sin(rot)
        wx, wy = node.world_pos
        plane = parse_string_name(node.props.get("plane", "play"))

        world_pts: list[tuple[float, float]] = []
        for poly in raw_polys:
            for px, py in poly:
                lx = (-px if flip else px) * scale
                ly = py * scale
                rx = lx * cos_r - ly * sin_r + wx
                ry = lx * sin_r + ly * cos_r + wy
                world_pts.append((rx, ry))

        min_x, min_y, max_x, max_y = poly_bbox(world_pts)
        silhouettes.append(
            {
                "name": node.name,
                "art": art_name,
                "plane": plane,
                "visible": visible,
                "bbox": (min_x, min_y, max_x, max_y),
                "pts": world_pts,
            }
        )

    # Allow visible props to rest on another silhouette (e.g., Lantern on Table).
    sil_bboxes = [(s["name"], s["bbox"]) for s in silhouettes if s["visible"]]

    for s in silhouettes:
        if not s["visible"]:
            continue
        art_name = s["art"]
        if art_name in WALL_MOUNTED_ART:
            continue
        min_x, min_y, max_x, max_y = s["bbox"]
        cx = 0.5 * (min_x + max_x)
        cy = 0.5 * (min_y + max_y)

        # Skip details wholly inside a WeatheredWall (e.g. racks, fireplace, windows, antlers).
        inside_wall = any(point_in_bbox(cx, cy, wb, pad=6.0) and max_y <= wb[3] + 8.0 and min_y >= wb[1] - 8.0 for _, wb in wall_bboxes)
        if inside_wall and not any(h in art_name for h in TREE_OR_LOG_ART_HINTS):
            # Still check if it's a floor furniture piece sitting far above floor inside a wall?
            pass

        gy_center = ground_y_at(ground_segments, cx)
        if gy_center is None:
            continue

        # Bottom gap across the foot span (lowest points within bottom 14 px band).
        foot_pts = [p for p in s["pts"] if p[1] >= max_y - 14.0]
        if not foot_pts:
            foot_pts = [(cx, max_y)]

        foot_left = min(foot_pts, key=lambda p: p[0])
        foot_right = max(foot_pts, key=lambda p: p[0])

        # Compute gap at every foot point where ground exists.
        # Positive gap = silhouette bottom sits ABOVE ground (floating).
        foot_gaps: list[tuple[float, tuple[float, float], float]] = []
        for fp in foot_pts:
            fgy = ground_y_at(ground_segments, fp[0])
            if fgy is not None:
                foot_gaps.append((fgy - fp[1], fp, fgy))
        if not foot_gaps:
            continue

        min_gap, best_pt, best_gy = min(foot_gaps, key=lambda item: item[0])
        gy_l = ground_y_at(ground_segments, foot_left[0])
        gy_r = ground_y_at(ground_segments, foot_right[0])
        gap_l = (gy_l - foot_left[1]) if gy_l is not None else 0.0
        gap_r = (gy_r - foot_right[1]) if gy_r is not None else 0.0

        # Check if supported by another silhouette or wall/foundation polygon.
        supported_elsewhere = False
        for other_name, obb in sil_bboxes + support_bboxes:
            if other_name == s["name"]:
                continue
            if obb[0] - 4.0 <= cx <= obb[2] + 4.0 and obb[1] - 6.0 <= max_y <= obb[3] + 6.0:
                supported_elsewhere = True
                break

        # Skip chasm/gully wall liners whose upper rims attach to ground banks on both sides.
        if "GULLY" in art_name and min_gap > GROUND_GAP_WARN_PX:
            left_rim_gy = ground_y_at(ground_segments, min_x + 8.0)
            right_rim_gy = ground_y_at(ground_segments, max_x - 8.0)
            if (
                left_rim_gy is not None
                and right_rim_gy is not None
                and min_y <= left_rim_gy + 12.0
                and min_y <= right_rim_gy + 12.0
            ):
                continue

        if min_gap > GROUND_GAP_WARN_PX and not supported_elsewhere and not inside_wall:
            grounding_issues.append(
                {
                    "node": s["name"],
                    "art": art_name,
                    "plane": s["plane"],
                    "x": round(best_pt[0], 1),
                    "bottom_y": round(best_pt[1], 1),
                    "ground_y": round(best_gy, 1),
                    "gap_px": round(min_gap, 1),
                    "kind": "floating_base",
                    "detail": (
                        f"Entire foot floats >= {min_gap:.1f} px above ground "
                        f"(closest bottom y={best_pt[1]:.1f} vs ground y={best_gy:.1f})."
                    ),
                }
            )
        elif any(h in art_name for h in TREE_OR_LOG_ART_HINTS):
            worst_edge_gap = max(gap_l, gap_r)
            if worst_edge_gap > OVERHANG_WARN_PX and not supported_elsewhere:
                side = "left" if gap_l >= gap_r else "right"
                edge_pt = foot_left if side == "left" else foot_right
                edge_gy = gy_l if side == "left" else gy_r
                note = " (verify if intentional bank overhang)" if "TEETER" in art_name or "BRIDGE" in art_name else ""
                grounding_issues.append(
                    {
                        "node": s["name"],
                        "art": art_name,
                        "plane": s["plane"],
                        "x": round(edge_pt[0], 1),
                        "bottom_y": round(edge_pt[1], 1),
                        "ground_y": round(edge_gy if edge_gy is not None else 0.0, 1),
                        "gap_px": round(worst_edge_gap, 1),
                        "kind": "overhanging_root_or_end",
                        "detail": f"{side.title()} foot overhangs ground by {worst_edge_gap:.1f} px at x={edge_pt[0]:.1f}{note}.",
                    }
                )

    # 3. ShadowReplay scale, clip_rect & backing wall check.
    shadow_reports: list[dict[str, Any]] = []
    for node in nodes:
        if not node_script_path(node).endswith("shadow_replay.gd"):
            continue
        rid = parse_string_name(node.props.get("replay_id", node.name))
        scale = parse_float(node.props.get("replay_scale"), 1.0)
        clip_id = parse_ext_id(node.props.get("clip", ""))
        clip_res = ext_res[clip_id].get("path", "") if clip_id and clip_id in ext_res else ""
        bounds = parse_replay_bounds(resolve_res_path(clip_res, project_root)) if clip_res else None
        clip_rect = parse_rect2(node.props.get("clip_rect", ""))
        wx, wy = node.world_pos

        rendered_w = round(bounds[2] * scale, 1) if bounds else None
        rendered_h = round(bounds[3] * scale, 1) if bounds else None

        backing_walls = [
            wname
            for wname, wbb in wall_bboxes
            if (wbb[0] - 10.0) <= wx <= (wbb[2] + 10.0) and (wbb[1] - 10.0) <= (wy - 30.0) <= (wbb[3] + 10.0)
        ]

        flags: list[str] = []
        if clip_rect is None:
            flags.append("missing_clip_rect")
        if not backing_walls:
            flags.append("no_weathered_wall_behind")
        if rendered_h is not None:
            if rendered_h > 150.0:
                flags.append(f"oversized_height({rendered_h}px vs boy {BOY_HEIGHT_PX}px)")
            elif rendered_h < 60.0:
                flags.append(f"undersized_height({rendered_h}px)")

        shadow_reports.append(
            {
                "node": node.name,
                "replay_id": rid,
                "x": round(wx, 1),
                "y": round(wy, 1),
                "scale": scale,
                "rendered_w": rendered_w,
                "rendered_h": rendered_h,
                "has_clip_rect": clip_rect is not None,
                "clip_rect": clip_rect,
                "backing_walls": backing_walls,
                "flags": flags,
            }
        )

    # 4. Spatial Pacing Audit (major beats vs ambient beats).
    major_beats: list[dict[str, Any]] = []
    ambient_beats: list[dict[str, Any]] = []
    for node in nodes:
        script = node_script_path(node)
        script_base = Path(script).name if script else ""
        inst = node_instance_path(node)
        wx, wy = node.world_pos

        if script_base in MAJOR_BEAT_SCRIPTS:
            beat_x = wx
            if abs(beat_x) < 1e-3:
                for xkey in ("fire_trigger_x", "trigger_x", "start_x", "ditch_min_x"):
                    if xkey in node.props:
                        beat_x = parse_float(node.props[xkey], beat_x)
                        break
            major_beats.append(
                {
                    "x": round(beat_x, 1),
                    "y": round(wy, 1),
                    "node": node.name,
                    "kind": MAJOR_BEAT_SCRIPTS[script_base],
                }
            )
        elif inst.endswith("crate.tscn"):
            major_beats.append({"x": round(wx, 1), "y": round(wy, 1), "node": node.name, "kind": "Crate"})
        elif script_base in AMBIENT_BEAT_SCRIPTS:
            ambient_beats.append(
                {
                    "x": round(wx, 1),
                    "y": round(wy, 1),
                    "node": node.name,
                    "kind": AMBIENT_BEAT_SCRIPTS[script_base],
                }
            )
        elif node.parent == "Ground" and "ceiling" in node.name.lower():
            pts = parse_packed_vec2(node.props.get("polygon", ""))
            if pts:
                min_x, min_y, max_x, max_y = poly_bbox(pts)
                major_beats.append(
                    {
                        "x": round(0.5 * (min_x + max_x), 1),
                        "y": round(max_y, 1),
                        "node": node.name,
                        "kind": "Obstacle:CrawlCeiling",
                    }
                )
        elif node.parent == "Ground" and "log" in node.name.lower():
            pts = parse_packed_vec2(node.props.get("polygon", ""))
            if pts:
                min_x, min_y, max_x, max_y = poly_bbox(pts)
                major_beats.append(
                    {
                        "x": round(0.5 * (min_x + max_x), 1),
                        "y": round(min_y, 1),
                        "node": node.name,
                        "kind": "Obstacle:LogHurdle",
                    }
                )

    major_beats.sort(key=lambda b: b["x"])
    ambient_beats.sort(key=lambda b: b["x"])

    dead_corridors: list[dict[str, Any]] = []
    crowded_pairs: list[dict[str, Any]] = []
    for i in range(1, len(major_beats)):
        prev_b = major_beats[i - 1]
        cur_b = major_beats[i]
        dx = round(cur_b["x"] - prev_b["x"], 1)
        walk_s = round(dx / WALK_SPEED_PX_S, 1)
        if dx >= DEAD_CORRIDOR_WARN_PX:
            ambient_between = [
                f"{a['node']} ({a['kind']} @ {a['x']})"
                for a in ambient_beats
                if prev_b["x"] < a["x"] < cur_b["x"]
            ]
            dead_corridors.append(
                {
                    "from": f"{prev_b['node']} @ {prev_b['x']}",
                    "to": f"{cur_b['node']} @ {cur_b['x']}",
                    "dx_px": dx,
                    "walk_seconds": walk_s,
                    "severity": "HIGH" if dx >= DEAD_CORRIDOR_HIGH_PX else "WARN",
                    "ambient_in_gap": ambient_between,
                }
            )
        elif dx < CROWDED_BEAT_WARN_PX:
            pair_kinds = frozenset({prev_b["kind"], cur_b["kind"]})
            if pair_kinds not in COUPLED_PAIRS:
                crowded_pairs.append(
                    {
                        "a": f"{prev_b['node']} ({prev_b['kind']} @ {prev_b['x']})",
                        "b": f"{cur_b['node']} ({cur_b['kind']} @ {cur_b['x']})",
                        "dx_px": dx,
                    }
                )

    # 5. Structural & Mechanical Sanity Checks.
    structural_issues: list[dict[str, Any]] = []

    # 5a. Door-to-roof vertical gaps.
    for node in nodes:
        if not node_script_path(node).endswith("door.gd"):
            continue
        wx, wy = node.world_pos
        height = parse_float(node.props.get("height"), 135.0)
        door_top_y = wy - height
        # Find lowest overhead roof/cap whose x-span covers wx (within 12 px margin).
        overhead: list[tuple[str, float]] = []
        for cname, _, cbb in ceiling_polys:
            if (cbb[0] - 12.0) <= wx <= (cbb[2] + 12.0) and cbb[3] <= door_top_y + 2.0:
                overhead.append((cname, cbb[3]))
        if overhead:
            # Closest ceiling above door_top_y has the LARGEST y (still <= door_top_y).
            cname, roof_bot_y = max(overhead, key=lambda item: item[1])
            gap = round(door_top_y - roof_bot_y, 1)
            if gap > 6.0:
                structural_issues.append(
                    {
                        "kind": "door_roof_gap",
                        "node": node.name,
                        "x": round(wx, 1),
                        "detail": (
                            f"Door top (y={door_top_y:.1f}, h={height:.0f}) leaves a {gap:.1f} px open gap "
                            f"below {cname} (bottom y={roof_bot_y:.1f}) with no header wall."
                        ),
                    }
                )

    # 5b. Crate vs. nearby upward terrain steps (redundancy check).
    for node in nodes:
        if not node_instance_path(node).endswith("crate.tscn"):
            continue
        wx, wy = node.world_pos
        base_gy = ground_y_at(ground_segments, wx)
        if base_gy is None:
            continue
        # Scan upward steps within [-350, +350] px horizontally.
        max_step_up = 0.0
        nearest_step_x = None
        for x1, y1, x2, y2 in ground_segments:
            if max(x1, x2) < wx - 350.0 or min(x1, x2) > wx + 350.0:
                continue
            step_h = base_gy - min(y1, y2)
            if step_h > max_step_up:
                max_step_up = step_h
                nearest_step_x = round(0.5 * (x1 + x2), 1)
        if 15.0 <= max_step_up <= BOY_MANTLE_PX:
            structural_issues.append(
                {
                    "kind": "potentially_redundant_crate",
                    "node": node.name,
                    "x": round(wx, 1),
                    "detail": (
                        f"Tallest nearby ledge within 350 px is {max_step_up:.1f} px (around x={nearest_step_x}), "
                        f"already within boy's jump ({BOY_JUMP_PX:.0f} px) / mantle ({BOY_MANTLE_PX:.0f} px) reach."
                    ),
                }
            )

    # 5c. Crawl ceiling clearances.
    for cname, _, cbb in ceiling_polys:
        if "ceiling" not in cname.lower():
            continue
        cx = 0.5 * (cbb[0] + cbb[2])
        gy = ground_y_at(ground_segments, cx)
        if gy is None:
            continue
        clearance = round(gy - cbb[3], 1)
        if clearance < BOY_CRAWL_MIN_PX:
            structural_issues.append(
                {
                    "kind": "crawl_clearance_too_low",
                    "node": cname,
                    "x": round(cx, 1),
                    "detail": f"Crawl clearance is only {clearance:.1f} px (< {BOY_CRAWL_MIN_PX:.0f} px minimum).",
                }
            )
        elif clearance > BOY_HEIGHT_PX - 2.0:
            structural_issues.append(
                {
                    "kind": "crawl_clearance_too_high",
                    "node": cname,
                    "x": round(cx, 1),
                    "detail": f"Crawl ceiling clearance is {clearance:.1f} px (>= boy standing {BOY_HEIGHT_PX:.0f} px).",
                }
            )

    # 5d. Narrow ditch depth check (e.g. wildfire shelter ditches vs 90 px boy height).
    for pname, pts in floor_polys:
        # Look for top-surface vertex sequences that drop steeply (> 45 px) into a flat bottom (width 50..260 px)
        # and rise back up (> 45 px).
        _, _, _, poly_max_y = poly_bbox(pts)
        top_pts = [p for p in pts if p[1] < poly_max_y - 60.0]
        for i in range(1, len(top_pts) - 2):
            p0, p1, p2, p3 = top_pts[i - 1], top_pts[i], top_pts[i + 1], top_pts[i + 2]
            drop_l = p1[1] - p0[1]
            rise_r = p2[1] - p3[1]
            width = p2[0] - p1[0]
            if drop_l >= 45.0 and rise_r >= 45.0 and 45.0 <= width <= 260.0:
                depth = round(min(drop_l, rise_r), 1)
                cx = round(0.5 * (p1[0] + p2[0]), 1)
                in_water = any(w0 <= cx <= w1 for w0, w1 in water_spans)
                if depth < DITCH_MIN_DEPTH_PX and not in_water:
                    structural_issues.append(
                        {
                            "kind": "shallow_ditch_or_pit",
                            "node": pname,
                            "x": cx,
                            "detail": (
                                f"Pit/ditch at x={p1[0]:.0f}..{p2[0]:.0f} (w={width:.0f} px) is only {depth:.1f} px deep "
                                f"(< {DITCH_MIN_DEPTH_PX:.0f} px needed to conceal a {BOY_HEIGHT_PX:.0f} px standing boy)."
                            ),
                        }
                    )

    # 5e. Water basin alignment check.
    for node in nodes:
        if not node_script_path(node).endswith("water.gd"):
            continue
        wx, wy = node.world_pos
        size = parse_vec2(node.props.get("size", ""))
        if not size:
            continue
        cx = wx + 0.5 * size[0]
        gy = ground_y_at(ground_segments, cx)
        if gy is not None:
            depth = round(gy - wy, 1)
            if depth < 12.0:
                structural_issues.append(
                    {
                        "kind": "shallow_or_misaligned_water",
                        "node": node.name,
                        "x": round(cx, 1),
                        "detail": f"Water surface y={wy:.1f} is only {depth:.1f} px above bed y={gy:.1f}.",
                    }
                )

    return {
        "scene": str(scene_path),
        "node_count": len(nodes),
        "ground_polygons": len(floor_polys),
        "silhouettes_checked": sum(1 for s in silhouettes if s["visible"]),
        "grounding_issues": grounding_issues,
        "shadow_replays": shadow_reports,
        "major_beats_count": len(major_beats),
        "dead_corridors": dead_corridors,
        "crowded_pairs": crowded_pairs,
        "structural_issues": structural_issues,
        "major_beats": major_beats,
    }


def print_human_report(report: dict[str, Any]) -> None:
    print(f"=== Static Scene Audit: {report['scene']} ===")
    print(
        f"Nodes: {report['node_count']} | Floor polygons: {report['ground_polygons']} | "
        f"Visible silhouettes: {report['silhouettes_checked']} | Major beats: {report['major_beats_count']}"
    )

    print("\n--- 1. Grounding & Overhang Issues ---")
    if not report["grounding_issues"]:
        print("  [OK] No floating visible silhouettes or overhanging tree/log feet detected.")
    else:
        for item in report["grounding_issues"]:
            print(
                f"  [FLAG] {item['node']} ({item['art']}, plane={item['plane']}) @ x={item['x']}: "
                f"{item['detail']}"
            )

    print("\n--- 2. Wall-Shadow Scale & Context ---")
    if not report["shadow_replays"]:
        print("  (No ShadowReplay nodes found.)")
    else:
        for s in report["shadow_replays"]:
            dims = f"{s['rendered_w']}x{s['rendered_h']} px" if s["rendered_h"] is not None else "unknown size"
            walls = ", ".join(s["backing_walls"]) if s["backing_walls"] else "NONE"
            status = "OK" if not s["flags"] else "FLAG: " + ", ".join(s["flags"])
            print(
                f"  [{status}] {s['node']} ({s['replay_id']}) @ ({s['x']}, {s['y']}) "
                f"scale={s['scale']} rendered={dims} clip_rect={s['has_clip_rect']} wall=[{walls}]"
            )

    print("\n--- 3. Spatial Pacing: Dead Corridors (>= 1600 px) ---")
    if not report["dead_corridors"]:
        print("  [OK] No dead corridors >= 1600 px between major beats.")
    else:
        for d in report["dead_corridors"]:
            amb = "; ".join(d["ambient_in_gap"]) if d["ambient_in_gap"] else "none"
            print(
                f"  [{d['severity']}] {d['dx_px']:.0f} px (~{d['walk_seconds']:.1f} s walk): "
                f"{d['from']}  -->  {d['to']}"
            )
            print(f"         Ambient/signposts inside gap: {amb}")

    print("\n--- 4. Spatial Pacing: Crowded Uncoupled Beats (< 380 px) ---")
    if not report["crowded_pairs"]:
        print("  [OK] No unexpectedly crowded major beat pairs.")
    else:
        for c in report["crowded_pairs"]:
            print(f"  [WARN] {c['dx_px']:.0f} px apart: {c['a']}  <->  {c['b']}")

    print("\n--- 5. Structural & Mechanical Sanity ---")
    if not report["structural_issues"]:
        print("  [OK] No structural gaps, redundant crates, bad clearances, or shallow ditches flagged.")
    else:
        for issue in report["structural_issues"]:
            print(f"  [FLAG:{issue['kind']}] {issue['node']} @ x={issue['x']}: {issue['detail']}")

    print("\n--- 6. Major Beat Timeline (by X) ---")
    prev_x = None
    for b in report["major_beats"]:
        dx_str = f"+{b['x'] - prev_x:6.0f} px" if prev_x is not None else "  start  "
        print(f"  x={b['x']:7.1f}  ({dx_str})  [{b['kind']}] {b['node']}")
        prev_x = b["x"]


def main() -> int:
    parser = argparse.ArgumentParser(description="Static Godot .tscn auditor for game-reviewer.")
    parser.add_argument("scene", help="Path to a Godot .tscn level file (e.g. levels/ls_forest.tscn)")
    parser.add_argument("--json", action="store_true", help="Output structured JSON instead of human text")
    args = parser.parse_args()

    scene_path = Path(args.scene)
    if not scene_path.exists():
        print(f"Error: scene file not found: {scene_path}", file=sys.stderr)
        return 2

    report = audit_scene(scene_path)
    if args.json:
        print(json.dumps(report, indent=2))
    else:
        print_human_report(report)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
