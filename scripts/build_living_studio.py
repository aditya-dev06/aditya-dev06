#!/usr/bin/env python3
"""
Aditya Prakash — Continuous Day / Evening / Night Living Studio SVG Generator

Generates a realistic, 60fps pure-SVG architectural studio for GitHub READMEs
featuring a continuous 32-second Day -> Golden Sunset -> Rainy Midnight -> Dawn
atmospheric cycle inside the panoramic window, automatic dusk-activated brass
desk lamp, realistic wood-grain desk, real iconic CS/AI/DevOps/Japanese book
covers, recursive L-system Git Bonsai, live ML monitor, sweeping analog clock,
and breathing desk cat.

Zero JavaScript. Zero GIF compression. Infinite vector sharpness.
"""

from __future__ import annotations

import math
import random
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import List, Tuple


ROOT = Path(__file__).resolve().parent.parent
ASSETS_DIR = ROOT / "assets"

FONT_SANS = "'Segoe UI', -apple-system, BlinkMacSystemFont, 'Helvetica Neue', Arial, sans-serif"
FONT_MONO = "ui-monospace, 'Cascadia Code', 'SF Mono', Menlo, Consolas, monospace"


def generate_bonsai(base_x: float, base_y: float, seed: int = 202606) -> Tuple[str, str]:
    rng = random.Random(seed)
    branches: List[str] = []
    leaves: List[str] = []

    trunk_col = "#4A3327"
    trunk_hi = "#6B4B3A"
    leaf_palette = ["#2B6247", "#3A7E5B", "#4F9A70", "#224D38", "#EBA3B6", "#D9A44B"]
    leaf_weights = [30, 26, 18, 12, 8, 6]

    def grow(x: float, y: float, length: float, angle_deg: float, thickness: float, depth: int) -> None:
        rad = math.radians(angle_deg)
        mid_x = x + math.cos(rad) * (length * 0.52) + rng.uniform(-2.8, 2.8)
        mid_y = y - math.sin(rad) * (length * 0.52) + rng.uniform(-1.8, 1.8)
        x2 = x + math.cos(rad) * length
        y2 = y - math.sin(rad) * length

        branches.append(
            f'<path d="M{x:.1f},{y:.1f} Q{mid_x:.1f},{mid_y:.1f} {x2:.1f},{y2:.1f}" '
            f'fill="none" stroke="{trunk_col}" stroke-width="{thickness:.2f}" stroke-linecap="round"/>'
        )
        if thickness > 2.2:
            branches.append(
                f'<path d="M{x - 0.7:.1f},{y:.1f} Q{mid_x - 0.7:.1f},{mid_y:.1f} {x2 - 0.5:.1f},{y2:.1f}" '
                f'fill="none" stroke="{trunk_hi}" stroke-width="{thickness * 0.28:.2f}" stroke-linecap="round" opacity="0.55"/>'
            )

        if depth <= 0:
            for _ in range(5):
                lx = x2 + rng.uniform(-10.5, 10.5)
                ly = y2 + rng.uniform(-6.5, 5.0)
                rx = rng.uniform(5.0, 9.2)
                ry = rng.uniform(3.2, 5.6)
                col = rng.choices(leaf_palette, weights=leaf_weights, k=1)[0]
                op = rng.uniform(0.80, 0.96)
                leaves.append(
                    f'<ellipse cx="{lx:.1f}" cy="{ly:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" '
                    f'fill="{col}" opacity="{op:.2f}"/>'
                )
            return

        grow(x2, y2, length * rng.uniform(0.68, 0.77), angle_deg + rng.uniform(22.0, 32.0), thickness * 0.68, depth - 1)
        grow(x2, y2, length * rng.uniform(0.66, 0.76), angle_deg - rng.uniform(18.0, 29.0), thickness * 0.66, depth - 1)
        if depth == 3:
            grow(mid_x, mid_y, length * 0.60, angle_deg - 42.0, thickness * 0.55, depth - 2)

    grow(base_x, base_y, 25.5, 82.0, 6.2, 4)
    return "\n        ".join(branches), "\n        ".join(leaves)


def generate_cycle_window_elements() -> Tuple[str, str, str, str]:
    """Generate procedural stars, skyline windows, rain, and sakura petals."""
    rng = random.Random(2026)

    # Stars
    stars: List[str] = []
    for i in range(44):
        sx = rng.uniform(354, 858)
        sy = rng.uniform(30, 168)
        sr = rng.uniform(0.65, 1.55)
        dur = rng.uniform(2.2, 5.4)
        delay = rng.uniform(0.0, 4.0)
        col = "#FFF3D2" if i % 5 == 0 else "#DCE9FA"
        stars.append(
            f'<circle cx="{sx:.1f}" cy="{sy:.1f}" r="{sr:.2f}" fill="{col}" '
            f'class="twinkle" style="animation-duration:{dur:.1f}s;animation-delay:{delay:.1f}s"/>'
        )

    # Distant architectural skyline + warm apartment windows (lit during evening & night)
    buildings = [
        (350, 214, 34, 62), (388, 196, 42, 80), (434, 224, 30, 52),
        (468, 202, 48, 74), (520, 218, 36, 58), (562, 188, 52, 88),
        (618, 210, 38, 66), (662, 198, 46, 78), (712, 220, 34, 56),
        (750, 192, 54, 84), (808, 212, 58, 64),
    ]
    skyline_sil: List[str] = []
    skyline_wins: List[str] = []
    for bx, by, bw, bh in buildings:
        skyline_sil.append(f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}"/>')
        for wy in range(by + 8, by + bh - 8, 10):
            for wx in range(bx + 6, bx + bw - 8, 9):
                if rng.random() < 0.35:
                    wcol = "#F7C36A" if rng.random() < 0.74 else "#9AC0EC"
                    skyline_wins.append(
                        f'<rect x="{wx}" y="{wy}" width="4" height="5" rx="0.6" '
                        f'fill="{wcol}" opacity="{rng.uniform(0.45, 0.9):.2f}"/>'
                    )

    # Night rain streaks
    rain: List[str] = []
    for _ in range(36):
        rx = rng.uniform(348, 872)
        ry = rng.uniform(-50, 110)
        rlen = rng.uniform(14, 26)
        dur = rng.uniform(0.85, 1.75)
        delay = rng.uniform(0.0, 1.7)
        rain.append(
            f'<line x1="{rx:.1f}" y1="{ry:.1f}" x2="{rx - rlen * 0.28:.1f}" y2="{ry + rlen:.1f}" '
            f'stroke="#C4DAF2" stroke-width="{rng.uniform(0.7, 1.15):.2f}" stroke-linecap="round" '
            f'class="rain-drop" style="animation-duration:{dur:.2f}s;animation-delay:-{delay:.2f}s"/>'
        )

    # Day/evening sakura petals
    petals: List[str] = []
    for i in range(18):
        px = rng.uniform(365, 862)
        py = rng.uniform(30, 185)
        dur = rng.uniform(5.2, 8.8)
        delay = rng.uniform(0.0, 6.0)
        col = "#F08DA9" if i % 2 == 0 else "#F9C0D1"
        petals.append(
            f'<ellipse cx="{px:.1f}" cy="{py:.1f}" rx="3.8" ry="2.0" fill="{col}" '
            f'class="petal-fall" style="animation-duration:{dur:.1f}s;animation-delay:-{delay:.1f}s"/>'
        )

    return (
        "\n        ".join(stars),
        "\n        ".join(skyline_sil),
        "\n        ".join(skyline_wins),
        "\n        ".join(rain) + "\n        <!-- PETALS_SPLIT -->\n        " + "\n        ".join(petals),
    )


def build_studio_cycle_svg(is_dark_host: bool) -> str:
    """
    Both variants run the full continuous 32s Day -> Evening -> Night -> Dawn cycle!
    `is_dark_host` selects the outer border & starting phase offset:
      - Dark GitHub visitors start right at Evening Dusk rolling into Rainy Night -> Dawn -> Day
      - Light GitHub visitors start right at Bright Morning rolling into Golden Sunset -> Night -> Dawn
    """
    mode = "dark" if is_dark_host else "light"
    W, H = 900, 468
    CYCLE = 32.0
    # Start Dark mode visitors at Night (t=-19s into cycle) and Light mode visitors at Morning (t=-2s)!
    # Both continuously cycle through Day -> Sunset -> Rainy Night -> Dawn!
    phase_delay = "-18.5s" if is_dark_host else "-1.5s"
    frame_border = "#253041" if is_dark_host else "#D0D7DE"

    bonsai_branches, bonsai_leaves = generate_bonsai(base_x=806.0, base_y=276.0)
    stars_svg, skyline_sil, skyline_wins, rain_petals = generate_cycle_window_elements()
    rain_svg, petals_svg = rain_petals.split("<!-- PETALS_SPLIT -->")

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Aditya Prakash — Living Day-Evening-Night Architectural Studio">
  <defs>
    <clipPath id="studio-clip-{mode}">
      <rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="14"/>
    </clipPath>
    <clipPath id="window-clip-{mode}">
      <rect x="350" y="28" width="512" height="248" rx="4"/>
    </clipPath>
    <clipPath id="screen-clip-{mode}">
      <rect x="520" y="198" width="218" height="122" rx="3"/>
    </clipPath>

    <!-- Realistic Studio Plaster Wall & Walnut Wood-Grain Desk Gradients -->
    <linearGradient id="wall-day" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#F4F0E8"/>
      <stop offset="100%" stop-color="#E6DFD2"/>
    </linearGradient>
    <linearGradient id="wall-night-tint" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#0D131E" stop-opacity="0.91"/>
      <stop offset="100%" stop-color="#151D2B" stop-opacity="0.88"/>
    </linearGradient>
    <linearGradient id="wall-sunset-tint" x1="100%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#D97A4A" stop-opacity="0.34"/>
      <stop offset="100%" stop-color="#3C2942" stop-opacity="0.46"/>
    </linearGradient>

    <!-- 3 Atmospheric Sky Gradients for Smooth Continuous Cycle -->
    <linearGradient id="sky-day" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#7BB9EA"/>
      <stop offset="55%" stop-color="#C9E4F7"/>
      <stop offset="100%" stop-color="#FBEAD0"/>
    </linearGradient>
    <linearGradient id="sky-sunset" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#28355E"/>
      <stop offset="46%" stop-color="#9A4E5A"/>
      <stop offset="80%" stop-color="#E58952"/>
      <stop offset="100%" stop-color="#F9C576"/>
    </linearGradient>
    <linearGradient id="sky-night" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#070C17"/>
      <stop offset="55%" stop-color="#121F36"/>
      <stop offset="100%" stop-color="#1F304A"/>
    </linearGradient>

    <!-- Realistic Wood-Grain Desk Surface -->
    <linearGradient id="desk-wood" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#7E563B"/>
      <stop offset="14%" stop-color="#6A462F"/>
      <stop offset="100%" stop-color="#4A2F1F"/>
    </linearGradient>
    <pattern id="wood-grain" width="180" height="24" patternUnits="userSpaceOnUse">
      <path d="M0,6 Q45,3 90,6 T180,6 M0,16 Q60,19 120,15 T180,17" fill="none" stroke="#3A2316" stroke-width="0.9" opacity="0.24"/>
      <path d="M0,11 Q50,9 100,12 T180,10" fill="none" stroke="#A67855" stroke-width="0.6" opacity="0.16"/>
    </pattern>

    <!-- Realistic Lighting Gradients -->
    <radialGradient id="sun-glow" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#FFF5C8" stop-opacity="0.82"/>
      <stop offset="45%" stop-color="#FCD27A" stop-opacity="0.28"/>
      <stop offset="100%" stop-color="#FCD27A" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="moon-glow" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#FBEBC6" stop-opacity="0.38"/>
      <stop offset="100%" stop-color="#FBEBC6" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="lamp-cone" x1="50%" y1="0%" x2="50%" y2="100%">
      <stop offset="0%" stop-color="#FFD482" stop-opacity="0.42"/>
      <stop offset="55%" stop-color="#F3B354" stop-opacity="0.14"/>
      <stop offset="100%" stop-color="#F3B354" stop-opacity="0"/>
    </linearGradient>
    <radialGradient id="desk-lamp-pool" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#F8C66D" stop-opacity="0.34"/>
      <stop offset="100%" stop-color="#F8C66D" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="screen-spill" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#6AA6E8" stop-opacity="0.22"/>
      <stop offset="100%" stop-color="#6AA6E8" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="sun-beam" x1="50%" y1="0%" x2="30%" y2="100%">
      <stop offset="0%" stop-color="#FFF4C2" stop-opacity="0.44"/>
      <stop offset="65%" stop-color="#FFF4C2" stop-opacity="0.10"/>
      <stop offset="100%" stop-color="#FFF4C2" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="glass-sheen" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.14"/>
      <stop offset="35%" stop-color="#FFFFFF" stop-opacity="0"/>
      <stop offset="65%" stop-color="#FFFFFF" stop-opacity="0.06"/>
      <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="loss-fill" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#E8AF5A" stop-opacity="0.32"/>
      <stop offset="100%" stop-color="#E8AF5A" stop-opacity="0"/>
    </linearGradient>

    <style>
      .sans {{ font-family: {FONT_SANS}; }}
      .mono {{ font-family: {FONT_MONO}; }}

      /* ===== 32s CONTINUOUS DAY -> EVENING SUNSET -> RAINY NIGHT -> DAWN CYCLE ===== */
      @keyframes sunsetPhase {{
        0%, 22%   {{ opacity: 0; }}
        34%, 46%  {{ opacity: 1; }}
        58%, 88%  {{ opacity: 0; }}
        94%       {{ opacity: 0.45; }}
        100%      {{ opacity: 0; }}
      }}
      @keyframes nightPhase {{
        0%, 38%   {{ opacity: 0; }}
        52%, 82%  {{ opacity: 1; }}
        95%, 100% {{ opacity: 0; }}
      }}
      @keyframes dayOnlyPhase {{
        0%, 30%   {{ opacity: 1; }}
        44%, 86%  {{ opacity: 0; }}
        96%, 100% {{ opacity: 1; }}
      }}
      @keyframes sunArc {{
        0%   {{ transform: translate(430px, 124px); opacity: 0.95; }}
        20%  {{ transform: translate(620px, 68px);  opacity: 1; }}
        38%  {{ transform: translate(765px, 148px); opacity: 0.95; }}
        48%  {{ transform: translate(795px, 232px); opacity: 0; }}
        90%  {{ transform: translate(390px, 224px); opacity: 0; }}
        100% {{ transform: translate(430px, 124px); opacity: 0.95; }}
      }}
      @keyframes moonArc {{
        0%, 44%  {{ transform: translate(430px, 210px); opacity: 0; }}
        56%      {{ transform: translate(585px, 92px);  opacity: 0.98; }}
        76%      {{ transform: translate(786px, 76px);  opacity: 1; }}
        88%      {{ transform: translate(835px, 148px); opacity: 0; }}
        100%     {{ transform: translate(835px, 148px); opacity: 0; }}
      }}
      @keyframes lampAutoOn {{
        0%, 40%   {{ opacity: 0; }}
        48%, 84%  {{ opacity: 1; }}
        92%, 100% {{ opacity: 0; }}
      }}
      @keyframes roomNightDim {{
        0%, 36%   {{ opacity: 0; }}
        50%, 82%  {{ opacity: 1; }}
        95%, 100% {{ opacity: 0; }}
      }}
      @keyframes textInvertDay {{
        0%, 38%   {{ opacity: 1; }}
        50%, 84%  {{ opacity: 0; }}
        94%, 100% {{ opacity: 1; }}
      }}
      @keyframes textInvertNight {{
        0%, 38%   {{ opacity: 0; }}
        50%, 84%  {{ opacity: 1; }}
        94%, 100% {{ opacity: 0; }}
      }}

      /* Environmental micro-animations */
      @keyframes rainFall {{
        0%   {{ transform: translate(0px, -20px); opacity: 0; }}
        15%  {{ opacity: 0.48; }}
        85%  {{ opacity: 0.42; }}
        100% {{ transform: translate(-76px, 285px); opacity: 0; }}
      }}
      @keyframes twinkle {{
        0%, 100% {{ opacity: 0.22; }}
        50%      {{ opacity: 0.96; }}
      }}
      @keyframes cloudDrift {{
        0%, 100% {{ transform: translateX(0px); }}
        50%      {{ transform: translateX(24px); }}
      }}
      @keyframes birdsGlide {{
        0%   {{ transform: translate(-28px, 6px); opacity: 0; }}
        15%  {{ opacity: 0.8; }}
        85%  {{ opacity: 0.8; }}
        100% {{ transform: translate(115px, -18px); opacity: 0; }}
      }}
      @keyframes petalFall {{
        0%   {{ transform: translate(0px, -14px) rotate(0deg); opacity: 0; }}
        15%  {{ opacity: 0.92; }}
        50%  {{ transform: translate(-45px, 110px) rotate(130deg); }}
        85%  {{ opacity: 0.85; }}
        100% {{ transform: translate(-96px, 240px) rotate(270deg); opacity: 0; }}
      }}
      @keyframes bonsaiSway {{
        0%, 100% {{ transform: rotate(0deg); }}
        50%      {{ transform: rotate(1.7deg); }}
      }}
      @keyframes steamRise {{
        0%   {{ transform: translateY(4px) scaleX(0.92); opacity: 0; }}
        30%  {{ opacity: 0.52; }}
        75%  {{ opacity: 0.24; }}
        100% {{ transform: translateY(-26px) scaleX(1.12); opacity: 0; }}
      }}
      @keyframes catBreathe {{
        0%, 100% {{ transform: scaleY(1); }}
        50%      {{ transform: scaleY(1.06); }}
      }}
      @keyframes tailSwish {{
        0%, 100% {{ transform: rotate(0deg); }}
        50%      {{ transform: rotate(9deg); }}
      }}
      @keyframes catBlink {{
        0%, 92%, 100% {{ transform: scaleY(1); }}
        96%           {{ transform: scaleY(0.12); }}
      }}
      @keyframes zzzFloat {{
        0%   {{ transform: translate(0px, 4px); opacity: 0; }}
        30%  {{ opacity: 0.88; }}
        100% {{ transform: translate(10px, -16px); opacity: 0; }}
      }}
      @keyframes sweepSec {{
        from {{ transform: rotate(0deg); }}
        to   {{ transform: rotate(360deg); }}
      }}
      @keyframes sweepMin {{
        from {{ transform: rotate(0deg); }}
        to   {{ transform: rotate(360deg); }}
      }}
      @keyframes cursorBlink {{
        0%, 49%  {{ opacity: 1; }}
        50%, 100% {{ opacity: 0; }}
      }}
      @keyframes codeScroll {{
        0%   {{ transform: translateY(0px); }}
        100% {{ transform: translateY(-44px); }}
      }}
      @keyframes osScene1 {{
        0%, 30%   {{ opacity: 1; }}
        34%, 96%  {{ opacity: 0; }}
        100%      {{ opacity: 1; }}
      }}
      @keyframes osScene2 {{
        0%, 31%   {{ opacity: 0; }}
        35%, 64%  {{ opacity: 1; }}
        68%, 100% {{ opacity: 0; }}
      }}
      @keyframes osScene3 {{
        0%, 65%   {{ opacity: 0; }}
        69%, 96%  {{ opacity: 1; }}
        100%      {{ opacity: 0; }}
      }}
      @keyframes snakeCrawl {{
        from {{ stroke-dashoffset: 240; }}
        to   {{ stroke-dashoffset: 0; }}
      }}
      @keyframes applePulse {{
        0%, 100% {{ r: 3.0; opacity: 1; }}
        50%      {{ r: 4.1; opacity: 0.72; }}
      }}
      @keyframes traceLoss {{
        0%   {{ stroke-dashoffset: 110; }}
        65%  {{ stroke-dashoffset: 0; }}
        100% {{ stroke-dashoffset: 0; }}
      }}
      @keyframes pulseNode {{
        0%, 100% {{ opacity: 0.35; }}
        50%      {{ opacity: 1; }}
      }}

      .os-s1       {{ animation: osScene1 18s ease-in-out infinite; }}
      .os-s2       {{ animation: osScene2 18s ease-in-out infinite; }}
      .os-s3       {{ animation: osScene3 18s ease-in-out infinite; }}
      .snake-body  {{ stroke-dasharray: 44 196; animation: snakeCrawl 4.5s linear infinite; }}
      .apple-dot   {{ animation: applePulse 1.4s ease-in-out infinite; }}

      .cy-sunset  {{ animation: sunsetPhase {CYCLE:.0f}s linear {phase_delay} infinite; }}
      .cy-night   {{ animation: nightPhase {CYCLE:.0f}s linear {phase_delay} infinite; }}
      .cy-day     {{ animation: dayOnlyPhase {CYCLE:.0f}s linear {phase_delay} infinite; }}
      .cy-sun     {{ animation: sunArc {CYCLE:.0f}s linear {phase_delay} infinite; }}
      .cy-moon    {{ animation: moonArc {CYCLE:.0f}s linear {phase_delay} infinite; }}
      .cy-lamp    {{ animation: lampAutoOn {CYCLE:.0f}s linear {phase_delay} infinite; }}
      .cy-dim     {{ animation: roomNightDim {CYCLE:.0f}s linear {phase_delay} infinite; }}
      .cy-tday    {{ animation: textInvertDay {CYCLE:.0f}s linear {phase_delay} infinite; }}
      .cy-tnight  {{ animation: textInvertNight {CYCLE:.0f}s linear {phase_delay} infinite; }}

      .rain-drop   {{ animation: rainFall linear infinite; }}
      .twinkle     {{ animation: twinkle ease-in-out infinite; }}
      .cloud-slow  {{ animation: cloudDrift 26s ease-in-out infinite; }}
      .birds-glide {{ animation: birdsGlide 14s linear infinite; }}
      .petal-fall  {{ animation: petalFall ease-in-out infinite; }}
      .bonsai-top  {{ transform-box: fill-box; transform-origin: 50% 100%; animation: bonsaiSway 6.5s ease-in-out infinite; }}
      .steam1      {{ animation: steamRise 3.6s ease-out infinite; }}
      .steam2      {{ animation: steamRise 3.6s ease-out 1.2s infinite; }}
      .steam3      {{ animation: steamRise 3.6s ease-out 2.4s infinite; }}
      .cat-chest   {{ transform-box: fill-box; transform-origin: bottom center; animation: catBreathe 4.2s ease-in-out infinite; }}
      .cat-tail    {{ transform-box: fill-box; transform-origin: left center; animation: tailSwish 4.8s ease-in-out infinite; }}
      .cat-blink   {{ transform-box: fill-box; transform-origin: center; animation: catBlink 5.2s ease-in-out infinite; }}
      .zzz1        {{ animation: zzzFloat 3.4s ease-out infinite; }}
      .zzz2        {{ animation: zzzFloat 3.4s ease-out 1.7s infinite; }}
      .clock-sec   {{ transform-box: fill-box; transform-origin: 50% 100%; animation: sweepSec 60s linear infinite; }}
      .clock-min   {{ transform-box: fill-box; transform-origin: 50% 100%; animation: sweepMin 3600s linear infinite; }}
      .cursor      {{ animation: cursorBlink 1.05s step-end infinite; }}
      .code-feed   {{ animation: codeScroll 9s linear infinite; }}
      .loss-line   {{ stroke-dasharray: 110; animation: traceLoss 5.5s ease-in-out infinite; }}
      .n-pulse1    {{ animation: pulseNode 2.2s ease-in-out infinite; }}
      .n-pulse2    {{ animation: pulseNode 2.2s ease-in-out 0.7s infinite; }}
      .n-pulse3    {{ animation: pulseNode 2.2s ease-in-out 1.4s infinite; }}
    </style>
  </defs>

  <g clip-path="url(#studio-clip-{mode})">
    <!-- ==================== BASE INTERIOR STUDIO WALL ==================== -->
    <rect x="0" y="0" width="{W}" height="352" fill="url(#wall-day)"/>
    <!-- Sunset & Midnight Atmospheric Interior Wall Tints (Syncs with Window!) -->
    <rect x="0" y="0" width="{W}" height="352" fill="url(#wall-sunset-tint)" class="cy-sunset"/>
    <rect x="0" y="0" width="{W}" height="352" fill="url(#wall-night-tint)" class="cy-dim"/>

    <!-- Subtle Architectural Wall Paneling Lines -->
    <g stroke="#8E867B" stroke-width="1" opacity="0.18">
      <line x1="88" y1="0" x2="88" y2="346"/>
      <line x1="176" y1="0" x2="176" y2="346"/>
      <line x1="264" y1="0" x2="264" y2="346"/>
    </g>

    <!-- ==================== PANORAMIC DAY -> EVENING -> NIGHT WINDOW ==================== -->
    <!-- Deep recessed timber window casing -->
    <rect x="342" y="20" width="528" height="264" rx="7" fill="#3B2E26" stroke="#5A483C" stroke-width="1.2"/>

    <g clip-path="url(#window-clip-{mode})">
      <!-- Layer A: Morning / Daytime Sky -->
      <rect x="350" y="28" width="512" height="248" fill="url(#sky-day)"/>
      <!-- Layer B: Golden Hour Evening Sunset Sky -->
      <rect x="350" y="28" width="512" height="248" fill="url(#sky-sunset)" class="cy-sunset"/>
      <!-- Layer C: Deep Starry Midnight Sky -->
      <rect x="350" y="28" width="512" height="248" fill="url(#sky-night)" class="cy-night"/>

      <!-- Arcing Sun (Morning -> High Noon -> Setting Sunset) -->
      <g class="cy-sun">
        <circle cx="0" cy="0" r="64" fill="url(#sun-glow)"/>
        <circle cx="0" cy="0" r="20" fill="#FFF7D4"/>
      </g>

      <!-- Arcing Crescent Moon & Twinkling Stars (Night Phase) -->
      <g class="cy-night">
        {stars_svg}
      </g>
      <g class="cy-moon">
        <circle cx="0" cy="0" r="34" fill="url(#moon-glow)"/>
        <path d="M 8,-15 A 16,16 0 1,0 14,12 A 12.5,12.5 0 1,1 8,-15 Z" fill="#FBEBC6"/>
      </g>

      <!-- Drifting Clouds (Day/Sunset) + Gliding Birds + Sakura Petals -->
      <g class="cy-day">
        <g class="cloud-slow" opacity="0.82">
          <path d="M 372,96 Q 396,76 426,86 Q 452,70 486,86 Q 512,84 526,98 Z" fill="#FFFFFF"/>
          <path d="M 590,124 Q 618,104 652,114 Q 680,100 712,116 Q 736,114 748,126 Z" fill="#FFFDF8" opacity="0.9"/>
        </g>
        <g class="birds-glide" stroke="#36506D" fill="none" stroke-width="1.45" stroke-linecap="round">
          <path d="M 442,84 Q 448,78 454,84 Q 460,78 466,84"/>
          <path d="M 474,72 Q 479,67 484,72 Q 489,67 494,72"/>
        </g>
        {petals_svg}
      </g>

      <!-- Distant Hills + Architectural City Skyline -->
      <path d="M 345,274 L 345,220 Q 445,196 550,218 Q 670,188 870,214 L 870,274 Z" fill="#8BA8C4" opacity="0.55"/>
      <g fill="#233246" opacity="0.85">
        {skyline_sil}
      </g>
      <!-- Warm Apartment Lights Illuminating at Dusk & Night -->
      <g class="cy-night">
        {skyline_wins}
      </g>

      <!-- Falling Parallax Night Rain -->
      <g class="cy-night">
        {rain_svg}
      </g>

      <!-- Subtle Realistic Window Glass Reflection Sheen -->
      <rect x="350" y="28" width="512" height="248" fill="url(#glass-sheen)"/>
    </g>

    <!-- Window Mullions -->
    <g stroke="#3B2E26" stroke-width="6">
      <line x1="520" y1="26" x2="520" y2="278"/>
      <line x1="692" y1="26" x2="692" y2="278"/>
      <line x1="348" y1="208" x2="864" y2="208" stroke-width="4"/>
    </g>
    <rect x="350" y="28" width="512" height="248" rx="4" fill="none" stroke="#6E5A4C" stroke-width="1" opacity="0.55"/>

    <!-- Window Sill -->
    <rect x="334" y="276" width="544" height="12" rx="2.5" fill="#593F2E"/>
    <rect x="334" y="276" width="544" height="2.5" rx="1" fill="#8C674E" opacity="0.65"/>

    <!-- ==================== L-SYSTEM BONSAI ON RIGHT WINDOWSILL ==================== -->
    <g id="git-bonsai">
      <ellipse cx="806" cy="277" rx="30" ry="4" fill="#000000" opacity="0.28"/>
      <g class="bonsai-top">
        {bonsai_branches}
        {bonsai_leaves}
      </g>
      <path d="M 780,260 L 832,260 L 825,276 L 787,276 Z" fill="#A6583E"/>
      <rect x="777" y="256" width="58" height="5.5" rx="2" fill="#C47154"/>
      <ellipse cx="806" cy="256" rx="22" ry="3.5" fill="#3B6E4C"/>
    </g>

    <!-- ==================== LEFT WALL: EDITORIAL IDENTITY (AUTO-ADAPTS DAY <-> NIGHT) ==================== -->
    <g transform="translate(32, 46)" class="cy-tday">
      <text x="0" y="0" class="mono" font-size="10" font-weight="700" fill="#A85513" letter-spacing="2.0">VIT BHOPAL · CSE (DATA SCIENCE)</text>
      <text x="0" y="48" class="sans" font-size="42" font-weight="800" fill="#131B26" letter-spacing="-1.3">Aditya</text>
      <text x="0" y="92" class="sans" font-size="42" font-weight="300" fill="#445266" letter-spacing="-1.0">Prakash</text>
      <text x="0" y="124" class="sans" font-size="13.2" fill="#465466">Building AI companions, data pipelines</text>
      <text x="0" y="143" class="sans" font-size="13.2" fill="#465466">&amp; DevOps systems — learning in public.</text>
    </g>
    <g transform="translate(32, 46)" class="cy-tnight">
      <text x="0" y="0" class="mono" font-size="10" font-weight="700" fill="#E8AF5A" letter-spacing="2.0">VIT BHOPAL · CSE (DATA SCIENCE)</text>
      <text x="0" y="48" class="sans" font-size="42" font-weight="800" fill="#F2F5F9" letter-spacing="-1.3">Aditya</text>
      <text x="0" y="92" class="sans" font-size="42" font-weight="300" fill="#A3B0C2" letter-spacing="-1.0">Prakash</text>
      <text x="0" y="124" class="sans" font-size="13.2" fill="#A3B0C2">Building AI companions, data pipelines</text>
      <text x="0" y="143" class="sans" font-size="13.2" fill="#A3B0C2">&amp; DevOps systems — learning in public.</text>
    </g>

    <!-- ==================== TIMBER WALL SHELF WITH REAL BOOK COVERS & WORKING CLOCK ==================== -->
    <g transform="translate(30, 238)">
      <!-- Working Analog Studio Wall Clock -->
      <g transform="translate(216, -6)">
        <circle cx="0" cy="0" r="22" fill="#FAF7F2" stroke="#B6843E" stroke-width="2.4"/>
        <circle cx="0" cy="0" r="18.6" fill="none" stroke="#DDD4C6" stroke-width="0.9"/>
        <g stroke="#5A5248" stroke-width="1.3" stroke-linecap="round">
          <line x1="0" y1="-15.5" x2="0" y2="-12.5"/>
          <line x1="15.5" y1="0" x2="12.5" y2="0"/>
          <line x1="0" y1="15.5" x2="0" y2="12.5"/>
          <line x1="-15.5" y1="0" x2="-12.5" y2="0"/>
        </g>
        <line x1="0" y1="0" x2="8" y2="-5" stroke="#1E242E" stroke-width="2" stroke-linecap="round"/>
        <line x1="0" y1="0" x2="0" y2="-12" stroke="#475263" stroke-width="1.35" stroke-linecap="round" class="clock-min"/>
        <line x1="0" y1="0" x2="0" y2="-14" stroke="#C85332" stroke-width="1" stroke-linecap="round" class="clock-sec"/>
        <circle cx="0" cy="0" r="2" fill="#C85332"/>
      </g>

      <!-- REAL ILLUSTRATED BOOK COVERS & SPINES ON SHELF -->
      <!-- 1. Deep Learning (Goodfellow — Navy & Gold) -->
      <g transform="translate(8, 2)">
        <rect x="0" y="0" width="18" height="44" rx="1.5" fill="#1C314D" stroke="#101E30" stroke-width="0.6"/>
        <rect x="0" y="6" width="18" height="3" fill="#D9A84E"/>
        <rect x="0" y="36" width="18" height="2" fill="#D9A84E"/>
        <text x="9" y="25" text-anchor="middle" class="mono" font-size="4.4" font-weight="700" fill="#F4E4C1" transform="rotate(-90, 9, 25)">DEEP LRNG</text>
      </g>
      <!-- 2. Fluent Python (O'Reilly — Teal & White Band) -->
      <g transform="translate(27, 6)">
        <rect x="0" y="0" width="16" height="40" rx="1.5" fill="#1D7874" stroke="#124E4B" stroke-width="0.6"/>
        <rect x="0" y="4" width="16" height="4" fill="#F8FAFC"/>
        <text x="8" y="25" text-anchor="middle" class="mono" font-size="4.3" font-weight="700" fill="#FFFFFF" transform="rotate(-90, 8, 25)">PYTHON</text>
      </g>
      <!-- 3. Designing Data-Intensive Apps (O'Reilly — Crimson) -->
      <g transform="translate(44, 0)">
        <rect x="0" y="0" width="19" height="46" rx="1.5" fill="#9E2A2B" stroke="#6B1B1C" stroke-width="0.6"/>
        <rect x="0" y="5" width="19" height="4" fill="#F7E8D0"/>
        <text x="9.5" y="27" text-anchor="middle" class="mono" font-size="4.6" font-weight="700" fill="#FFF4E6" transform="rotate(-90, 9.5, 27)">DDIA</text>
      </g>
      <!-- 4. Docker Deep Dive (Steel Blue) -->
      <g transform="translate(64, 8)">
        <rect x="0" y="0" width="16" height="38" rx="1.5" fill="#2068A8" stroke="#144470" stroke-width="0.6"/>
        <rect x="0" y="30" width="16" height="3" fill="#88C6F7"/>
        <text x="8" y="19" text-anchor="middle" class="mono" font-size="4.3" font-weight="700" fill="#EBF6FF" transform="rotate(-90, 8, 19)">DOCKER</text>
      </g>
      <!-- 5. GENKI I Japanese Textbook (Iconic Burnt Orange) -->
      <g transform="translate(81, 5)">
        <rect x="0" y="0" width="17" height="41" rx="1.5" fill="#D96B27" stroke="#9A4815" stroke-width="0.6"/>
        <rect x="0" y="5" width="17" height="5" fill="#FFF7EB"/>
        <text x="8.5" y="26" text-anchor="middle" class="mono" font-size="4.4" font-weight="700" fill="#FFF8EE" transform="rotate(-90, 8.5, 26)">GENKI I</text>
      </g>
      <!-- 6. MongoDB Definitive Guide (Emerald Green, leaning slightly) -->
      <g transform="translate(101, 10) rotate(-8, 8, 36)">
        <rect x="0" y="0" width="16" height="36" rx="1.5" fill="#2B7A4B" stroke="#1B5232" stroke-width="0.6"/>
        <rect x="0" y="4" width="16" height="3.5" fill="#E9F7EE"/>
        <text x="8" y="22" text-anchor="middle" class="mono" font-size="4.2" font-weight="700" fill="#FFFFFF" transform="rotate(-90, 8, 22)">MONGODB</text>
      </g>
      <!-- Tiny Brass Origami Accent -->
      <polygon points="146,46 156,24 166,46" fill="#C99648"/>
      <polygon points="156,24 166,46 159,46" fill="#000000" opacity="0.22"/>

      <!-- Shelf Timber Board + Shadow -->
      <rect x="0" y="46" width="256" height="8" rx="2" fill="#593F2E"/>
      <rect x="0" y="46" width="256" height="2" rx="1" fill="#8C674E" opacity="0.72"/>
      <rect x="4" y="54" width="248" height="6" fill="#000000" opacity="0.18"/>
    </g>

    <!-- ==================== REALISTIC WOOD-GRAIN STUDIO DESK ==================== -->
    <rect x="0" y="346" width="{W}" height="122" fill="url(#desk-wood)"/>
    <rect x="0" y="346" width="{W}" height="122" fill="url(#wood-grain)"/>
    <!-- Subtle night ambient darkening over desk (preserves rich walnut wood grain) -->
    <rect x="0" y="346" width="{W}" height="122" fill="#0A0E17" opacity="0.24" class="cy-dim"/>
    <!-- Desk front lip highlight -->
    <rect x="0" y="346" width="{W}" height="2.8" fill="#B58662" opacity="0.6"/>

    <!-- ==================== LEFT DESK: REAL BOOK COVER STACK + SUCCULENT + HEADPHONES ==================== -->
    <g transform="translate(34, 338)">
      <ellipse cx="64" cy="42" rx="60" ry="6.5" fill="#000000" opacity="0.34"/>
      <ellipse cx="166" cy="42" rx="34" ry="5" fill="#000000" opacity="0.30"/>

      <!-- Bottom book: Effective Modern C++ -->
      <rect x="6"  y="26" width="114" height="14" rx="2.5" fill="#2B3E58" stroke="#182536" stroke-width="0.8"/>
      <rect x="10" y="28" width="14" height="10" rx="1" fill="#D99B42"/>
      <text x="30" y="35.8" class="mono" font-size="6.0" font-weight="700" fill="#E6EEF8">EFFECTIVE MODERN C++</text>
      <!-- Middle book: Designing Data-Intensive Apps -->
      <rect x="14" y="13" width="98" height="13" rx="2.5" fill="#9E2A2B" stroke="#66191A" stroke-width="0.8"/>
      <text x="24" y="21.8" class="mono" font-size="5.8" font-weight="700" fill="#FCECD8">DATA-INTENSIVE APPS</text>
      <!-- Top book: Hands-On ML -->
      <rect x="22" y="2" width="82" height="11" rx="2.2" fill="#2B6B4F" stroke="#1A4733" stroke-width="0.8"/>
      <text x="30" y="9.8" class="mono" font-size="5.6" font-weight="700" fill="#DCF4E7">HANDS-ON ML</text>

      <!-- Ceramic Succulent Pot -->
      <g transform="translate(86, -18)">
        <path d="M 4,20 L 24,20 L 21,9 L 7,9 Z" fill="#EFE8DC"/>
        <ellipse cx="14" cy="9" rx="7" ry="4" fill="#3A7A58"/>
        <ellipse cx="10" cy="7" rx="4.5" ry="3.2" fill="#4E9970" transform="rotate(-22, 10, 7)"/>
        <ellipse cx="18" cy="7" rx="4.5" ry="3.2" fill="#4E9970" transform="rotate(22, 18, 7)"/>
        <ellipse cx="14" cy="5.5" rx="3.5" ry="3" fill="#68B589"/>
      </g>

      <!-- Studio Over-Ear Headphones -->
      <g transform="translate(138, 16)">
        <path d="M 8,22 C 6,4 48,4 46,22" fill="none" stroke="#242C3A" stroke-width="5.5" stroke-linecap="round"/>
        <path d="M 10,20 C 9,7 45,7 44,20" fill="none" stroke="#C7964D" stroke-width="1.5" stroke-linecap="round" opacity="0.85"/>
        <rect x="1"  y="16" width="12" height="17" rx="5.5" fill="#1D2430" stroke="#3D4A60" stroke-width="1"/>
        <rect x="41" y="16" width="12" height="17" rx="5.5" fill="#1D2430" stroke="#3D4A60" stroke-width="1"/>
      </g>
    </g>

    <!-- ==================== ARTICULATED BRASS DESK LAMP (AUTO-SWITCHES ON AT DUSK!) ==================== -->
    <g id="desk-lamp" transform="translate(12, 0)">
      <ellipse cx="290" cy="368" rx="28" ry="5.5" fill="#000000" opacity="0.38"/>
      <path d="M 268,367 C 268,355 312,355 312,367 Z" fill="#C4934A"/>
      <rect x="266" y="366" width="48" height="4" rx="2" fill="#8B642B"/>
      <path d="M 290,358 L 266,258 L 348,186" fill="none" stroke="#C4934A" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>
      <circle cx="266" cy="258" r="5" fill="#8B642B" stroke="#C4934A" stroke-width="1.5"/>
      <path d="M 332,174 L 368,166 L 386,192 L 332,196 Z" fill="#C4934A"/>
      <!-- Lamp Bulb Off / Warm Glowing On -->
      <ellipse cx="359" cy="194" rx="26" ry="5.5" fill="#634822"/>
      <ellipse cx="359" cy="194" rx="26" ry="5.5" fill="#FFE6A8" class="cy-lamp"/>
    </g>

    <!-- ==================== ULTRAWIDE LIVE WORKSTATION MONITOR ==================== -->
    <g id="workstation">
      <ellipse cx="629" cy="366" rx="60" ry="7" fill="#000000" opacity="0.38"/>
      <!-- Soft monitor light spill onto desk & keyboard at night -->
      <ellipse cx="629" cy="382" rx="118" ry="20" fill="url(#screen-spill)" class="cy-dim"/>
      <path d="M 616,326 L 642,326 L 648,364 L 610,364 Z" fill="#465263"/>
      <rect x="582" y="360" width="94" height="5.5" rx="2.5" fill="#5D6B80"/>

      <rect x="512" y="190" width="234" height="138" rx="8" fill="#141A24" stroke="#2D3A4F" stroke-width="1.4"/>
      <circle cx="629" cy="323" r="1.6" fill="#4ADE80"/>

      <g clip-path="url(#screen-clip-{mode})">
        <rect x="520" y="198" width="218" height="122" fill="#0D131D"/>
        <rect x="520" y="198" width="218" height="15" fill="#151E2C"/>
        <circle cx="529" cy="205.5" r="2.3" fill="#E06C75"/>
        <circle cx="537" cy="205.5" r="2.3" fill="#E5C07B"/>
        <circle cx="545" cy="205.5" r="2.3" fill="#98C379"/>
        <text x="556" y="208.5" class="mono" font-size="6.8" font-weight="700" fill="#E8AF5A">AdityaOS</text>
        <text x="602" y="208.5" class="mono" font-size="6.2" fill="#8B9BB2">Folder · Games · Shell · ML</text>

        <!-- ===== MONITOR SCENE 1: AdityaOS DESKTOP ICONS ===== -->
        <g class="os-s1" transform="translate(528, 220)">
          <!-- Row 1 -->
          <rect x="0"   y="0" width="62" height="36" rx="4" fill="#162030" stroke="#2D3D56" stroke-width="0.9"/>
          <rect x="23"  y="6" width="16" height="12" rx="2" fill="#E8AF5A"/>
          <text x="31"  y="29" text-anchor="middle" class="mono" font-size="5.6" fill="#DCE5F2">Aditya_Prakash</text>

          <rect x="70"  y="0" width="62" height="36" rx="4" fill="#1A2638" stroke="#E8AF5A" stroke-width="1.0"/>
          <path d="M 94,15 L 101,15 L 101,9 L 108,9" fill="none" stroke="#6BD48E" stroke-width="2.4" stroke-linecap="round"/>
          <circle cx="112" cy="9" r="2" fill="#E8AF5A"/>
          <text x="101" y="29" text-anchor="middle" class="mono" font-size="5.8" font-weight="700" fill="#F6C876">Snake.exe</text>

          <rect x="140" y="0" width="62" height="36" rx="4" fill="#162030" stroke="#2D3D56" stroke-width="0.9"/>
          <rect x="160" y="7" width="10" height="4" rx="1" fill="#D97757"/>
          <rect x="172" y="7" width="10" height="4" rx="1" fill="#E8AF5A"/>
          <rect x="164" y="13" width="14" height="4" rx="1" fill="#58A6FF"/>
          <text x="171" y="29" text-anchor="middle" class="mono" font-size="5.8" fill="#DCE5F2">Breakout.exe</text>

          <!-- Row 2 -->
          <rect x="0"   y="44" width="62" height="36" rx="4" fill="#162030" stroke="#2D3D56" stroke-width="0.9"/>
          <text x="31"  y="60" text-anchor="middle" class="mono" font-size="9" font-weight="800" fill="#68A8EF">X·O</text>
          <text x="31"  y="73" text-anchor="middle" class="mono" font-size="5.6" fill="#DCE5F2">Minimax_AI</text>

          <rect x="70"  y="44" width="62" height="36" rx="4" fill="#162030" stroke="#2D3D56" stroke-width="0.9"/>
          <text x="101" y="60" text-anchor="middle" class="mono" font-size="9.5" font-weight="800" fill="#98C379">&gt;_</text>
          <text x="101" y="73" text-anchor="middle" class="mono" font-size="5.8" fill="#DCE5F2">Terminal</text>

          <rect x="140" y="44" width="62" height="36" rx="4" fill="#162030" stroke="#2D3D56" stroke-width="0.9"/>
          <path d="M 158,61 Q 168,59 175,51 T 185,49" fill="none" stroke="#E8AF5A" stroke-width="1.6"/>
          <text x="171" y="73" text-anchor="middle" class="mono" font-size="5.8" fill="#DCE5F2">ML_Trainer</text>

          <text x="0" y="93" class="mono" font-size="5.5" fill="#7D90A8">● CLICK STUDIO TO PLAY GAMES IN MONITOR</text>
        </g>

        <!-- ===== MONITOR SCENE 2: LIVE SELF-PLAYING SNAKE GAME ===== -->
        <g class="os-s2" transform="translate(526, 218)">
          <rect x="0" y="0" width="206" height="96" rx="4" fill="#090E16" stroke="#233247" stroke-width="0.9"/>
          <text x="8" y="11" class="mono" font-size="6.0" font-weight="700" fill="#79D494">SNAKE.EXE · LIVE PLAY</text>
          <text x="198" y="11" text-anchor="end" class="mono" font-size="6.0" fill="#E8AF5A">SCORE: 40</text>
          <line x1="0" y1="16" x2="206" y2="16" stroke="#1B283A" stroke-width="0.8"/>
          <!-- Crisp animated snake crawling smoothly along orthogonal grid path -->
          <path d="M 18,32 L 106,32 L 106,56 L 178,56 L 178,80 L 42,80 L 42,56 L 18,56 Z" fill="none" stroke="#152130" stroke-width="0.7" stroke-dasharray="2 6"/>
          <path d="M 18,32 L 106,32 L 106,56 L 178,56 L 178,80 L 42,80 L 42,56 L 18,56 Z" fill="none" stroke="#5CC980" stroke-width="5.5" stroke-linecap="square" stroke-linejoin="miter" class="snake-body"/>
          <!-- Pulsing Golden Apples -->
          <circle cx="106" cy="32" r="3.2" fill="#E8AF5A" class="apple-dot"/>
          <circle cx="178" cy="80" r="3.2" fill="#E8AF5A" class="apple-dot" style="animation-delay:0.7s"/>
          <text x="103" y="91" text-anchor="middle" class="mono" font-size="5.3" fill="#788BA4">CLICK TO PLAY SNAKE, BREAKOUT &amp; MINIMAX AI ↗</text>
        </g>

        <!-- ===== MONITOR SCENE 3: OPEN Aditya_Prakash/ FOLDER & ML LOSS CURVE ===== -->
        <g class="os-s3" transform="translate(526, 218)">
          <!-- Left Folder Sidebar -->
          <rect x="0" y="0" width="84" height="96" rx="3" fill="#121A26"/>
          <text x="6" y="12" class="mono" font-size="5.8" font-weight="700" fill="#E8AF5A">📁 Aditya_Prakash</text>
          <rect x="4" y="18" width="76" height="12" rx="2" fill="#1C2C42"/>
          <text x="8" y="26" class="mono" font-size="5.4" fill="#93C5FD">about_me.yaml</text>
          <text x="8" y="39" class="mono" font-size="5.4" fill="#9AA9BE">projects.md</text>
          <text x="8" y="51" class="mono" font-size="5.4" fill="#9AA9BE">learning_stack</text>
          <text x="8" y="63" class="mono" font-size="5.4" fill="#9AA9BE">databases.txt</text>
          <text x="8" y="75" class="mono" font-size="5.4" fill="#9AA9BE">repo_langs.json</text>
          <text x="8" y="87" class="mono" font-size="5.4" fill="#9AA9BE">contact.vcf</text>

          <!-- Right File Preview + Live ML Loss Curve -->
          <g transform="translate(92, 6)">
            <text x="0" y="6" class="mono" font-size="5.8" font-weight="700" fill="#E8AF5A">EPOCH LOSS · 0.042</text>
            <line x1="0" y1="42" x2="108" y2="42" stroke="#28374E" stroke-width="0.9"/>
            <line x1="0" y1="12" x2="0"   y2="42" stroke="#28374E" stroke-width="0.9"/>
            <path d="M 2,16 C 22,18 32,31 54,36 C 76,39 92,40 106,41 L 106,42 L 2,42 Z" fill="url(#loss-fill)"/>
            <path d="M 2,16 C 22,18 32,31 54,36 C 76,39 92,40 106,41" fill="none" stroke="#E8AF5A" stroke-width="1.6" stroke-linecap="round" class="loss-line"/>
            <text x="0" y="57" class="mono" font-size="5.5" fill="#C7D2E2">db: MongoDB · MySQL</text>
            <text x="0" y="68" class="mono" font-size="5.5" fill="#98C379">focus: AI/ML · DevOps</text>
            <text x="0" y="79" class="mono" font-size="5.5" fill="#69A6E8">uni: VIT Bhopal CSE</text>
          </g>
        </g>
      </g>
    </g>

    <!-- Mechanical Keyboard & Mouse -->
    <g transform="translate(546, 376)">
      <ellipse cx="82" cy="18" rx="88" ry="6" fill="#000000" opacity="0.32"/>
      <polygon points="8,0 156,0 166,18 -2,18" fill="#232B38" stroke="#364152" stroke-width="1"/>
      <line x1="12" y1="5"  x2="152" y2="5"  stroke="#465366" stroke-width="2.2" stroke-dasharray="7 3"/>
      <line x1="9"  y1="10" x2="156" y2="10" stroke="#465366" stroke-width="2.2" stroke-dasharray="8 3"/>
      <line x1="34" y1="14.5" x2="128" y2="14.5" stroke="#E8AF5A" stroke-width="2" opacity="0.72"/>
      <ellipse cx="194" cy="12" rx="11" ry="6.5" fill="#2B3444" stroke="#434F63" stroke-width="1"/>
    </g>

    <!-- Steaming Ceramic Mug -->
    <g transform="translate(454, 344)">
      <ellipse cx="16" cy="36" rx="19" ry="4.5" fill="#000000" opacity="0.36"/>
      <path d="M 10,-2 Q 6,-11 12,-19 Q 17,-26 11,-34" fill="none" stroke="#F6EFE5" stroke-width="1.8" stroke-linecap="round" class="steam1"/>
      <path d="M 17,-4 Q 22,-13 16,-22 Q 11,-29 18,-36" fill="none" stroke="#F6EFE5" stroke-width="1.6" stroke-linecap="round" class="steam2"/>
      <path d="M 23,-1 Q 19,-9 24,-18 Q 28,-25 22,-32" fill="none" stroke="#F6EFE5" stroke-width="1.4" stroke-linecap="round" class="steam3"/>
      <path d="M 31,9 C 41,9 41,27 31,27" fill="none" stroke="#EFE8DC" stroke-width="3.4" stroke-linecap="round"/>
      <rect x="0" y="3" width="32" height="33" rx="5" fill="#EFE8DC"/>
      <rect x="20" y="3" width="12" height="33" rx="4" fill="#C7BCB0" opacity="0.52"/>
      <ellipse cx="16" cy="4.5" rx="15" ry="3.5" fill="#4A2E1B"/>
    </g>

    <!-- Open Sketchbook & Brass Pen -->
    <g transform="translate(332, 376)">
      <polygon points="0,12 72,0 98,26 24,38" fill="#EFE8DA" stroke="#BFA98D" stroke-width="1"/>
      <line x1="36" y1="6" x2="61" y2="32" stroke="#BFA98D" stroke-width="1"/>
      <g stroke="#7A6A58" stroke-width="0.9" opacity="0.7">
        <line x1="16" y1="14" x2="34" y2="11"/>
        <line x1="20" y1="20" x2="39" y2="17"/>
        <line x1="25" y1="26" x2="43" y2="23"/>
        <line x1="51" y1="9"  x2="68" y2="6"/>
        <line x1="56" y1="15" x2="74" y2="12"/>
      </g>
      <line x1="78" y1="32" x2="108" y2="14" stroke="#C4934A" stroke-width="2.4" stroke-linecap="round"/>
    </g>

    <!-- Living Desk Companion Cat (Awake by Day, Sleeping with zzz at Night!) -->
    <g transform="translate(784, 342)">
      <ellipse cx="42" cy="36" rx="42" ry="7" fill="#000000" opacity="0.36"/>
      <path d="M 74,28 C 92,26 98,10 86,4" fill="none" stroke="#D8B388" stroke-width="6.5" stroke-linecap="round" class="cat-tail"/>
      <g class="cat-chest">
        <ellipse cx="46" cy="23" rx="34" ry="16" fill="#D8B388"/>
        <path d="M 38,9 Q 42,15 39,20 M 48,8 Q 52,15 49,21 M 58,10 Q 61,16 58,21" fill="none" stroke="#A67E53" stroke-width="2.2" stroke-linecap="round" opacity="0.65"/>
      </g>
      <g transform="translate(0, 14)">
        <polygon points="10,-3 14,-15 21,-6" fill="#D8B388"/>
        <polygon points="12.5,-4 14.5,-11.5 18.5,-5.5" fill="#B8895C"/>
        <polygon points="27,-6 34,-15 37,-3" fill="#D8B388"/>
        <polygon points="29.5,-5.5 33.5,-11.5 35,-4" fill="#B8895C"/>
        <ellipse cx="24" cy="4" rx="15" ry="12.5" fill="#D8B388"/>
        <polygon points="22.5,6.5 25.5,6.5 24,8.2" fill="#A66253"/>
        <g stroke="#A67E53" stroke-width="0.9" opacity="0.7">
          <line x1="11" y1="6" x2="3" y2="4.5"/>
          <line x1="11" y1="8.5" x2="3" y2="9.5"/>
          <line x1="37" y1="6" x2="45" y2="4.5"/>
          <line x1="37" y1="8.5" x2="45" y2="9.5"/>
        </g>
        <!-- Awake blinking eyes during Day -->
        <g class="cy-tday">
          <g class="cat-blink">
            <circle cx="19" cy="3" r="1.9" fill="#2B2118"/>
            <circle cx="29" cy="3" r="1.9" fill="#2B2118"/>
            <circle cx="19.6" cy="2.3" r="0.6" fill="#FFFFFF"/>
            <circle cx="29.6" cy="2.3" r="0.6" fill="#FFFFFF"/>
          </g>
        </g>
        <!-- Peaceful closed eyes + floating zzz at Night -->
        <g class="cy-tnight">
          <path d="M 16,3 Q 19,6 22,3" fill="none" stroke="#4D3726" stroke-width="1.4" stroke-linecap="round"/>
          <path d="M 26,3 Q 29,6 32,3" fill="none" stroke="#4D3726" stroke-width="1.4" stroke-linecap="round"/>
          <text x="36" y="-8" class="mono zzz1" font-size="9" font-weight="700" fill="#F0BD68">z</text>
          <text x="43" y="-17" class="mono zzz2" font-size="11" font-weight="700" fill="#F0BD68">z</text>
        </g>
      </g>
    </g>

    <!-- ==================== VOLUMETRIC DAY SUNBEAMS & NIGHT LAMP CONE ==================== -->
    <g class="cy-day">
      <polygon points="620,28 858,28 572,410 340,410" fill="url(#sun-beam)" opacity="0.48"/>
      <polygon points="465,28 565,28 315,410 215,410" fill="url(#sun-beam)" opacity="0.30"/>
    </g>
    <g class="cy-lamp">
      <polygon points="350,186 256,386 530,386 390,186" fill="url(#lamp-cone)" opacity="0.95"/>
      <ellipse cx="397" cy="370" rx="154" ry="26" fill="url(#desk-lamp-pool)" opacity="0.78"/>
    </g>

    <!-- ==================== INTERACTIVE PORTAL CINEMA BAR ==================== -->
    <rect x="0" y="{H - 36}" width="{W}" height="36" fill="#14100D" opacity="0.90"/>
    <line x1="0" y1="{H - 36}" x2="{W}" y2="{H - 36}" stroke="#382A20" stroke-width="1"/>
    <text x="26" y="{H - 14.5}" class="mono" font-size="9.5" font-weight="600" fill="#B8C2D0" letter-spacing="0.9">LIVE DAY · EVENING · NIGHT CYCLE  //  REAL BOOKS · L-SYSTEM BONSAI</text>
    <g transform="translate({W - 322}, {H - 28})">
      <rect x="0" y="0" width="298" height="21" rx="5" fill="#2A1F14" stroke="#E8AF5A" stroke-opacity="0.65" stroke-width="1"/>
      <text x="149" y="13.8" text-anchor="middle" class="mono" font-size="9.3" font-weight="700" fill="#F6C876" letter-spacing="0.7">CLICK TO ENTER INTERACTIVE STUDIO &amp; GAMES ↗</text>
    </g>

    <rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="14" fill="none" stroke="{frame_border}" stroke-width="1"/>
  </g>
</svg>'''


def main() -> None:
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    for is_dark in (True, False):
        mode = "dark" if is_dark else "light"
        svg = build_studio_cycle_svg(is_dark_host=is_dark)
        ET.fromstring(svg)
        out = ASSETS_DIR / f"studio-{mode}.svg"
        out.write_text(svg, encoding="utf-8", newline="\n")
        print(f"Generated {out.name}: {len(svg):,} bytes (valid XML)")


if __name__ == "__main__":
    main()
