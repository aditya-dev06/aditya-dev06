#!/usr/bin/env python3
"""
Aditya Prakash — Living Architectural Studio Diorama Generator (aditya-dev06)

Generates a dual-world, theme-reactive, 60fps pure-SVG living environment:
  - GitHub Dark Mode  -> 2:00 AM Rainy Midnight Study (falling parallax rain,
    glowing window droplets, distant twinkling city skyline, warm tungsten desk
    lamp light cone, rising coffee steam, live ML training monitor, sweeping
    wall clock, sleeping breathing desk cat, and swaying L-System Git Bonsai).
  - GitHub Light Mode -> 8:30 AM Sunlit Golden Morning (same studio transformed
    by diagonal volumetric sunbeams, floating dust motes, drifting clouds &
    birds, falling sakura petals, awake blinking desk cat, sunlit oak desk,
    and blooming botanical bonsai).

Zero JavaScript. Zero GIF compression. Infinite vector clarity.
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


# ---------------------------------------------------------------------------
# Procedural Recursive L-System Bonsai Generator (Seeded from Aditya's Repos)
# ---------------------------------------------------------------------------
def generate_bonsai(
    base_x: float,
    base_y: float,
    is_dark: bool,
    seed: int = 202606,
) -> Tuple[str, str]:
    """
    Returns (branches_svg, foliage_svg) for an organic wind-swept bonsai tree
    whose leaf clusters subtly mirror Aditya's language palette & coding growth.
    """
    rng = random.Random(seed)
    branches: List[str] = []
    leaves: List[str] = []

    trunk_col = "#3E2B22" if is_dark else "#5C4033"
    trunk_hi = "#593F31" if is_dark else "#7A5745"

    # Leaf clusters tinted with refined botanical tones + subtle language accents
    if is_dark:
        leaf_palette = ["#2D5A43", "#3B7556", "#4D8E69", "#244736", "#C89546", "#4A78A8"]
        leaf_weights = [30, 26, 18, 14, 7, 5]
    else:
        leaf_palette = ["#2E6F4E", "#3E8E63", "#57AB78", "#23573C", "#F2A7B8", "#E6B655"]
        leaf_weights = [28, 26, 18, 10, 12, 6]  # Sakura blossoms in morning light!

    def grow(x: float, y: float, length: float, angle_deg: float, thickness: float, depth: int) -> None:
        rad = math.radians(angle_deg)
        # Organic slight curve control point
        mid_x = x + math.cos(rad) * (length * 0.52) + rng.uniform(-3.0, 3.0)
        mid_y = y - math.sin(rad) * (length * 0.52) + rng.uniform(-2.0, 2.0)
        x2 = x + math.cos(rad) * length
        y2 = y - math.sin(rad) * length

        branches.append(
            f'<path d="M{x:.1f},{y:.1f} Q{mid_x:.1f},{mid_y:.1f} {x2:.1f},{y2:.1f}" '
            f'fill="none" stroke="{trunk_col}" stroke-width="{thickness:.2f}" stroke-linecap="round"/>'
        )
        if thickness > 2.2:
            branches.append(
                f'<path d="M{x - 0.8:.1f},{y:.1f} Q{mid_x - 0.8:.1f},{mid_y:.1f} {x2 - 0.6:.1f},{y2:.1f}" '
                f'fill="none" stroke="{trunk_hi}" stroke-width="{thickness * 0.28:.2f}" stroke-linecap="round" opacity="0.55"/>'
            )

        if depth <= 0:
            # Generate lush layered canopy pad at branch tip
            for _ in range(5):
                lx = x2 + rng.uniform(-11.0, 11.0)
                ly = y2 + rng.uniform(-7.0, 5.5)
                rx = rng.uniform(5.2, 9.8)
                ry = rng.uniform(3.4, 6.0)
                col = rng.choices(leaf_palette, weights=leaf_weights, k=1)[0]
                op = rng.uniform(0.78, 0.96)
                leaves.append(
                    f'<ellipse cx="{lx:.1f}" cy="{ly:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" '
                    f'fill="{col}" opacity="{op:.2f}"/>'
                )
            return

        # Natural asymmetric bonsai branching (slight sculptural lean to the right)
        spread_l = rng.uniform(22.0, 33.0)
        spread_r = rng.uniform(18.0, 30.0)
        shrink_l = rng.uniform(0.68, 0.78)
        shrink_r = rng.uniform(0.66, 0.77)

        grow(x2, y2, length * shrink_l, angle_deg + spread_l, thickness * 0.68, depth - 1)
        grow(x2, y2, length * shrink_r, angle_deg - spread_r, thickness * 0.66, depth - 1)
        if depth == 3:
            # Add sculptural lower windswept bough
            grow(mid_x, mid_y, length * 0.62, angle_deg - 42.0, thickness * 0.56, depth - 2)

    # Start trunk with classic S-curve lean
    grow(base_x, base_y, 26.0, 82.0, 6.2, 4)
    return "\n        ".join(branches), "\n        ".join(leaves)


# ---------------------------------------------------------------------------
# Procedural Window Atmosphere (Midnight Rain vs. Golden Morning)
# ---------------------------------------------------------------------------
def generate_sky_details(is_dark: bool) -> str:
    rng = random.Random(42 if is_dark else 99)
    elems: List[str] = []

    if is_dark:
        # Twinkling stars inside window bounds (x: 345..865, y: 24..272)
        for i in range(42):
            sx = rng.uniform(352, 858)
            sy = rng.uniform(30, 168)
            sr = rng.uniform(0.65, 1.55)
            dur = rng.uniform(2.4, 5.8)
            delay = rng.uniform(0.0, 4.5)
            col = "#FFF4D6" if i % 5 == 0 else "#DCE8FA"
            elems.append(
                f'<circle cx="{sx:.1f}" cy="{sy:.1f}" r="{sr:.2f}" fill="{col}" '
                f'class="twinkle" style="animation-duration:{dur:.1f}s;animation-delay:{delay:.1f}s"/>'
            )

        # Crescent Moon (upper right sky)
        elems.append('''
        <g transform="translate(788, 76)">
          <circle cx="0" cy="0" r="34" fill="url(#moon-glow)"/>
          <path d="M 8,-15 A 16,16 0 1,0 14,12 A 12.5,12.5 0 1,1 8,-15 Z" fill="#FBEAC2"/>
        </g>''')

        # Slow drifting night clouds
        elems.append('''
        <g class="cloud-slow" opacity="0.22">
          <path d="M 380,108 Q 405,94 432,102 Q 456,88 486,101 Q 508,98 522,110 Z" fill="#5A7296"/>
          <path d="M 620,126 Q 648,112 680,120 Q 704,110 734,122 Q 755,120 768,130 Z" fill="#4C6487"/>
        </g>''')

        # Distant warm architectural city / campus skyline silhouettes with softly lit windows
        buildings = [
            (350, 212, 34, 62), (388, 194, 42, 80), (434, 224, 30, 50),
            (468, 202, 48, 72), (520, 218, 36, 56), (562, 186, 52, 88),
            (618, 210, 38, 64), (662, 198, 46, 76), (712, 220, 34, 54),
            (750, 192, 54, 82), (808, 212, 58, 62),
        ]
        for bx, by, bw, bh in buildings:
            elems.append(f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" fill="#0E1726" opacity="0.92"/>')
            # Tiny warm glowing apartment windows
            for wy in range(by + 8, by + bh - 8, 10):
                for wx in range(bx + 6, bx + bw - 8, 9):
                    if rng.random() < 0.34:
                        wcol = "#F5BE62" if rng.random() < 0.72 else "#93B8E8"
                        blink_cls = ' class="win-blink"' if rng.random() < 0.16 else ""
                        b_delay = f' style="animation-delay:{rng.uniform(0, 7):.1f}s"' if blink_cls else ""
                        elems.append(
                            f'<rect x="{wx}" y="{wy}" width="4" height="5" rx="0.6" '
                            f'fill="{wcol}" opacity="{rng.uniform(0.35, 0.85):.2f}"{blink_cls}{b_delay}/>'
                        )

        # Warm glowing fireflies floating outside in the garden dusk
        for i in range(6):
            fx = rng.uniform(390, 830)
            fy = rng.uniform(195, 258)
            dur = rng.uniform(4.5, 7.5)
            delay = rng.uniform(0.0, 4.0)
            elems.append(
                f'<circle cx="{fx:.1f}" cy="{fy:.1f}" r="2.2" fill="#F8CA69" '
                f'class="firefly" style="animation-duration:{dur:.1f}s;animation-delay:{delay:.1f}s"/>'
            )

        # Layered diagonal parallax rain streaks falling across the panoramic glass
        for i in range(38):
            rx = rng.uniform(345, 875)
            ry = rng.uniform(-60, 120)
            rlen = rng.uniform(14, 28)
            dur = rng.uniform(0.85, 1.85)
            delay = rng.uniform(0.0, 1.8)
            op = rng.uniform(0.16, 0.44)
            elems.append(
                f'<line x1="{rx:.1f}" y1="{ry:.1f}" x2="{rx - rlen * 0.28:.1f}" y2="{ry + rlen:.1f}" '
                f'stroke="#B9D2EE" stroke-width="{rng.uniform(0.7, 1.15):.2f}" stroke-linecap="round" '
                f'opacity="{op:.2f}" class="rain-drop" '
                f'style="animation-duration:{dur:.2f}s;animation-delay:-{delay:.2f}s"/>'
            )

        # Subtle condensation droplets sliding gently down the glass pane
        for i in range(9):
            dx = rng.uniform(365, 845)
            dy = rng.uniform(45, 235)
            dr = rng.uniform(1.1, 2.0)
            elems.append(
                f'<circle cx="{dx:.1f}" cy="{dy:.1f}" r="{dr:.1f}" fill="#D6E6F8" opacity="0.28"/>'
            )
    else:
        # MORNING SUN & WARM RADIANCE
        elems.append('''
        <g transform="translate(780, 84)">
          <circle cx="0" cy="0" r="68" fill="url(#sun-glow)"/>
          <circle cx="0" cy="0" r="22" fill="#FFF7D6" opacity="0.96"/>
        </g>''')

        # Soft architectural morning clouds drifting lazily
        elems.append('''
        <g class="cloud-slow" opacity="0.82">
          <path d="M 372,96 Q 396,76 426,86 Q 452,70 486,86 Q 512,84 526,98 Z" fill="#FFFFFF"/>
          <path d="M 590,124 Q 618,104 652,114 Q 680,100 712,116 Q 736,114 748,126 Z" fill="#FFFDF8" opacity="0.9"/>
        </g>''')

        # Gliding silhouettes of morning birds crossing the sky (clearly visible)
        elems.append('''
        <g class="birds-glide" stroke="#36506D" fill="none" stroke-width="1.5" stroke-linecap="round">
          <path d="M 442,84 Q 448,78 454,84 Q 460,78 466,84"/>
          <path d="M 474,72 Q 479,67 484,72 Q 489,67 494,72"/>
          <path d="M 496,88 Q 500,84 504,88 Q 508,84 512,88"/>
        </g>''')

        # Soft sunlit distant hills & subtle campus silhouettes
        elems.append('''
        <path d="M 345,274 L 345,216 Q 430,192 520,214 Q 630,184 740,210 Q 815,194 870,208 L 870,274 Z" fill="#B5CFE6" opacity="0.72"/>
        <path d="M 345,274 L 345,234 Q 455,218 575,234 Q 715,214 870,232 L 870,274 Z" fill="#97B8D4" opacity="0.8"/>
        <g fill="#87A9C7" opacity="0.75">
          <rect x="468" y="218" width="26" height="32"/>
          <rect x="500" y="210" width="32" height="40"/>
          <rect x="692" y="214" width="28" height="36"/>
          <rect x="726" y="206" width="36" height="44"/>
          <rect x="770" y="220" width="24" height="30"/>
        </g>
        ''')

        # Drifting Sakura petals tumbling visibly across the sunny window
        for i in range(22):
            px = rng.uniform(365, 865)
            py = rng.uniform(35, 220)
            dur = rng.uniform(5.2, 9.2)
            delay = rng.uniform(0.0, 6.5)
            col = "#EE89A7" if i % 2 == 0 else "#F7AFC4"
            elems.append(
                f'<ellipse cx="{px:.1f}" cy="{py:.1f}" rx="4.0" ry="2.1" fill="{col}" '
                f'opacity="0.92" class="petal-fall" '
                f'style="animation-duration:{dur:.1f}s;animation-delay:-{delay:.1f}s"/>'
            )

    return "\n      ".join(elems)


def build_living_studio(is_dark: bool) -> str:
    mode = "dark" if is_dark else "light"
    W, H = 900, 460

    # Curated warm architectural palette (Zero Neon)
    if is_dark:
        outer_bg = "#0D1117"
        wall_top = "#131923"
        wall_bot = "#1B2230"
        wall_trim = "#242E3F"
        win_frame = "#202938"
        win_bevel = "#2E3A4F"
        sky_top = "#0A101D"
        sky_mid = "#15233A"
        sky_bot = "#23334D"
        desk_top = "#36271F"
        desk_edge = "#241913"
        desk_hi = "#543E31"
        shelf_col = "#2E221B"
        shelf_hi = "#453328"
        mon_bezel = "#141A24"
        mon_screen = "#0E141E"
        mon_border = "#283447"
        lamp_metal = "#C7964D"
        lamp_dark = "#8E662E"
        mug_col = "#E5DDD0"
        mug_shade = "#BEB2A0"
        pot_col = "#9A543B"
        pot_rim = "#B96B4E"
        cat_body = "#D8B998"
        cat_ear = "#B9936D"
        cat_stripe = "#A37E58"
        ink = "#F2F4F8"
        ink_soft = "#A7B3C4"
        ink_muted = "#6E7D91"
        accent = "#E8AF5A"
        accent_alt = "#69A6E8"
        steam_col = "#F3E6D3"
        frame_border = "#253041"
        time_label = "02:00 AM · RAINY STUDY · SWITCH TO LIGHT MODE FOR MORNING ☀"
    else:
        outer_bg = "#FFFFFF"
        wall_top = "#F5F2EB"
        wall_bot = "#EBE5DA"
        wall_trim = "#D9D1C3"
        win_frame = "#D8CFC0"
        win_bevel = "#FFFFFF"
        sky_top = "#9BC7EC"
        sky_mid = "#D6EAF8"
        sky_bot = "#FCEBD2"
        desk_top = "#C79B6E"
        desk_edge = "#9E744B"
        desk_hi = "#DFB88F"
        shelf_col = "#B7895C"
        shelf_hi = "#D4A97E"
        mon_bezel = "#242C38"
        mon_screen = "#161E2B"
        mon_border = "#394559"
        lamp_metal = "#B8843B"
        lamp_dark = "#845C25"
        mug_col = "#FFFFFF"
        mug_shade = "#DDD6CA"
        pot_col = "#B96446"
        pot_rim = "#D47D5E"
        cat_body = "#D9A977"
        cat_ear = "#B88552"
        cat_stripe = "#9F6E3E"
        ink = "#141C28"
        ink_soft = "#495668"
        ink_muted = "#6D7A8C"
        accent = "#B45309"
        accent_alt = "#1D68C4"
        steam_col = "#FFFFFF"
        frame_border = "#D0D7DE"
        time_label = "08:30 AM · GOLDEN MORNING · SWITCH TO DARK MODE FOR MIDNIGHT ☾"

    bonsai_branches, bonsai_leaves = generate_bonsai(base_x=405.0, base_y=276.0, is_dark=is_dark)
    sky_details = generate_sky_details(is_dark=is_dark)

    # Volumetric light layer: warm desk lamp cone at night vs golden sunbeams in morning
    if is_dark:
        lighting_layer = '''
    <!-- Warm Tungsten Desk Lamp Volumetric Cone -->
    <polygon points="350,186 256,378 530,378 390,186" fill="url(#lamp-cone)" opacity="0.92"/>
    <!-- Soft warm ambient bounce on desk surface -->
    <ellipse cx="397" cy="366" rx="150" ry="26" fill="url(#desk-glow)" opacity="0.72"/>'''
        cat_face = f'''
          <!-- Sleeping peacefully (closed content eyes + tiny drifting zzz) -->
          <path d="M 16,3 Q 19,6 22,3" fill="none" stroke="#4D3726" stroke-width="1.4" stroke-linecap="round"/>
          <path d="M 26,3 Q 29,6 32,3" fill="none" stroke="#4D3726" stroke-width="1.4" stroke-linecap="round"/>
          <text x="36" y="-8" class="mono zzz1" font-size="9" font-weight="700" fill="{accent}">z</text>
          <text x="43" y="-17" class="mono zzz2" font-size="11" font-weight="700" fill="{accent}">z</text>'''
    else:
        lighting_layer = '''
    <!-- Diagonal Volumetric Golden Morning Sunbeams -->
    <polygon points="620,28 858,28 572,410 340,410" fill="url(#sun-beam)" opacity="0.52"/>
    <polygon points="465,28 565,28 315,410 215,410" fill="url(#sun-beam)" opacity="0.34"/>
    <!-- Floating sunlit dust motes -->
    <g fill="#FFF9E0">
      <circle cx="485" cy="182" r="1.8" class="mote" style="animation-duration:6.5s"/>
      <circle cx="536" cy="236" r="1.4" class="mote" style="animation-duration:8.2s;animation-delay:1.4s"/>
      <circle cx="440" cy="264" r="2.0" class="mote" style="animation-duration:7.1s;animation-delay:2.8s"/>
      <circle cx="598" cy="196" r="1.5" class="mote" style="animation-duration:6.8s;animation-delay:0.8s"/>
      <circle cx="655" cy="248" r="1.7" class="mote" style="animation-duration:7.9s;animation-delay:2.1s"/>
    </g>'''
        cat_face = '''
          <!-- Awake morning cat (blinking warm curious eyes) -->
          <g class="cat-blink">
            <circle cx="19" cy="3" r="1.9" fill="#2B2118"/>
            <circle cx="29" cy="3" r="1.9" fill="#2B2118"/>
            <circle cx="19.6" cy="2.3" r="0.6" fill="#FFFFFF"/>
            <circle cx="29.6" cy="2.3" r="0.6" fill="#FFFFFF"/>
          </g>'''

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Aditya Prakash Living Studio — {mode} mode">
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

    <linearGradient id="wall-grad-{mode}" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="{wall_top}"/>
      <stop offset="100%" stop-color="{wall_bot}"/>
    </linearGradient>

    <linearGradient id="sky-grad-{mode}" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="{sky_top}"/>
      <stop offset="58%" stop-color="{sky_mid}"/>
      <stop offset="100%" stop-color="{sky_bot}"/>
    </linearGradient>

    <linearGradient id="desk-grad-{mode}" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="{desk_top}"/>
      <stop offset="100%" stop-color="{desk_edge}"/>
    </linearGradient>

    <radialGradient id="moon-glow" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#FBEAC2" stop-opacity="0.34"/>
      <stop offset="100%" stop-color="#FBEAC2" stop-opacity="0"/>
    </radialGradient>

    <radialGradient id="sun-glow" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#FFF5C8" stop-opacity="0.72"/>
      <stop offset="50%" stop-color="#FCE3A2" stop-opacity="0.24"/>
      <stop offset="100%" stop-color="#FCE3A2" stop-opacity="0"/>
    </radialGradient>

    <linearGradient id="lamp-cone" x1="50%" y1="0%" x2="50%" y2="100%">
      <stop offset="0%" stop-color="#FFD07B" stop-opacity="0.36"/>
      <stop offset="55%" stop-color="#F5B85A" stop-opacity="0.11"/>
      <stop offset="100%" stop-color="#F5B85A" stop-opacity="0"/>
    </linearGradient>

    <radialGradient id="desk-glow" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#F7C26B" stop-opacity="0.28"/>
      <stop offset="100%" stop-color="#F7C26B" stop-opacity="0"/>
    </radialGradient>

    <linearGradient id="sun-beam" x1="50%" y1="0%" x2="30%" y2="100%">
      <stop offset="0%" stop-color="#FFF4C2" stop-opacity="0.46"/>
      <stop offset="65%" stop-color="#FFF4C2" stop-opacity="0.12"/>
      <stop offset="100%" stop-color="#FFF4C2" stop-opacity="0"/>
    </linearGradient>

    <linearGradient id="loss-fill" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#E8AF5A" stop-opacity="0.32"/>
      <stop offset="100%" stop-color="#E8AF5A" stop-opacity="0"/>
    </linearGradient>

    <style>
      .sans {{ font-family: {FONT_SANS}; }}
      .mono {{ font-family: {FONT_MONO}; }}

      @keyframes rainFall {{
        0%   {{ transform: translate(0px, -20px); opacity: 0; }}
        15%  {{ opacity: 0.45; }}
        85%  {{ opacity: 0.4; }}
        100% {{ transform: translate(-76px, 285px); opacity: 0; }}
      }}
      @keyframes twinkle {{
        0%, 100% {{ opacity: 0.2; }}
        50%      {{ opacity: 0.95; }}
      }}
      @keyframes winBlink {{
        0%, 82%, 100% {{ opacity: 0.72; }}
        86%, 95%      {{ opacity: 0.14; }}
      }}
      @keyframes cloudDrift {{
        0%, 100% {{ transform: translateX(0px); }}
        50%      {{ transform: translateX(22px); }}
      }}
      @keyframes birdsGlide {{
        0%   {{ transform: translate(-24px, 4px); opacity: 0; }}
        15%  {{ opacity: 0.75; }}
        85%  {{ opacity: 0.75; }}
        100% {{ transform: translate(96px, -16px); opacity: 0; }}
      }}
      @keyframes petalFall {{
        0%   {{ transform: translate(0px, -16px) rotate(0deg); opacity: 0; }}
        12%  {{ opacity: 0.9; }}
        50%  {{ transform: translate(-45px, 110px) rotate(130deg); }}
        88%  {{ opacity: 0.85; }}
        100% {{ transform: translate(-95px, 245px) rotate(280deg); opacity: 0; }}
      }}
      @keyframes fireflyFloat {{
        0%, 100% {{ transform: translate(0px, 0px); opacity: 0.25; }}
        33%      {{ transform: translate(12px, -10px); opacity: 0.95; }}
        66%      {{ transform: translate(-8px, -16px); opacity: 0.55; }}
      }}
      @keyframes moteDrift {{
        0%, 100% {{ transform: translate(0px, 0px); opacity: 0.25; }}
        50%      {{ transform: translate(10px, -14px); opacity: 0.85; }}
      }}
      @keyframes bonsaiSway {{
        0%, 100% {{ transform: rotate(0deg); }}
        50%      {{ transform: rotate(1.8deg); }}
      }}
      @keyframes steamRise {{
        0%   {{ transform: translateY(4px) scaleX(0.92); opacity: 0; }}
        30%  {{ opacity: 0.48; }}
        75%  {{ opacity: 0.22; }}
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
        30%  {{ opacity: 0.85; }}
        100% {{ transform: translate(10px, -16px); opacity: 0; }}
      }}
      @keyframes sweepSec {{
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
      @keyframes traceLoss {{
        0%   {{ stroke-dashoffset: 110; }}
        65%  {{ stroke-dashoffset: 0; }}
        100% {{ stroke-dashoffset: 0; }}
      }}
      @keyframes pulseNode {{
        0%, 100% {{ opacity: 0.35; }}
        50%      {{ opacity: 1; }}
      }}

      .rain-drop   {{ animation: rainFall linear infinite; }}
      .twinkle     {{ animation: twinkle ease-in-out infinite; }}
      .win-blink   {{ animation: winBlink 9s ease-in-out infinite; }}
      .cloud-slow  {{ animation: cloudDrift 28s ease-in-out infinite; }}
      .birds-glide {{ animation: birdsGlide 14s linear infinite; }}
      .petal-fall  {{ animation: petalFall ease-in-out infinite; }}
      .firefly     {{ animation: fireflyFloat ease-in-out infinite; }}
      .mote        {{ animation: moteDrift ease-in-out infinite; }}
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
      .cursor      {{ animation: cursorBlink 1.05s step-end infinite; }}
      .code-feed   {{ animation: codeScroll 9s linear infinite; }}
      .loss-line   {{ stroke-dasharray: 110; animation: traceLoss 5.5s ease-in-out infinite; }}
      .n-pulse1    {{ animation: pulseNode 2.2s ease-in-out infinite; }}
      .n-pulse2    {{ animation: pulseNode 2.2s ease-in-out 0.7s infinite; }}
      .n-pulse3    {{ animation: pulseNode 2.2s ease-in-out 1.4s infinite; }}
    </style>
  </defs>

  <g clip-path="url(#studio-clip-{mode})">
    <!-- ==================== STUDIO INTERIOR WALL ==================== -->
    <rect x="0" y="0" width="{W}" height="{H}" fill="url(#wall-grad-{mode})"/>

    <!-- Subtle vertical architectural wall paneling lines on left wall -->
    <g stroke="{wall_trim}" stroke-width="1" opacity="0.45">
      <line x1="88" y1="0" x2="88" y2="346"/>
      <line x1="176" y1="0" x2="176" y2="346"/>
      <line x1="264" y1="0" x2="264" y2="346"/>
    </g>

    <!-- ==================== PANORAMIC STUDIO WINDOW ==================== -->
    <!-- Outer architectural recessed casing -->
    <rect x="342" y="20" width="528" height="264" rx="7" fill="{win_frame}" stroke="{win_bevel}" stroke-width="1.2"/>

    <!-- Clipped Living World Outside Window -->
    <g clip-path="url(#window-clip-{mode})">
      <rect x="350" y="28" width="512" height="248" fill="url(#sky-grad-{mode})"/>
      {sky_details}
    </g>

    <!-- Architectural Window Mullions (Crisp Glass Framing) -->
    <g stroke="{win_frame}" stroke-width="6">
      <line x1="520" y1="26" x2="520" y2="278"/>
      <line x1="692" y1="26" x2="692" y2="278"/>
      <line x1="348" y1="208" x2="864" y2="208" stroke-width="4"/>
    </g>
    <!-- Inner subtle glass highlight reflection -->
    <rect x="350" y="28" width="512" height="248" rx="4" fill="none" stroke="{win_bevel}" stroke-width="1" opacity="0.55"/>

    <!-- Window Sill Ledge -->
    <rect x="334" y="276" width="544" height="12" rx="2.5" fill="{shelf_col}"/>
    <rect x="334" y="276" width="544" height="2.5" rx="1" fill="{shelf_hi}" opacity="0.7"/>

    <!-- ==================== L-SYSTEM LIVING GIT BONSAI ON SILL ==================== -->
    <g id="git-bonsai">
      <!-- Contact shadow on windowsill -->
      <ellipse cx="406" cy="277" rx="30" ry="4" fill="#000000" opacity="0.28"/>
      <!-- Swaying botanical branches & canopy -->
      <g class="bonsai-top">
        {bonsai_branches}
        {bonsai_leaves}
      </g>
      <!-- Hand-crafted ceramic terracotta bonsai pot -->
      <path d="M 380,260 L 432,260 L 425,276 L 387,276 Z" fill="{pot_col}"/>
      <rect x="377" y="256" width="58" height="5.5" rx="2" fill="{pot_rim}"/>
      <!-- Moss mound inside pot -->
      <ellipse cx="406" cy="256" rx="22" ry="3.5" fill="#3B6E4C"/>
    </g>

    <!-- ==================== LEFT WALL: EDITORIAL IDENTITY + SHELF + CLOCK ==================== -->
    <g transform="translate(32, 48)">
      <!-- Subtle top index tag -->
      <text x="0" y="0" class="mono" font-size="10" font-weight="600" fill="{accent}" letter-spacing="2.0">VIT BHOPAL · CSE (DATA SCIENCE)</text>

      <!-- Sculptural Display Name -->
      <text x="0" y="50" class="sans" font-size="42" font-weight="800" fill="{ink}" letter-spacing="-1.3">Aditya</text>
      <text x="0" y="94" class="sans" font-size="42" font-weight="300" fill="{ink_soft}" letter-spacing="-1.0">Prakash</text>

      <!-- Honest human tagline -->
      <text x="0" y="128" class="sans" font-size="13.2" fill="{ink_soft}">Building AI companions, data pipelines</text>
      <text x="0" y="147" class="sans" font-size="13.2" fill="{ink_soft}">&amp; DevOps systems — learning in public.</text>
    </g>

    <!-- Floating Timber Wall Shelf (Left Mid-Wall) with Books & Live Analog Clock -->
    <g transform="translate(32, 240)">
      <!-- Live Sweeping Analog Studio Clock neatly framed above right side of shelf -->
      <g transform="translate(194, -4)">
        <circle cx="0" cy="0" r="21" fill="{wall_top}" stroke="{lamp_metal}" stroke-width="2.1"/>
        <circle cx="0" cy="0" r="17.8" fill="none" stroke="{wall_trim}" stroke-width="0.8"/>
        <!-- Hour ticks -->
        <g stroke="{ink_muted}" stroke-width="1.3" stroke-linecap="round">
          <line x1="0" y1="-15" x2="0" y2="-12"/>
          <line x1="15" y1="0" x2="12" y2="0"/>
          <line x1="0" y1="15" x2="0" y2="12"/>
          <line x1="-15" y1="0" x2="-12" y2="0"/>
        </g>
        <!-- Hour & Minute hands (2:00 at night vs 8:30 in morning!) -->
        <line x1="0" y1="0" x2="{'8' if is_dark else '-9'}" y2="{'-4.5' if is_dark else '3.5'}" stroke="{ink}" stroke-width="1.9" stroke-linecap="round"/>
        <line x1="0" y1="0" x2="0" y2="{'-11.5' if is_dark else '11.5'}" stroke="{ink_soft}" stroke-width="1.3" stroke-linecap="round"/>
        <!-- Live sweeping second hand -->
        <line x1="0" y1="0" x2="0" y2="-13.5" stroke="{accent}" stroke-width="1" stroke-linecap="round" class="clock-sec"/>
        <circle cx="0" cy="0" r="1.9" fill="{accent}"/>
      </g>

      <!-- Architectural Books on Shelf (subtle nod to AI / Python / Japanese / DevOps) -->
      <rect x="12" y="10" width="12" height="36" rx="1.5" fill="#3B6EA5"/>
      <rect x="26" y="15" width="10" height="31" rx="1.5" fill="#B86B43"/>
      <rect x="38" y="6"  width="14" height="40" rx="1.5" fill="#467A5B"/>
      <rect x="54" y="13" width="11" height="33" rx="1.5" fill="#C49246"/>
      <rect x="67" y="18" width="13" height="28" rx="1.5" fill="#5B677A" transform="rotate(-7, 67, 46)"/>

      <!-- Tiny Ceramic Origami / Totem Object -->
      <polygon points="110,46 121,23 132,46" fill="{accent}" opacity="0.88"/>
      <polygon points="121,23 132,46 125,46" fill="#000000" opacity="0.16"/>

      <!-- Shelf Plank + Shadow -->
      <rect x="0" y="46" width="244" height="8" rx="2" fill="{shelf_col}"/>
      <rect x="0" y="46" width="244" height="2" rx="1" fill="{shelf_hi}" opacity="0.75"/>
      <rect x="4" y="54" width="236" height="5" fill="#000000" opacity="0.14"/>
    </g>

    <!-- ==================== STUDIO DESK SURFACE ==================== -->
    <rect x="0" y="346" width="{W}" height="114" fill="url(#desk-grad-{mode})"/>
    <!-- Subtle sunlit/lit top beveled desk edge -->
    <rect x="0" y="346" width="{W}" height="3" fill="{desk_hi}" opacity="0.65"/>

    <!-- ==================== LEFT DESK PROPS: STACKED BOOKS + HEADPHONES + MINI SUCCULENT ==================== -->
    <g transform="translate(36, 338)">
      <!-- Contact shadows -->
      <ellipse cx="62" cy="40" rx="58" ry="6" fill="#000000" opacity="0.28"/>
      <ellipse cx="164" cy="41" rx="34" ry="5" fill="#000000" opacity="0.26"/>

      <!-- Stacked Reference Textbooks (Data Science / ML / Systems) -->
      <rect x="8"  y="26" width="106" height="13" rx="2.5" fill="#2F4D6E"/>
      <rect x="10" y="28" width="98"  height="2.5" rx="1" fill="#557CA6" opacity="0.55"/>
      <rect x="16" y="14" width="92"  height="12" rx="2.5" fill="#8C4A32"/>
      <rect x="18" y="16" width="84"  height="2.2" rx="1" fill="#C4775A" opacity="0.55"/>
      <rect x="24" y="4"  width="76"  height="10" rx="2.2" fill="#3B6950"/>
      <text x="34" y="11.5" class="mono" font-size="6.2" font-weight="700" fill="#D5ECE0" letter-spacing="0.8">ML · DATA</text>

      <!-- Tiny Ceramic Succulent Pot Sitting on Book Stack -->
      <g transform="translate(82, -16)">
        <path d="M 4,20 L 24,20 L 21,9 L 7,9 Z" fill="{mug_col}"/>
        <ellipse cx="14" cy="9" rx="7" ry="4" fill="#3A7A58"/>
        <ellipse cx="10" cy="7" rx="4.5" ry="3.2" fill="#4E9970" transform="rotate(-22, 10, 7)"/>
        <ellipse cx="18" cy="7" rx="4.5" ry="3.2" fill="#4E9970" transform="rotate(22, 18, 7)"/>
        <ellipse cx="14" cy="5.5" rx="3.5" ry="3" fill="#68B589"/>
      </g>

      <!-- Resting Over-Ear Studio Headphones -->
      <g transform="translate(136, 16)">
        <path d="M 8,22 C 6,4 48,4 46,22" fill="none" stroke="#2B3444" stroke-width="5.5" stroke-linecap="round"/>
        <path d="M 10,20 C 9,7 45,7 44,20" fill="none" stroke="{lamp_metal}" stroke-width="1.5" stroke-linecap="round" opacity="0.85"/>
        <rect x="1"  y="16" width="12" height="17" rx="5.5" fill="#232B38" stroke="#424E63" stroke-width="1"/>
        <rect x="41" y="16" width="12" height="17" rx="5.5" fill="#232B38" stroke="#424E63" stroke-width="1"/>
      </g>
    </g>

    <!-- ==================== ARTICULATED ARCHITECT'S BRASS LAMP ==================== -->
    <g id="desk-lamp" transform="translate(12, 0)">
      <!-- Contact shadow -->
      <ellipse cx="290" cy="366" rx="26" ry="5" fill="#000000" opacity="0.34"/>
      <!-- Weighted brass base -->
      <path d="M 268,365 C 268,354 312,354 312,365 Z" fill="{lamp_metal}"/>
      <rect x="266" y="364" width="48" height="4" rx="2" fill="{lamp_dark}"/>
      <!-- Articulated dual arm -->
      <path d="M 290,356 L 266,258 L 348,186" fill="none" stroke="{lamp_metal}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>
      <circle cx="266" cy="258" r="5" fill="{lamp_dark}" stroke="{lamp_metal}" stroke-width="1.5"/>
      <!-- Lamp Shade -->
      <path d="M 332,174 L 368,166 L 386,192 L 332,196 Z" fill="{lamp_metal}"/>
      <ellipse cx="359" cy="194" rx="26" ry="5.5" fill="{'#FFE5A3' if is_dark else lamp_dark}"/>
    </g>

    <!-- ==================== ULTRAWIDE LIVE ML WORKSTATION MONITOR ==================== -->
    <g id="workstation">
      <!-- Monitor stand contact shadow -->
      <ellipse cx="629" cy="364" rx="58" ry="6.5" fill="#000000" opacity="0.34"/>
      <!-- Brushed aluminum stand -->
      <path d="M 616,326 L 642,326 L 648,362 L 610,362 Z" fill="#465263"/>
      <rect x="582" y="359" width="94" height="5.5" rx="2.5" fill="#5D6B80"/>

      <!-- Outer Monitor Bezel -->
      <rect x="512" y="190" width="234" height="138" rx="8" fill="{mon_bezel}" stroke="{mon_border}" stroke-width="1.4"/>
      <!-- Monitor Power LED -->
      <circle cx="629" cy="323" r="1.6" fill="#4ADE80"/>

      <!-- Active Screen Content (Clipped) -->
      <g clip-path="url(#screen-clip-{mode})">
        <rect x="520" y="198" width="218" height="122" fill="{mon_screen}"/>

        <!-- Top IDE Tab Bar -->
        <rect x="520" y="198" width="218" height="15" fill="#17202E"/>
        <circle cx="529" cy="205.5" r="2.3" fill="#E06C75"/>
        <circle cx="537" cy="205.5" r="2.3" fill="#E5C07B"/>
        <circle cx="545" cy="205.5" r="2.3" fill="#98C379"/>
        <text x="556" y="208.5" class="mono" font-size="6.8" fill="#8B9BB2">ai.companion · train.py</text>

        <!-- Vertical Split Between Code Pane (Left) & Live ML Training Plot (Right) -->
        <line x1="630" y1="213" x2="630" y2="320" stroke="#223044" stroke-width="1"/>

        <!-- LEFT PANE: Live Scrolling Syntax-Colored Code Lines (nested group so CSS animation never overrides translate!) -->
        <g transform="translate(527, 222)">
          <g class="code-feed">
            <rect x="0"  y="0"   width="28" height="3.2" rx="1.5" fill="#C678DD"/>
            <rect x="33" y="0"   width="44" height="3.2" rx="1.5" fill="#61AFEF"/>
            <rect x="8"  y="9"   width="58" height="3.2" rx="1.5" fill="#98C379"/>
            <rect x="8"  y="18"  width="36" height="3.2" rx="1.5" fill="#E5C07B"/>
            <rect x="48" y="18"  width="38" height="3.2" rx="1.5" fill="#56B6C2"/>
            <rect x="14" y="27"  width="66" height="3.2" rx="1.5" fill="#ABB2BF"/>
            <rect x="14" y="36"  width="46" height="3.2" rx="1.5" fill="#E06C75"/>
            <rect x="0"  y="46"  width="32" height="3.2" rx="1.5" fill="#C678DD"/>
            <rect x="37" y="46"  width="52" height="3.2" rx="1.5" fill="#61AFEF"/>
            <rect x="8"  y="55"  width="48" height="3.2" rx="1.5" fill="#98C379"/>
            <rect x="8"  y="64"  width="62" height="3.2" rx="1.5" fill="#E5C07B"/>
            <rect x="14" y="73"  width="42" height="3.2" rx="1.5" fill="#56B6C2"/>
            <rect x="0"  y="83"  width="28" height="3.2" rx="1.5" fill="#C678DD"/>
            <rect x="33" y="83"  width="44" height="3.2" rx="1.5" fill="#61AFEF"/>
            <rect x="8"  y="92"  width="58" height="3.2" rx="1.5" fill="#98C379"/>
            <rect x="8"  y="101" width="36" height="3.2" rx="1.5" fill="#E5C07B"/>
            <rect x="14" y="110" width="66" height="3.2" rx="1.5" fill="#ABB2BF"/>
          </g>
        </g>

        <!-- Bottom Mini Terminal Prompt + Blinking Cursor -->
        <rect x="520" y="303" width="110" height="17" fill="#131B27"/>
        <text x="526" y="314" class="mono" font-size="6.8" fill="#98C379">$ docker up</text>
        <rect x="577" y="307.5" width="4.5" height="7.5" fill="#E8AF5A" class="cursor"/>

        <!-- RIGHT PANE: Live Animated ML Loss Curve & Neural Activation Lattice -->
        <g transform="translate(638, 222)">
          <text x="0" y="4" class="mono" font-size="6.4" fill="#7F90A8">EPOCH LOSS · 0.042</text>
          <!-- Plot axes -->
          <line x1="0" y1="48" x2="90" y2="48" stroke="#28374E" stroke-width="0.9"/>
          <line x1="0" y1="12" x2="0"  y2="48" stroke="#28374E" stroke-width="0.9"/>
          <!-- Filled area -->
          <path d="M 2,16 C 18,18 26,34 44,39 C 62,43 74,44 88,45 L 88,48 L 2,48 Z" fill="url(#loss-fill)"/>
          <!-- Animated live drawing loss curve -->
          <path d="M 2,16 C 18,18 26,34 44,39 C 62,43 74,44 88,45" fill="none" stroke="#E8AF5A" stroke-width="1.6" stroke-linecap="round" class="loss-line"/>

          <!-- Mini Live Neural Graph Below Loss Curve -->
          <g transform="translate(8, 60)" stroke="#2F415B" stroke-width="0.8">
            <line x1="4" y1="4"  x2="36" y2="0"/>
            <line x1="4" y1="4"  x2="36" y2="14"/>
            <line x1="4" y1="22" x2="36" y2="14"/>
            <line x1="4" y1="22" x2="36" y2="28"/>
            <line x1="36" y1="0"  x2="68" y2="14"/>
            <line x1="36" y1="14" x2="68" y2="14"/>
            <line x1="36" y1="28" x2="68" y2="14"/>
            <circle cx="4"  cy="4"  r="2.4" fill="#61AFEF" class="n-pulse1"/>
            <circle cx="4"  cy="22" r="2.4" fill="#61AFEF" class="n-pulse2"/>
            <circle cx="36" cy="0"  r="2.4" fill="#E8AF5A" class="n-pulse2"/>
            <circle cx="36" cy="14" r="2.4" fill="#E8AF5A" class="n-pulse3"/>
            <circle cx="36" cy="28" r="2.4" fill="#E8AF5A" class="n-pulse1"/>
            <circle cx="68" cy="14" r="2.8" fill="#98C379" class="n-pulse3"/>
          </g>
        </g>
      </g>
    </g>

    <!-- Mechanical Keyboard & Wireless Mouse on Desk -->
    <g transform="translate(546, 376)">
      <ellipse cx="82" cy="18" rx="88" ry="6" fill="#000000" opacity="0.28"/>
      <polygon points="8,0 156,0 166,18 -2,18" fill="#232B38" stroke="#364152" stroke-width="1"/>
      <!-- Keycap rows -->
      <line x1="12" y1="5"  x2="152" y2="5"  stroke="#465366" stroke-width="2.2" stroke-dasharray="7 3"/>
      <line x1="9"  y1="10" x2="156" y2="10" stroke="#465366" stroke-width="2.2" stroke-dasharray="8 3"/>
      <line x1="34" y1="14.5" x2="128" y2="14.5" stroke="{accent}" stroke-width="2" opacity="0.7"/>
      <!-- Mouse -->
      <ellipse cx="194" cy="12" rx="11" ry="6.5" fill="#2B3444" stroke="#434F63" stroke-width="1"/>
    </g>

    <!-- ==================== CERAMIC COFFEE MUG WITH RISING STEAM ==================== -->
    <g transform="translate(454, 344)">
      <!-- Contact shadow -->
      <ellipse cx="16" cy="36" rx="18" ry="4.5" fill="#000000" opacity="0.32"/>
      <!-- Organic curling rising steam wisps -->
      <path d="M 10,-2 Q 6,-11 12,-19 Q 17,-26 11,-34" fill="none" stroke="{steam_col}" stroke-width="1.8" stroke-linecap="round" class="steam1"/>
      <path d="M 17,-4 Q 22,-13 16,-22 Q 11,-29 18,-36" fill="none" stroke="{steam_col}" stroke-width="1.6" stroke-linecap="round" class="steam2"/>
      <path d="M 23,-1 Q 19,-9 24,-18 Q 28,-25 22,-32" fill="none" stroke="{steam_col}" stroke-width="1.4" stroke-linecap="round" class="steam3"/>
      <!-- Mug handle -->
      <path d="M 31,9 C 41,9 41,27 31,27" fill="none" stroke="{mug_col}" stroke-width="3.4" stroke-linecap="round"/>
      <!-- Mug cylinder body -->
      <rect x="0" y="3" width="32" height="33" rx="5" fill="{mug_col}"/>
      <rect x="20" y="3" width="12" height="33" rx="4" fill="{mug_shade}" opacity="0.5"/>
      <!-- Coffee surface inside rim -->
      <ellipse cx="16" cy="4.5" rx="15" ry="3.5" fill="#4A2E1B"/>
    </g>

    <!-- ==================== OPEN SKETCHBOOK / NOTEBOOK ON LEFT DESK ==================== -->
    <g transform="translate(332, 376)">
      <polygon points="0,12 72,0 98,26 24,38" fill="#ECE4D5" stroke="#BFA98D" stroke-width="1"/>
      <line x1="36" y1="6" x2="61" y2="32" stroke="#BFA98D" stroke-width="1"/>
      <!-- Tiny sketched neural notes -->
      <g stroke="#7A6A58" stroke-width="0.9" opacity="0.7">
        <line x1="16" y1="14" x2="34" y2="11"/>
        <line x1="20" y1="20" x2="39" y2="17"/>
        <line x1="25" y1="26" x2="43" y2="23"/>
        <line x1="51" y1="9"  x2="68" y2="6"/>
        <line x1="56" y1="15" x2="74" y2="12"/>
      </g>
      <!-- Brass Pen -->
      <line x1="78" y1="32" x2="108" y2="14" stroke="{lamp_metal}" stroke-width="2.4" stroke-linecap="round"/>
    </g>

    <!-- ==================== LIVING DESK COMPANION CAT (RIGHT DESK CORNER) ==================== -->
    <g transform="translate(784, 342)">
      <!-- Contact shadow -->
      <ellipse cx="42" cy="36" rx="42" ry="7" fill="#000000" opacity="0.34"/>
      <!-- Gently swishing curved tail -->
      <path d="M 74,28 C 92,26 98,10 86,4" fill="none" stroke="{cat_body}" stroke-width="6.5" stroke-linecap="round" class="cat-tail"/>
      <!-- Breathing curled body -->
      <g class="cat-chest">
        <ellipse cx="46" cy="23" rx="34" ry="16" fill="{cat_body}"/>
        <!-- Subtle tabby stripes -->
        <path d="M 38,9 Q 42,15 39,20 M 48,8 Q 52,15 49,21 M 58,10 Q 61,16 58,21" fill="none" stroke="{cat_stripe}" stroke-width="2.2" stroke-linecap="round" opacity="0.65"/>
      </g>
      <!-- Cat Head + Ears -->
      <g transform="translate(0, 14)">
        <polygon points="10,-3 14,-15 21,-6" fill="{cat_body}"/>
        <polygon points="12.5,-4 14.5,-11.5 18.5,-5.5" fill="{cat_ear}"/>
        <polygon points="27,-6 34,-15 37,-3" fill="{cat_body}"/>
        <polygon points="29.5,-5.5 33.5,-11.5 35,-4" fill="{cat_ear}"/>
        <ellipse cx="24" cy="4" rx="15" ry="12.5" fill="{cat_body}"/>
        <!-- Cute tiny nose -->
        <polygon points="22.5,6.5 25.5,6.5 24,8.2" fill="#A66253"/>
        <!-- Whiskers -->
        <g stroke="{cat_stripe}" stroke-width="0.9" opacity="0.7">
          <line x1="11" y1="6" x2="3" y2="4.5"/>
          <line x1="11" y1="8.5" x2="3" y2="9.5"/>
          <line x1="37" y1="6" x2="45" y2="4.5"/>
          <line x1="37" y1="8.5" x2="45" y2="9.5"/>
        </g>
        {cat_face}
      </g>
    </g>

    <!-- ==================== VOLUMETRIC LIGHTING OVERLAY ==================== -->
    {lighting_layer}

    <!-- ==================== CINEMA MATTE BOTTOM STATUS BAR ==================== -->
    <rect x="0" y="{H - 34}" width="{W}" height="34" fill="{'#16110D' if is_dark else '#3E2B1E'}" opacity="{0.86 if is_dark else 0.90}"/>
    <line x1="0" y1="{H - 34}" x2="{W}" y2="{H - 34}" stroke="{'#33261E' if is_dark else '#5E4330'}" stroke-width="1"/>
    <text x="28" y="{H - 13.5}" class="mono" font-size="9.5" font-weight="600" fill="{'#A9B4C2' if is_dark else '#E6DACB'}" letter-spacing="1.0">ADITYA-DEV06 // LIVING STUDIO · L-SYSTEM BONSAI · 0 BYTES JS</text>
    <text x="{W - 28}" y="{H - 13.5}" text-anchor="end" class="mono" font-size="9.5" font-weight="600" fill="{'#F0BD68' if is_dark else '#F9D285'}" letter-spacing="0.8">{time_label}</text>

    <!-- Crisp outer architectural frame -->
    <rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="14" fill="none" stroke="{frame_border}" stroke-width="1"/>
  </g>
</svg>'''


def main() -> None:
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    for is_dark in (True, False):
        mode = "dark" if is_dark else "light"
        svg = build_living_studio(is_dark=is_dark)
        ET.fromstring(svg)  # Validate strict XML
        out = ASSETS_DIR / f"studio-{mode}.svg"
        out.write_text(svg, encoding="utf-8", newline="\n")
        print(f"Generated {out.name}: {len(svg):,} bytes (valid XML)")


if __name__ == "__main__":
    main()
