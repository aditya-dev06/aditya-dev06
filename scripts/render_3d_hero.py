#!/usr/bin/env python3
"""
Zero-JS 3D Software Renderer -> Pure Animated SVG Compiler
for Aditya Prakash's GitHub Profile (aditya-dev06).

Renders a mathematically exact, perspective-projected, Lambertian + Phong shaded
3D dual-sculpture directly into pure SMIL-animated SVG vector keyframes:
  - Inner Solid Core: Rotating 3D Geodesic / Icosahedron with exact back-face
    culling and real-time directional key/rim/specular lighting.
  - Outer Kinetic Cage: Counter-rotating 3D Wireframe Icosahedron + Dual
    Gyroscopic Meridian Rings + Perspective-Scaled Orbital Nodes, split cleanly
    into Back-Occluded and Front-Occluding depth layers for true 3D occlusion.
  - Horizon Field: 3D Perspective Mathematical Wave Surface (z = f(x, y, t))
    drawn strictly back-to-front with atmospheric depth fading.

Zero JavaScript. Zero GIF/video compression. Infinite vector sharpness. 60 FPS.
"""

from __future__ import annotations

import math
import xml.etree.ElementTree as ET
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List, Tuple


ROOT = Path(__file__).resolve().parent.parent
ASSETS_DIR = ROOT / "assets"

FONT_SANS = "'Segoe UI', -apple-system, BlinkMacSystemFont, 'Helvetica Neue', Arial, sans-serif"
FONT_MONO = "ui-monospace, 'Cascadia Code', 'SF Mono', Menlo, Consolas, monospace"

Vec3 = Tuple[float, float, float]


# ---------------------------------------------------------------------------
# 3D Linear Algebra Primitives
# ---------------------------------------------------------------------------
def v_sub(a: Vec3, b: Vec3) -> Vec3:
    return (a[0] - b[0], a[1] - b[1], a[2] - b[2])


def v_cross(a: Vec3, b: Vec3) -> Vec3:
    return (
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    )


def v_dot(a: Vec3, b: Vec3) -> float:
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def v_norm(a: Vec3) -> Vec3:
    m = math.sqrt(a[0] * a[0] + a[1] * a[1] + a[2] * a[2])
    if m < 1e-12:
        return (0.0, 0.0, 1.0)
    return (a[0] / m, a[1] / m, a[2] / m)


def rot_xyz(v: Vec3, ax: float, ay: float, az: float) -> Vec3:
    x, y, z = v
    # Rotate X
    cx, sx = math.cos(ax), math.sin(ax)
    y, z = y * cx - z * sx, y * sx + z * cx
    # Rotate Y
    cy, sy = math.cos(ay), math.sin(ay)
    x, z = x * cy + z * sy, -x * sy + z * cy
    # Rotate Z
    cz, sz = math.cos(az), math.sin(az)
    x, y = x * cz - y * sz, x * sz + y * cz
    return (x, y, z)


def project(v: Vec3, cx: float, cy: float, focal: float, cam_dist: float) -> Tuple[float, float, float]:
    """Perspective projection: +z is toward camera, cam is at z = +cam_dist."""
    denom = cam_dist - v[2]
    if denom < 0.25:
        denom = 0.25
    scale = focal / denom
    return (cx + v[0] * scale, cy - v[1] * scale, scale)


# ---------------------------------------------------------------------------
# Platonic Geometry: Exact Regular Icosahedron + Dual Edge Cage
# ---------------------------------------------------------------------------
def make_icosahedron(radius: float = 1.0) -> Tuple[List[Vec3], List[Tuple[int, int, int]], List[Tuple[int, int]]]:
    phi = (1.0 + math.sqrt(5.0)) / 2.0
    raw_verts = [
        (-1,  phi, 0), ( 1,  phi, 0), (-1, -phi, 0), ( 1, -phi, 0),
        ( 0, -1,  phi), ( 0,  1,  phi), ( 0, -1, -phi), ( 0,  1, -phi),
        ( phi, 0, -1), ( phi, 0,  1), (-phi, 0, -1), (-phi, 0,  1),
    ]
    verts = []
    for x, y, z in raw_verts:
        nx, ny, nz = v_norm((float(x), float(y), float(z)))
        verts.append((nx * radius, ny * radius, nz * radius))

    faces = [
        (0, 11, 5), (0, 5, 1), (0, 1, 7), (0, 7, 10), (0, 10, 11),
        (1, 5, 9), (5, 11, 4), (11, 10, 2), (10, 7, 6), (7, 1, 8),
        (3, 9, 4), (3, 4, 2), (3, 2, 6), (3, 6, 8), (3, 8, 9),
        (4, 9, 5), (2, 4, 11), (6, 2, 10), (8, 6, 7), (9, 8, 1),
    ]

    # Ensure strictly outward-facing winding order (normal dot centroid > 0)
    fixed_faces = []
    for i, j, k in faces:
        a, b, c = verts[i], verts[j], verts[k]
        n = v_cross(v_sub(b, a), v_sub(c, a))
        cent = ((a[0] + b[0] + c[0]) / 3.0, (a[1] + b[1] + c[1]) / 3.0, (a[2] + b[2] + c[2]) / 3.0)
        if v_dot(n, cent) < 0:
            fixed_faces.append((i, k, j))
        else:
            fixed_faces.append((i, j, k))

    edge_set = set()
    for i, j, k in fixed_faces:
        for u, w in ((i, j), (j, k), (k, i)):
            edge_set.add((min(u, w), max(u, w)))

    return verts, fixed_faces, sorted(edge_set)


def make_ring_segments(radius: float, segments: int, tilt_x: float, tilt_z: float) -> List[Tuple[Vec3, Vec3]]:
    pts: List[Vec3] = []
    for i in range(segments):
        ang = 2.0 * math.pi * i / segments
        p = (radius * math.cos(ang), 0.0, radius * math.sin(ang))
        pts.append(rot_xyz(p, tilt_x, 0.0, tilt_z))
    return [(pts[i], pts[(i + 1) % segments]) for i in range(segments)]


# ---------------------------------------------------------------------------
# Refined Editorial Palettes (NO Neon, Fine-Art Sculptural Contrast)
# ---------------------------------------------------------------------------
@dataclass(frozen=True)
class Palette:
    name: str
    bg: str
    ink: str
    ink_soft: str
    ink_muted: str
    hairline: str
    # 3D Material shading (RGB tuples)
    ambient: Tuple[int, int, int]
    diffuse_key: Tuple[int, int, int]
    diffuse_rim: Tuple[int, int, int]
    specular: Tuple[int, int, int]
    facet_stroke: str
    cage_front: str
    cage_back: str
    ring_gold: str
    ring_slate: str
    wave_near: str
    wave_far: str
    accent: str


PALETTES: Dict[str, Palette] = {
    "dark": Palette(
        name="dark",
        bg="#0D1117",
        ink="#F2F4F8",
        ink_soft="#9AA5B4",
        ink_muted="#5D6B7E",
        hairline="#212B38",
        # Sculpted brushed obsidian-bronze crystal catching warm champagne studio light
        ambient=(18, 24, 34),
        diffuse_key=(218, 168, 92),    # Warm champagne brass key light
        diffuse_rim=(84, 134, 198),    # Cool slate-blue rim light
        specular=(255, 245, 224),      # Crisp ivory specular glint
        facet_stroke="#2D394B",
        cage_front="#D9A85B",
        cage_back="#475569",
        ring_gold="#E2AE5E",
        ring_slate="#6488B8",
        wave_near="#C89B54",
        wave_far="#233044",
        accent="#E2AE5E",
    ),
    "light": Palette(
        name="light",
        bg="#FFFFFF",
        ink="#0F172A",
        ink_soft="#475569",
        ink_muted="#64748B",
        hairline="#E2E8F0",
        # Sculpted architectural slate & burnished bronze crystal on gallery paper
        ambient=(38, 48, 66),
        diffuse_key=(196, 134, 46),    # Burnished antique gold key light
        diffuse_rim=(58, 108, 178),    # Deep cobalt rim bounce
        specular=(255, 248, 232),      # Crisp studio highlight
        facet_stroke="#334155",
        cage_front="#B45309",
        cage_back="#94A3B8",
        ring_gold="#B45309",
        ring_slate="#2563EB",
        wave_near="#B45309",
        wave_far="#CBD5E1",
        accent="#B45309",
    ),
}


def shade_color(p: Palette, normal: Vec3) -> str:
    """Compute Lambertian + Rim + Phong specular RGB hex color for a 3D triangle."""
    key_dir = v_norm((-0.55, 0.72, 0.65))
    rim_dir = v_norm((0.75, -0.45, 0.35))
    view_dir = (0.0, 0.0, 1.0)

    ndotl = max(0.0, v_dot(normal, key_dir))
    ndotrim = max(0.0, v_dot(normal, rim_dir))

    # Blinn-Phong half-vector specular
    half_v = v_norm((key_dir[0] + view_dir[0], key_dir[1] + view_dir[1], key_dir[2] + view_dir[2]))
    spec = pow(max(0.0, v_dot(normal, half_v)), 18.0) * 0.58

    r = int(min(255, p.ambient[0] + p.diffuse_key[0] * ndotl * 0.88 + p.diffuse_rim[0] * ndotrim * 0.34 + p.specular[0] * spec))
    g = int(min(255, p.ambient[1] + p.diffuse_key[1] * ndotl * 0.88 + p.diffuse_rim[1] * ndotrim * 0.34 + p.specular[1] * spec))
    b = int(min(255, p.ambient[2] + p.diffuse_key[2] * ndotl * 0.88 + p.diffuse_rim[2] * ndotrim * 0.34 + p.specular[2] * spec))
    return f"#{r:02x}{g:02x}{b:02x}"


def lerp_hex(c1: str, c2: str, t: float) -> str:
    r1, g1, b1 = int(c1[1:3], 16), int(c1[3:5], 16), int(c1[5:7], 16)
    r2, g2, b2 = int(c2[1:3], 16), int(c2[3:5], 16), int(c2[5:7], 16)
    r = int(r1 + (r2 - r1) * t)
    g = int(g1 + (g2 - g1) * t)
    b = int(b1 + (b2 - b1) * t)
    return f"#{r:02x}{g:02x}{b:02x}"


def smoothstep(edge0: float, edge1: float, x: float) -> float:
    if x <= edge0:
        return 0.0
    if x >= edge1:
        return 1.0
    u = (x - edge0) / (edge1 - edge0)
    return u * u * (3.0 - 2.0 * u)


def fmt_pts(pts: List[Tuple[float, float]]) -> str:
    return " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)


def build_3d_hero(p: Palette) -> str:
    """
    Compile full 3D mathematical scene into a self-contained 900x400 SMIL SVG.
    """
    W, H = 900, 400
    SCX, SCY = 668.0, 178.0      # 3D Sculpture optical center
    FOCAL = 460.0
    CAM_DIST = 5.4

    N_FRAMES = 40                # 40 keyframes + wrap frame = silky 60fps via SMIL interpolation
    DUR = "12s"
    WAVE_FRAMES = 24
    WAVE_DUR = "6s"

    # Build geometries
    core_verts, core_faces, _ = make_icosahedron(radius=1.08)
    cage_verts, _, cage_edges = make_icosahedron(radius=1.60)
    ring1_segs = make_ring_segments(radius=1.98, segments=48, tilt_x=0.46, tilt_z=0.34)
    ring2_segs = make_ring_segments(radius=2.20, segments=48, tilt_x=-0.54, tilt_z=-0.40)

    # -----------------------------------------------------------------------
    # 1. Pre-compute 3D Mathematical Wave Surface (z(x,y,t)) drawn back-to-front
    # -----------------------------------------------------------------------
    wave_layers_svg: List[str] = []
    n_rows = 10
    n_cols = 22
    for row in range(n_rows):
        # Far (row=0) to Near (row=n_rows-1)
        depth_t = row / (n_rows - 1)
        z_world = -2.4 + depth_t * 3.0  # -2.4 (far) to +0.6 (near)
        stroke_col = lerp_hex(p.wave_far, p.wave_near, depth_t ** 1.35)
        stroke_op = 0.16 + depth_t * 0.42
        stroke_w = 0.65 + depth_t * 0.75

        d_frames: List[str] = []
        for f in range(WAVE_FRAMES + 1):
            phase = 2.0 * math.pi * (f % WAVE_FRAMES) / WAVE_FRAMES
            pts2d: List[Tuple[float, float]] = []
            for col in range(n_cols):
                u = (col / (n_cols - 1)) * 2.0 - 1.0  # -1..+1
                x_world = u * 4.3
                r = math.sqrt((x_world * 0.65) ** 2 + (z_world * 0.9) ** 2)
                y_wave = -1.52 + 0.20 * math.sin(2.4 * r - phase) * math.exp(-0.14 * r) + 0.06 * math.cos(1.3 * x_world + phase)
                # Tilt camera downward gently by 14 deg
                rx, ry, rz = rot_xyz((x_world, y_wave, z_world), 0.24, 0.0, 0.0)
                sx, sy, _ = project((rx, ry, rz), 618.0, 206.0, 420.0, 5.8)
                pts2d.append((sx, sy))
            d_str = "M" + f"{pts2d[0][0]:.1f},{pts2d[0][1]:.1f}" + "".join(
                f"L{x:.1f},{y:.1f}" for x, y in pts2d[1:]
            )
            d_frames.append(d_str)

        wave_layers_svg.append(
            f'<path d="{d_frames[0]}" fill="none" stroke="{stroke_col}" stroke-width="{stroke_w:.2f}" opacity="{stroke_op:.2f}">'
            f'<animate attributeName="d" dur="{WAVE_DUR}" repeatCount="indefinite" values="{";".join(d_frames)}"/>'
            f"</path>"
        )

    # -----------------------------------------------------------------------
    # 2. Pre-compute Outer Wireframe Cage + Gyroscopic Rings (Split Back/Front)
    # -----------------------------------------------------------------------
    back_cage_svg: List[str] = []
    front_cage_svg: List[str] = []

    def add_occluded_edge(
        p0_frames: List[Vec3],
        p1_frames: List[Vec3],
        color_front: str,
        color_back: str,
        w_front: float,
        w_back: float,
        op_front_max: float,
        op_back_max: float,
    ) -> None:
        d_vals: List[str] = []
        op_back: List[str] = []
        op_front: List[str] = []
        for a3, b3 in zip(p0_frames, p1_frames):
            ax, ay, _ = project(a3, SCX, SCY, FOCAL, CAM_DIST)
            bx, by, _ = project(b3, SCX, SCY, FOCAL, CAM_DIST)
            d_vals.append(f"M{ax:.1f},{ay:.1f}L{bx:.1f},{by:.1f}")
            z_mid = 0.5 * (a3[2] + b3[2])
            # Smooth crossfade across z=0 plane so edges pass seamlessly behind and in front of core
            front_w = smoothstep(-0.08, 0.08, z_mid)
            back_w = 1.0 - front_w
            # Depth cueing
            depth_boost = 0.62 + 0.38 * smoothstep(-2.2, 2.2, z_mid)
            op_front.append(f"{front_w * op_front_max * depth_boost:.2f}")
            op_back.append(f"{back_w * op_back_max * (0.55 + 0.45 * depth_boost):.2f}")

        d_joined = ";".join(d_vals)
        back_cage_svg.append(
            f'<path d="{d_vals[0]}" fill="none" stroke="{color_back}" stroke-width="{w_back:.2f}" stroke-linecap="round">'
            f'<animate attributeName="d" dur="{DUR}" repeatCount="indefinite" values="{d_joined}"/>'
            f'<animate attributeName="opacity" dur="{DUR}" repeatCount="indefinite" values="{";".join(op_back)}"/>'
            f"</path>"
        )
        front_cage_svg.append(
            f'<path d="{d_vals[0]}" fill="none" stroke="{color_front}" stroke-width="{w_front:.2f}" stroke-linecap="round">'
            f'<animate attributeName="d" dur="{DUR}" repeatCount="indefinite" values="{d_joined}"/>'
            f'<animate attributeName="opacity" dur="{DUR}" repeatCount="indefinite" values="{";".join(op_front)}"/>'
            f"</path>"
        )

    # Outer counter-rotating icosahedron wireframe cage
    cage_rot_verts: List[List[Vec3]] = []
    for f in range(N_FRAMES + 1):
        t = (f % N_FRAMES) / N_FRAMES
        ay = -2.0 * math.pi * t
        ax = 0.42 * math.sin(2.0 * math.pi * t) + 0.35
        az = 2.0 * math.pi * t * 0.0  # pure smooth multi-axis counter-spin
        cage_rot_verts.append([rot_xyz(v, ax, ay, az) for v in cage_verts])

    for u, w in cage_edges:
        p0s = [cage_rot_verts[f][u] for f in range(N_FRAMES + 1)]
        p1s = [cage_rot_verts[f][w] for f in range(N_FRAMES + 1)]
        add_occluded_edge(p0s, p1s, p.cage_front, p.cage_back, 1.05, 0.65, 0.58, 0.32)

    # Gyroscopic Ring 1 (Gold — razor-smooth 48-segment astrolabe ring)
    for seg_a, seg_b in ring1_segs:
        p0s, p1s = [], []
        for f in range(N_FRAMES + 1):
            t = (f % N_FRAMES) / N_FRAMES
            ang = 2.0 * math.pi * t
            p0s.append(rot_xyz(seg_a, 0.25 * math.sin(ang), ang, 0.15 * math.cos(ang)))
            p1s.append(rot_xyz(seg_b, 0.25 * math.sin(ang), ang, 0.15 * math.cos(ang)))
        add_occluded_edge(p0s, p1s, p.ring_gold, p.ring_gold, 1.35, 0.85, 0.88, 0.32)

    # Gyroscopic Ring 2 (Slate — counter-spinning 48-segment meridian ring)
    for seg_a, seg_b in ring2_segs:
        p0s, p1s = [], []
        for f in range(N_FRAMES + 1):
            t = (f % N_FRAMES) / N_FRAMES
            ang = -2.0 * math.pi * t
            p0s.append(rot_xyz(seg_a, 0.22 * math.cos(ang), ang, -0.20 * math.sin(ang)))
            p1s.append(rot_xyz(seg_b, 0.22 * math.cos(ang), ang, -0.20 * math.sin(ang)))
        add_occluded_edge(p0s, p1s, p.ring_slate, p.ring_slate, 1.15, 0.75, 0.72, 0.26)

    # Perspective-scaled orbital satellite nodes riding on the outer cage vertices (6 key vertices)
    for vid in (0, 2, 4, 7, 9, 11):
        cx_vals, cy_vals, r_vals, op_b, op_f = [], [], [], [], []
        for f in range(N_FRAMES + 1):
            v3 = cage_rot_verts[f][vid]
            sx, sy, sc = project(v3, SCX, SCY, FOCAL, CAM_DIST)
            cx_vals.append(f"{sx:.1f}")
            cy_vals.append(f"{sy:.1f}")
            r_vals.append(f"{max(1.4, sc * 0.032):.2f}")
            fw = smoothstep(-0.15, 0.15, v3[2])
            op_f.append(f"{fw * 0.95:.2f}")
            op_b.append(f"{(1.0 - fw) * 0.42:.2f}")
        node_col = p.ring_gold if vid in (0, 4, 9) else p.ring_slate
        back_cage_svg.append(
            f'<circle cx="{cx_vals[0]}" cy="{cy_vals[0]}" r="{r_vals[0]}" fill="{node_col}">'
            f'<animate attributeName="cx" dur="{DUR}" repeatCount="indefinite" values="{";".join(cx_vals)}"/>'
            f'<animate attributeName="cy" dur="{DUR}" repeatCount="indefinite" values="{";".join(cy_vals)}"/>'
            f'<animate attributeName="r" dur="{DUR}" repeatCount="indefinite" values="{";".join(r_vals)}"/>'
            f'<animate attributeName="opacity" dur="{DUR}" repeatCount="indefinite" values="{";".join(op_b)}"/>'
            f"</circle>"
        )
        front_cage_svg.append(
            f'<circle cx="{cx_vals[0]}" cy="{cy_vals[0]}" r="{r_vals[0]}" fill="{node_col}">'
            f'<animate attributeName="cx" dur="{DUR}" repeatCount="indefinite" values="{";".join(cx_vals)}"/>'
            f'<animate attributeName="cy" dur="{DUR}" repeatCount="indefinite" values="{";".join(cy_vals)}"/>'
            f'<animate attributeName="r" dur="{DUR}" repeatCount="indefinite" values="{";".join(r_vals)}"/>'
            f'<animate attributeName="opacity" dur="{DUR}" repeatCount="indefinite" values="{";".join(op_f)}"/>'
            f"</circle>"
        )

    # -----------------------------------------------------------------------
    # 3. Pre-compute Solid Shaded 3D Core (Exact Convex Back-Face Culling + Phong)
    # -----------------------------------------------------------------------
    core_rot_verts: List[List[Vec3]] = []
    for f in range(N_FRAMES + 1):
        t = (f % N_FRAMES) / N_FRAMES
        ay = 2.0 * math.pi * t
        ax = 2.0 * math.pi * t
        az = 0.35 * math.sin(2.0 * math.pi * t)
        core_rot_verts.append([rot_xyz(v, ax, ay, az) for v in core_verts])

    core_faces_svg: List[str] = []
    for i, j, k in core_faces:
        pts_vals: List[str] = []
        fill_vals: List[str] = []
        op_vals: List[str] = []
        for f in range(N_FRAMES + 1):
            a, b, c = core_rot_verts[f][i], core_rot_verts[f][j], core_rot_verts[f][k]
            # Exact perspective view-vector back-face test: dot(normal, cam_pos - centroid) > 0
            n = v_norm(v_cross(v_sub(b, a), v_sub(c, a)))
            cent = ((a[0] + b[0] + c[0]) / 3.0, (a[1] + b[1] + c[1]) / 3.0, (a[2] + b[2] + c[2]) / 3.0)
            to_cam = v_norm((-cent[0], -cent[1], CAM_DIST - cent[2]))
            facing = v_dot(n, to_cam)

            pa = project(a, SCX, SCY, FOCAL, CAM_DIST)
            pb = project(b, SCX, SCY, FOCAL, CAM_DIST)
            pc = project(c, SCX, SCY, FOCAL, CAM_DIST)
            pts_vals.append(fmt_pts([(pa[0], pa[1]), (pb[0], pb[1]), (pc[0], pc[1])]))
            fill_vals.append(shade_color(p, n))
            # Crisp back-face cull with ultra-tight silhouette feathering (zero z-glitch)
            op = smoothstep(0.0, 0.06, facing)
            op_vals.append(f"{op:.2f}")

        core_faces_svg.append(
            f'<polygon points="{pts_vals[0]}" fill="{fill_vals[0]}" stroke="{p.facet_stroke}" stroke-width="0.65" stroke-linejoin="round">'
            f'<animate attributeName="points" dur="{DUR}" repeatCount="indefinite" values="{";".join(pts_vals)}"/>'
            f'<animate attributeName="fill" dur="{DUR}" repeatCount="indefinite" values="{";".join(fill_vals)}"/>'
            f'<animate attributeName="opacity" dur="{DUR}" repeatCount="indefinite" values="{";".join(op_vals)}"/>'
            f"</polygon>"
        )

    # -----------------------------------------------------------------------
    # 4. Assemble Seamless Full-Bleed Architectural SVG (Matches GitHub Canvas)
    # -----------------------------------------------------------------------
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Aditya Prakash — Zero-JS 3D Vector Sculpture">
  <defs>
    <radialGradient id="halo-{p.name}" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{p.accent}" stop-opacity="0.14"/>
      <stop offset="55%" stop-color="{p.ring_slate}" stop-opacity="0.05"/>
      <stop offset="100%" stop-color="{p.bg}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="left-fade-{p.name}" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{p.bg}" stop-opacity="1"/>
      <stop offset="68%" stop-color="{p.bg}" stop-opacity="0.92"/>
      <stop offset="100%" stop-color="{p.bg}" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="rule-{p.name}" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{p.accent}"/>
      <stop offset="100%" stop-color="{p.accent}" stop-opacity="0"/>
    </linearGradient>
    <clipPath id="stage-clip-{p.name}">
      <rect x="0" y="0" width="{W}" height="{H}" rx="10"/>
    </clipPath>
    <style>
      .sans {{ font-family: {FONT_SANS}; }}
      .mono {{ font-family: {FONT_MONO}; }}
    </style>
  </defs>

  <g clip-path="url(#stage-clip-{p.name})">
    <!-- Seamless GitHub Canvas Background -->
    <rect x="0" y="0" width="{W}" height="{H}" fill="{p.bg}"/>

    <!-- Subtle Studio Key Light Radial Falloff Behind 3D Sculpture -->
    <circle cx="{SCX:.0f}" cy="{SCY:.0f}" r="220" fill="url(#halo-{p.name})"/>

    <!-- 3D Mathematical Wave Field (Back-to-Front Perspective Contours) -->
    <g id="wave-field">
      {"".join(wave_layers_svg)}
    </g>

    <!-- LAYER 1: Outer Wireframe Cage + Gyroscopic Rings (Behind Core) -->
    <g id="cage-back">
      {"".join(back_cage_svg)}
    </g>

    <!-- LAYER 2: Solid Phong-Shaded Back-Face-Culled 3D Crystal Core -->
    <g id="crystal-core">
      {"".join(core_faces_svg)}
    </g>

    <!-- LAYER 3: Outer Wireframe Cage + Gyroscopic Rings (In Front of Core) -->
    <g id="cage-front">
      {"".join(front_cage_svg)}
    </g>

    <!-- Soft Left Atmospheric Mask so Editorial Typography Reads Effortlessly -->
    <rect x="0" y="0" width="470" height="{H}" fill="url(#left-fade-{p.name})"/>

    <!-- Minimal Editorial Typography (Zero Clutter, Zero Corporate Buzzwords) -->
    <g transform="translate(28, 72)">
      <!-- Subtle Geometric AP Monogram Mark -->
      <g transform="translate(0, -14)">
        <polygon points="0,12 7,0 14,12" fill="none" stroke="{p.accent}" stroke-width="1.5" stroke-linejoin="round"/>
        <circle cx="7" cy="8.5" r="1.5" fill="{p.accent}"/>
        <text x="24" y="10.5" class="mono" font-size="11" font-weight="600" fill="{p.ink_muted}" letter-spacing="2.2">ADITYA-DEV06 · VIT BHOPAL</text>
      </g>

      <!-- Display Name -->
      <text x="0" y="68" class="sans" font-size="52" font-weight="800" fill="{p.ink}" letter-spacing="-1.6">Aditya</text>
      <text x="0" y="122" class="sans" font-size="52" font-weight="300" fill="{p.ink_soft}" letter-spacing="-1.2">Prakash</text>

      <!-- Fine Accent Rule -->
      <rect x="0" y="144" width="180" height="2" rx="1" fill="url(#rule-{p.name})"/>

      <!-- Honest, Human Bio -->
      <text x="0" y="178" class="sans" font-size="14.8" fill="{p.ink_soft}">CSE (Data Science) undergrad building</text>
      <text x="0" y="200" class="sans" font-size="14.8" fill="{p.ink_soft}">AI companions, campus software &amp; systems</text>
      <text x="0" y="222" class="sans" font-size="14.8" fill="{p.ink_soft}">that think, see, and ship.</text>

      <!-- Quiet Technical Flex Caption -->
      <text x="0" y="274" class="mono" font-size="10" fill="{p.ink_muted}" letter-spacing="1.1">AI / ML · DATA SCIENCE · DEVOPS · PROMPT ENG</text>
    </g>

    <!-- Bottom-Right Micro Engine Signature -->
    <text x="{W - 22}" y="{H - 12}" text-anchor="end" class="mono" font-size="9.5" fill="{p.ink_muted}" letter-spacing="0.9">PURE SVG 3D ENGINE · 0 BYTES JS · PHONG SHADED · 60 FPS</text>

    <!-- Ultra-Subtle Bottom Hairline -->
    <line x1="28" y1="{H - 1}" x2="{W - 28}" y2="{H - 1}" stroke="{p.hairline}" stroke-width="1"/>
  </g>
</svg>'''


def main() -> None:
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    for mode, pal in PALETTES.items():
        svg = build_3d_hero(pal)
        ET.fromstring(svg)  # Validate XML
        out = ASSETS_DIR / f"sculpture-{mode}.svg"
        out.write_text(svg, encoding="utf-8", newline="\n")
        print(f"Generated {out.name}: {len(svg):,} bytes (valid XML)")


if __name__ == "__main__":
    main()
