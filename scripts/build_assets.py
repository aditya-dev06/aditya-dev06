#!/usr/bin/env python3
"""
Architectural SVG Asset Generator for Aditya Prakash's GitHub Profile (aditya-dev06).

Generates a cohesive, theme-adaptive (GitHub Dark + GitHub Light) suite of
pure-vector, CSS-animated SVGs with zero external font dependencies, zero
foreignObject usage, and pixel-aligned 900px master grid geometry.
"""

from __future__ import annotations

import os
import xml.etree.ElementTree as ET
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List, Tuple


ROOT = Path(__file__).resolve().parent.parent
ASSETS_DIR = ROOT / "assets"

FONT_SANS = "'Segoe UI', -apple-system, BlinkMacSystemFont, 'Helvetica Neue', Arial, sans-serif"
FONT_MONO = "ui-monospace, 'Cascadia Code', 'SF Mono', Menlo, Consolas, monospace"


@dataclass(frozen=True)
class Theme:
    name: str
    canvas: str          # Matches GitHub page background seamlessly
    surface: str         # Primary card background
    surface_alt: str     # Recessed / chip / inner panel fill
    border: str          # Crisp 1px architectural hairline
    border_subtle: str   # Faint internal grid & divider lines
    ink: str             # Primary text
    ink_secondary: str   # Body copy
    ink_muted: str       # Technical annotations & coordinates
    amber: str           # Signature Accent 1 (Warm Ochre / Amber)
    amber_bg: str        # Soft tint behind amber chips
    cobalt: str          # Signature Accent 2 (Editorial Steel Blue)
    cobalt_bg: str       # Soft tint behind cobalt chips
    sage: str            # Signature Accent 3 (Botanical Green)
    sage_bg: str         # Soft tint behind sage chips
    terra: str           # Signature Accent 4 (Warm Terracotta)
    terra_bg: str        # Soft tint behind terracotta chips
    grid_dot: str        # Micro architectural dot pattern


THEMES: Dict[str, Theme] = {
    "dark": Theme(
        name="dark",
        canvas="#0D1117",
        surface="#11161F",
        surface_alt="#171E2B",
        border="#253041",
        border_subtle="#1C2533",
        ink="#F0F4F8",
        ink_secondary="#9BA7B8",
        ink_muted="#637185",
        amber="#E09F3E",
        amber_bg="#231D14",
        cobalt="#58A6FF",
        cobalt_bg="#141F2E",
        sage="#3FB950",
        sage_bg="#13231A",
        terra="#D97757",
        terra_bg="#251A17",
        grid_dot="#253041",
    ),
    "light": Theme(
        name="light",
        canvas="#FFFFFF",
        surface="#F8FAFC",
        surface_alt="#F1F5F9",
        border="#D0D7DE",
        border_subtle="#E2E8F0",
        ink="#0F172A",
        ink_secondary="#475569",
        ink_muted="#64748B",
        amber="#B45309",
        amber_bg="#FEF3C7",
        cobalt="#0969DA",
        cobalt_bg="#DBEAFE",
        sage="#1A7F37",
        sage_bg="#DCFCE7",
        terra="#C2410C",
        terra_bg="#FFEDD5",
        grid_dot="#CBD5E1",
    ),
}


def esc(text: str) -> str:
    """XML-escape text safely."""
    return (
        text.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )


def build_hero(t: Theme) -> str:
    """
    900 x 320 Architectural Kinetic Masthead.
    Left: Editorial dossier typography & identity.
    Right: Precision 3-stage Data -> Model -> Deploy scientific observatory diagram.
    """
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="900" height="320" viewBox="0 0 900 320" role="img" aria-label="Aditya Prakash — B.Tech CSE Data Science, AI/ML and DevOps">
  <defs>
    <pattern id="dotgrid-{t.name}" width="20" height="20" patternUnits="userSpaceOnUse">
      <circle cx="10" cy="10" r="0.85" fill="{t.grid_dot}" opacity="0.55"/>
    </pattern>

    <linearGradient id="rule-grad-{t.name}" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t.amber}"/>
      <stop offset="55%" stop-color="{t.cobalt}"/>
      <stop offset="100%" stop-color="{t.cobalt}" stop-opacity="0"/>
    </linearGradient>

    <linearGradient id="curve-fill-{t.name}" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="{t.amber}" stop-opacity="0.22"/>
      <stop offset="100%" stop-color="{t.amber}" stop-opacity="0"/>
    </linearGradient>

    <linearGradient id="stage-line-{t.name}" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t.cobalt}"/>
      <stop offset="50%" stop-color="{t.amber}"/>
      <stop offset="100%" stop-color="{t.sage}"/>
    </linearGradient>

    <clipPath id="hero-clip-{t.name}">
      <rect x="0.5" y="0.5" width="899" height="319" rx="12"/>
    </clipPath>

    <style>
      .sans {{ font-family: {FONT_SANS}; }}
      .mono {{ font-family: {FONT_MONO}; }}

      @keyframes beacon {{
        0%, 100% {{ opacity: 1; transform: scale(1); }}
        50% {{ opacity: 0.35; transform: scale(0.85); }}
      }}
      @keyframes beaconRing {{
        0% {{ opacity: 0.65; transform: scale(1); }}
        100% {{ opacity: 0; transform: scale(2.4); }}
      }}
      @keyframes flowDash {{
        from {{ stroke-dashoffset: 32; }}
        to {{ stroke-dashoffset: 0; }}
      }}
      @keyframes flowSlow {{
        from {{ stroke-dashoffset: 160; }}
        to {{ stroke-dashoffset: 0; }}
      }}
      @keyframes spinSlow {{
        from {{ transform: rotate(0deg); }}
        to {{ transform: rotate(360deg); }}
      }}
      @keyframes spinRev {{
        from {{ transform: rotate(360deg); }}
        to {{ transform: rotate(0deg); }}
      }}
      @keyframes bar1 {{
        0%, 100% {{ transform: scaleY(0.55); }}
        50% {{ transform: scaleY(1.0); }}
      }}
      @keyframes bar2 {{
        0%, 100% {{ transform: scaleY(0.95); }}
        50% {{ transform: scaleY(0.45); }}
      }}
      @keyframes bar3 {{
        0%, 100% {{ transform: scaleY(0.68); }}
        50% {{ transform: scaleY(1.0); }}
      }}
      @keyframes bar4 {{
        0%, 100% {{ transform: scaleY(0.42); }}
        50% {{ transform: scaleY(0.92); }}
      }}
      @keyframes nodeBreath {{
        0%, 100% {{ opacity: 0.5; }}
        50% {{ opacity: 1; }}
      }}

      .beacon-dot {{
        transform-box: fill-box;
        transform-origin: center;
        animation: beacon 2.4s ease-in-out infinite;
      }}
      .beacon-ring {{
        transform-box: fill-box;
        transform-origin: center;
        animation: beaconRing 2.4s ease-out infinite;
      }}
      .flow-path {{
        stroke-dasharray: 5 5;
        animation: flowDash 1.6s linear infinite;
      }}
      .signal-packet {{
        stroke-dasharray: 18 142;
        animation: flowSlow 3.6s ease-in-out infinite;
      }}
      .orbit-cw {{
        transform-box: fill-box;
        transform-origin: center;
        animation: spinSlow 26s linear infinite;
      }}
      .orbit-ccw {{
        transform-box: fill-box;
        transform-origin: center;
        animation: spinRev 18s linear infinite;
      }}
      .b1 {{ transform-box: fill-box; transform-origin: bottom; animation: bar1 3.1s ease-in-out infinite; }}
      .b2 {{ transform-box: fill-box; transform-origin: bottom; animation: bar2 2.7s ease-in-out infinite; }}
      .b3 {{ transform-box: fill-box; transform-origin: bottom; animation: bar3 3.5s ease-in-out infinite; }}
      .b4 {{ transform-box: fill-box; transform-origin: bottom; animation: bar4 2.9s ease-in-out infinite; }}
      .nb1 {{ animation: nodeBreath 2.8s ease-in-out infinite; }}
      .nb2 {{ animation: nodeBreath 2.8s ease-in-out 0.9s infinite; }}
      .nb3 {{ animation: nodeBreath 2.8s ease-in-out 1.8s infinite; }}
    </style>
  </defs>

  <g clip-path="url(#hero-clip-{t.name})">
    <!-- Base Surface -->
    <rect x="0.5" y="0.5" width="899" height="319" rx="12" fill="{t.surface}"/>

    <!-- Subtle right-half blueprint dot matrix -->
    <rect x="495" y="42" width="404" height="277" fill="url(#dotgrid-{t.name})"/>

    <!-- Top Technical Telemetry Bar -->
    <rect x="0.5" y="0.5" width="899" height="41" fill="{t.surface_alt}"/>
    <line x1="0" y1="42" x2="900" y2="42" stroke="{t.border}" stroke-width="1"/>

    <!-- Architectural divider between left dossier and right observatory -->
    <line x1="495" y1="42" x2="495" y2="320" stroke="{t.border_subtle}" stroke-width="1"/>

    <!-- Top Bar Left: Index / Handle -->
    <g transform="translate(26, 25)">
      <rect x="0" y="-9" width="8" height="8" rx="2" fill="{t.amber}"/>
      <text x="16" y="0" class="mono" font-size="11" font-weight="600" fill="{t.ink_secondary}" letter-spacing="1.4">DOSSIER // ADITYA-DEV06</text>
    </g>

    <!-- Top Bar Right: Coordinates + Live Internship Beacon -->
    <g transform="translate(515, 25)">
      <text x="0" y="0" class="mono" font-size="10.5" fill="{t.ink_muted}" letter-spacing="0.8">23.07°N 76.85°E · INDIA</text>
      <g transform="translate(182, -4)">
        <circle cx="0" cy="0" r="4" fill="{t.sage}" class="beacon-ring"/>
        <circle cx="0" cy="0" r="3.5" fill="{t.sage}" class="beacon-dot"/>
        <text x="11" y="4" class="mono" font-size="10.5" font-weight="600" fill="{t.sage}" letter-spacing="0.9">OPEN TO INTERNSHIPS</text>
      </g>
    </g>

    <!-- Corner Architectural Registration Crosshairs -->
    <g stroke="{t.ink_muted}" stroke-width="0.9" opacity="0.45">
      <path d="M510 56 v6 M507 59 h6"/>
      <path d="M884 56 v6 M881 59 h6"/>
      <path d="M510 302 v6 M507 305 h6"/>
      <path d="M884 302 v6 M881 305 h6"/>
    </g>

    <!-- ==================== LEFT DOSSIER COLUMN ==================== -->
    <g transform="translate(34, 82)">
      <!-- University / Degree Micro-Header -->
      <text x="0" y="0" class="mono" font-size="11" font-weight="600" fill="{t.amber}" letter-spacing="1.8">B.TECH CSE (DATA SCIENCE) · VIT BHOPAL</text>

      <!-- Display Name -->
      <text x="0" y="54" class="sans" font-size="46" font-weight="800" fill="{t.ink}" letter-spacing="-1.2">Aditya Prakash</text>

      <!-- Sculptural Dual-Tone Accent Hairline -->
      <rect x="0" y="70" width="290" height="2.5" rx="1.25" fill="url(#rule-grad-{t.name})"/>

      <!-- Crisp Thesis Statement -->
      <text x="0" y="102" class="sans" font-size="14.5" fill="{t.ink_secondary}">Building autonomous AI companions, data pipelines &amp;</text>
      <text x="0" y="123" class="sans" font-size="14.5" fill="{t.ink_secondary}">reproducible DevOps workflows — learning in public.</text>

      <!-- Domain Discipline Chips -->
      <g transform="translate(0, 150)">
        <!-- Chip 1: AI & ML -->
        <g transform="translate(0, 0)">
          <rect x="0" y="0" width="118" height="28" rx="6" fill="{t.amber_bg}" stroke="{t.amber}" stroke-opacity="0.45" stroke-width="1"/>
          <circle cx="14" cy="14" r="3" fill="{t.amber}"/>
          <text x="24" y="18" class="mono" font-size="11" font-weight="600" fill="{t.amber}">AI / ML LAB</text>
        </g>

        <!-- Chip 2: Data Science -->
        <g transform="translate(128, 0)">
          <rect x="0" y="0" width="134" height="28" rx="6" fill="{t.cobalt_bg}" stroke="{t.cobalt}" stroke-opacity="0.45" stroke-width="1"/>
          <circle cx="14" cy="14" r="3" fill="{t.cobalt}"/>
          <text x="24" y="18" class="mono" font-size="11" font-weight="600" fill="{t.cobalt}">DATA SCIENCE</text>
        </g>

        <!-- Chip 3: DevOps -->
        <g transform="translate(272, 0)">
          <rect x="0" y="0" width="144" height="28" rx="6" fill="{t.sage_bg}" stroke="{t.sage}" stroke-opacity="0.45" stroke-width="1"/>
          <circle cx="14" cy="14" r="3" fill="{t.sage}"/>
          <text x="24" y="18" class="mono" font-size="11" font-weight="600" fill="{t.sage}">DEVOPS · PROMPTS</text>
        </g>
      </g>

      <!-- Subtle Bottom Metadata Line -->
      <text x="0" y="212" class="mono" font-size="10.5" fill="{t.ink_muted}" letter-spacing="0.6">FOCUS: PYTHON · C++ · TYPESCRIPT · DOCKER · MONGODB · LLM SYSTEMS</text>
    </g>

    <!-- ==================== RIGHT OBSERVATORY VISUALIZATION ==================== -->
    <g transform="translate(495, 42)">
      <!-- Section Label -->
      <text x="24" y="28" class="mono" font-size="9.5" font-weight="600" fill="{t.ink_muted}" letter-spacing="1.4">SYSTEM TOPOLOGY // DATA → INTELLIGENCE → DEPLOY</text>

      <!-- Connecting Animated Routing Splines -->
      <path d="M 105 129 C 138 129, 140 129, 160 129" fill="none" stroke="{t.cobalt}" stroke-width="1.4" class="flow-path" opacity="0.8"/>
      <path d="M 260 129 C 278 129, 282 129, 300 129" fill="none" stroke="{t.amber}" stroke-width="1.4" class="flow-path" opacity="0.8"/>

      <!-- STAGE 01: DATA INGESTION SPECTRAL BARS -->
      <g transform="translate(24, 76)">
        <rect x="0" y="0" width="80" height="106" rx="8" fill="{t.surface_alt}" stroke="{t.border}" stroke-width="1"/>
        <text x="10" y="18" class="mono" font-size="9" font-weight="600" fill="{t.cobalt}" letter-spacing="1">01 INGEST</text>
        <line x1="10" y1="26" x2="70" y2="26" stroke="{t.border_subtle}" stroke-width="1"/>
        <!-- Animated Spectral Bars -->
        <g transform="translate(14, 36)">
          <rect x="0"  y="12" width="9" height="44" rx="2" fill="{t.cobalt}" opacity="0.3"/>
          <rect x="0"  y="12" width="9" height="44" rx="2" fill="{t.cobalt}" class="b1"/>
          <rect x="14" y="6"  width="9" height="50" rx="2" fill="{t.cobalt}" opacity="0.3"/>
          <rect x="14" y="6"  width="9" height="50" rx="2" fill="{t.cobalt}" class="b2"/>
          <rect x="28" y="14" width="9" height="42" rx="2" fill="{t.amber}"  opacity="0.3"/>
          <rect x="28" y="14" width="9" height="42" rx="2" fill="{t.amber}"  class="b3"/>
          <rect x="42" y="10" width="9" height="46" rx="2" fill="{t.sage}"   opacity="0.3"/>
          <rect x="42" y="10" width="9" height="46" rx="2" fill="{t.sage}"   class="b4"/>
        </g>
      </g>

      <!-- STAGE 02: PRECISION MODEL CORE (CONCENTRIC ORBITAL APPARATUS) -->
      <g transform="translate(210, 129)">
        <!-- Outer subtle frame ring -->
        <circle cx="0" cy="0" r="50" fill="{t.surface_alt}" stroke="{t.border}" stroke-width="1"/>
        <!-- Rotating dashed orbital tick ring -->
        <circle cx="0" cy="0" r="42" fill="none" stroke="{t.amber}" stroke-width="1.2" stroke-dasharray="3 6" class="orbit-cw" opacity="0.85"/>
        <!-- Counter-rotating inner precision arc -->
        <circle cx="0" cy="0" r="30" fill="none" stroke="{t.cobalt}" stroke-width="1.5" stroke-dasharray="28 16 10 16" class="orbit-ccw" opacity="0.9"/>
        <!-- Inner neural lattice diamond -->
        <polygon points="0,-16 16,0 0,16 -16,0" fill="none" stroke="{t.ink_secondary}" stroke-width="1" opacity="0.55"/>
        <line x1="-16" y1="0" x2="16" y2="0" stroke="{t.border}" stroke-width="1"/>
        <line x1="0" y1="-16" x2="0" y2="16" stroke="{t.border}" stroke-width="1"/>
        <!-- Nodes -->
        <circle cx="0" cy="-16" r="2.8" fill="{t.cobalt}" class="nb1"/>
        <circle cx="16" cy="0"  r="2.8" fill="{t.amber}"  class="nb2"/>
        <circle cx="0" cy="16"  r="2.8" fill="{t.sage}"   class="nb3"/>
        <circle cx="-16" cy="0" r="2.8" fill="{t.terra}"  class="nb1"/>
        <!-- Core center -->
        <circle cx="0" cy="0" r="5" fill="{t.amber}"/>
        <circle cx="0" cy="0" r="2" fill="{t.surface}"/>
        <text x="0" y="67" text-anchor="middle" class="mono" font-size="9" font-weight="600" fill="{t.amber}" letter-spacing="1">02 INFER</text>
      </g>

      <!-- STAGE 03: DEPLOYMENT / TELEMETRY CURVE -->
      <g transform="translate(300, 76)">
        <rect x="0" y="0" width="84" height="106" rx="8" fill="{t.surface_alt}" stroke="{t.border}" stroke-width="1"/>
        <text x="10" y="18" class="mono" font-size="9" font-weight="600" fill="{t.sage}" letter-spacing="1">03 SHIP</text>
        <line x1="10" y1="26" x2="74" y2="26" stroke="{t.border_subtle}" stroke-width="1"/>
        <!-- Precision telemetry chart -->
        <g transform="translate(10, 34)">
          <line x1="0" y1="54" x2="64" y2="54" stroke="{t.border}" stroke-width="1"/>
          <line x1="0" y1="27" x2="64" y2="27" stroke="{t.border_subtle}" stroke-width="0.8" stroke-dasharray="2 3"/>
          <!-- Area under spline -->
          <path d="M 0 48 C 14 46, 20 26, 32 24 C 44 22, 50 10, 64 8 L 64 54 L 0 54 Z" fill="url(#curve-fill-{t.name})"/>
          <!-- Base spline -->
          <path d="M 0 48 C 14 46, 20 26, 32 24 C 44 22, 50 10, 64 8" fill="none" stroke="{t.sage}" stroke-width="1.6"/>
          <!-- Travelling signal packet along curve -->
          <path d="M 0 48 C 14 46, 20 26, 32 24 C 44 22, 50 10, 64 8" fill="none" stroke="{t.amber}" stroke-width="2.6" stroke-linecap="round" class="signal-packet"/>
          <!-- Endpoint dot -->
          <circle cx="64" cy="8" r="3" fill="{t.sage}" class="nb2"/>
        </g>
      </g>

      <!-- Bottom Telemetry Readout Strip inside Observatory -->
      <g transform="translate(24, 224)">
        <rect x="0" y="0" width="360" height="34" rx="7" fill="{t.surface_alt}" stroke="{t.border}" stroke-width="1"/>
        <line x1="120" y1="7" x2="120" y2="27" stroke="{t.border}" stroke-width="1"/>
        <line x1="240" y1="7" x2="240" y2="27" stroke="{t.border}" stroke-width="1"/>

        <text x="14" y="14" class="mono" font-size="8.5" fill="{t.ink_muted}" letter-spacing="0.8">PUBLIC BUILDS</text>
        <text x="14" y="27" class="mono" font-size="11.5" font-weight="700" fill="{t.ink}">6 ORIGINAL</text>

        <text x="134" y="14" class="mono" font-size="8.5" fill="{t.ink_muted}" letter-spacing="0.8">PRIMARY STACK</text>
        <text x="134" y="27" class="mono" font-size="11.5" font-weight="700" fill="{t.amber}">PY · JS · TS</text>

        <text x="254" y="14" class="mono" font-size="8.5" fill="{t.ink_muted}" letter-spacing="0.8">MODE</text>
        <text x="254" y="27" class="mono" font-size="11.5" font-weight="700" fill="{t.sage}">BUILD &amp; LEARN</text>
      </g>
    </g>

    <!-- Outer Crisp Architectural Frame -->
    <rect x="0.5" y="0.5" width="899" height="319" rx="12" fill="none" stroke="{t.border}" stroke-width="1"/>
  </g>
</svg>'''


def build_action_button(
    t: Theme,
    width: int,
    label: str,
    sublabel: str,
    accent_key: str,
    icon_svg: str,
    show_arrow: bool = True,
) -> str:
    """Crisp 38px tall architectural pill button matching the master design tokens."""
    accent = getattr(t, accent_key)
    accent_bg = getattr(t, f"{accent_key}_bg")
    arrow_x = width - 22
    arrow_el = (
        f'<text x="{arrow_x}" y="23" class="mono" font-size="12" font-weight="700" fill="{t.ink_muted}">↗</text>'
        if show_arrow
        else ""
    )
    sub_el = (
        f'<text x="{42 + len(label) * 7.2:.0f}" y="22.5" class="mono" font-size="10.5" fill="{t.ink_muted}">{esc(sublabel)}</text>'
        if sublabel
        else ""
    )
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="38" viewBox="0 0 {width} 38" role="img" aria-label="{esc(label)}">
  <style>
    .sans {{ font-family: {FONT_SANS}; }}
    .mono {{ font-family: {FONT_MONO}; }}
  </style>
  <rect x="0.5" y="0.5" width="{width - 1}" height="37" rx="8" fill="{t.surface}" stroke="{t.border}" stroke-width="1"/>
  <rect x="7" y="7" width="24" height="24" rx="5" fill="{accent_bg}"/>
  <g transform="translate(19, 19)" stroke="{accent}" fill="none" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">
    {icon_svg}
  </g>
  <text x="40" y="23" class="sans" font-size="12.5" font-weight="600" fill="{t.ink}">{esc(label)}</text>
  {sub_el}
  {arrow_el}
</svg>'''


def build_project_card(
    t: Theme,
    index: str,
    title: str,
    repo_slug: str,
    badge: str,
    line1: str,
    line2: str,
    lang: str,
    lang_color: str,
    tags: List[str],
    accent_key: str,
    emblem_svg: str,
) -> str:
    """
    444 x 168 Clickable Bento Showcase Card.
    Two cards side-by-side align cleanly to the 900px master grid.
    """
    accent = getattr(t, accent_key)
    accent_bg = getattr(t, f"{accent_key}_bg")
    badge_w = max(72, len(badge) * 7 + 18)
    badge_x = 444 - 22 - badge_w

    # Build clean tag pills on bottom row
    tag_els = []
    cur_x = 22
    # Language dot + name first
    tag_els.append(
        f'<circle cx="{cur_x + 4}" cy="139" r="3.8" fill="{lang_color}"/>'
        f'<text x="{cur_x + 14}" y="143" class="mono" font-size="11" font-weight="600" fill="{t.ink}">{esc(lang)}</text>'
    )
    cur_x += 22 + len(lang) * 7
    for tg in tags:
        tw = len(tg) * 6.5 + 14
        tag_els.append(
            f'<rect x="{cur_x:.0f}" y="128" width="{tw:.0f}" height="20" rx="4" fill="{t.surface_alt}" stroke="{t.border_subtle}" stroke-width="1"/>'
            f'<text x="{cur_x + 7:.0f}" y="141.5" class="mono" font-size="9.5" fill="{t.ink_secondary}">{esc(tg)}</text>'
        )
        cur_x += tw + 6

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="444" height="168" viewBox="0 0 444 168" role="img" aria-label="{esc(title)} — {esc(repo_slug)}">
  <style>
    .sans {{ font-family: {FONT_SANS}; }}
    .mono {{ font-family: {FONT_MONO}; }}
  </style>
  <!-- Card Surface -->
  <rect x="0.5" y="0.5" width="443" height="167" rx="12" fill="{t.surface}" stroke="{t.border}" stroke-width="1"/>
  <!-- Top Accent Hairline -->
  <rect x="22" y="0.5" width="52" height="2.5" rx="1.25" fill="{accent}"/>

  <!-- Header Row: Emblem + Index + Status Pill -->
  <g transform="translate(22, 20)">
    <rect x="0" y="0" width="32" height="32" rx="7" fill="{accent_bg}" stroke="{accent}" stroke-opacity="0.35" stroke-width="1"/>
    <g transform="translate(16, 16)" stroke="{accent}" fill="none" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">
      {emblem_svg}
    </g>
    <text x="44" y="13" class="mono" font-size="10" font-weight="600" fill="{t.ink_muted}" letter-spacing="1.2">{esc(index)} // {esc(repo_slug)}</text>
    <text x="44" y="30" class="sans" font-size="16" font-weight="700" fill="{t.ink}" letter-spacing="-0.2">{esc(title)}</text>
  </g>

  <!-- Right Status Pill -->
  <g transform="translate({badge_x}, 22)">
    <rect x="0" y="0" width="{badge_w}" height="22" rx="5" fill="{accent_bg}" stroke="{accent}" stroke-opacity="0.4" stroke-width="1"/>
    <text x="{badge_w / 2:.1f}" y="14.5" text-anchor="middle" class="mono" font-size="9.5" font-weight="700" fill="{accent}" letter-spacing="0.7">{esc(badge)}</text>
  </g>

  <!-- Engineering Description -->
  <text x="22" y="80" class="sans" font-size="12.8" fill="{t.ink_secondary}">{esc(line1)}</text>
  <text x="22" y="99" class="sans" font-size="12.8" fill="{t.ink_secondary}">{esc(line2)}</text>

  <!-- Hairline Separator -->
  <line x1="22" y1="116" x2="422" y2="116" stroke="{t.border_subtle}" stroke-width="1"/>

  <!-- Footer Row: Language + Tags + Arrow -->
  {"".join(tag_els)}
  <text x="422" y="143" text-anchor="end" class="mono" font-size="10.5" font-weight="600" fill="{accent}">EXPLORE →</text>
</svg>'''


def build_learning_stack(t: Theme) -> str:
    """
    900 x 268 Active Learning Roadmap & Databases Matrix.
    Explicitly shows that every category is actively being learned, and separates
    Databases (MongoDB, MySQL, SQLite) into its own dedicated architectural panel.
    """
    panels: List[Tuple[str, str, str, List[Tuple[str, str]]]] = [
        (
            "01",
            "LANGUAGES & CORE",
            "cobalt",
            [
                ("Python", t.cobalt),
                ("C++", t.cobalt),
                ("TypeScript", t.cobalt),
                ("JavaScript", t.amber),
                ("SQL", t.sage),
                ("Bash", t.ink_secondary),
            ],
        ),
        (
            "02",
            "AI / ML & DATA SCIENCE",
            "amber",
            [
                ("TensorFlow", t.amber),
                ("Scikit-Learn", t.amber),
                ("Pandas", t.cobalt),
                ("NumPy", t.cobalt),
                ("Prompt Eng", t.terra),
                ("Jupyter", t.amber),
            ],
        ),
        (
            "03",
            "DEVOPS & INFRASTRUCTURE",
            "sage",
            [
                ("Docker", t.cobalt),
                ("Git", t.terra),
                ("GitHub Actions", t.cobalt),
                ("Linux", t.amber),
                ("CI/CD", t.sage),
                ("VS Code", t.cobalt),
            ],
        ),
        (
            "04",
            "DATABASES & STORAGE",
            "terra",
            [
                ("MongoDB", t.sage),
                ("MySQL", t.cobalt),
                ("SQLite", t.amber),
            ],
        ),
    ]

    # Render 2x2 grid inside 900x292 container with generous breathing room on all 4 panels
    # Outer header: y=0..44; Panel row 1: y=58..166 (h=108); Panel row 2: y=178..280 (h=102)
    panel_coords = [
        (16, 58, 428, 108),
        (456, 58, 428, 108),
        (16, 178, 428, 102),
        (456, 178, 428, 102),
    ]

    panel_svgs = []
    for (idx, heading, accent_key, items), (px, py, pw, ph) in zip(panels, panel_coords):
        accent = getattr(t, accent_key)
        accent_bg = getattr(t, f"{accent_key}_bg")

        # Lay out crisp skill pills wrapping nicely into 1-2 rows
        pill_els = []
        cx = 14
        cy = 44
        for name, dot_color in items:
            pill_w = max(58, int(len(name) * 7.0 + 26))
            if cx + pill_w > pw - 12:
                cx = 14
                cy += 28
            pill_els.append(
                f'<rect x="{cx}" y="{cy}" width="{pill_w}" height="22" rx="5" fill="{t.surface}" stroke="{t.border}" stroke-width="1"/>'
                f'<circle cx="{cx + 10}" cy="{cy + 11}" r="2.8" fill="{dot_color}"/>'
                f'<text x="{cx + 19}" y="{cy + 14.8}" class="mono" font-size="10.5" font-weight="500" fill="{t.ink}">{esc(name)}</text>'
            )
            cx += pill_w + 8

        # Optional helpful subtitle for Databases panel cleanly spaced below pills
        extra_note = ""
        if idx == "04":
            extra_note = (
                f'<text x="14" y="86" class="mono" font-size="9.5" fill="{t.ink_muted}">'
                f'NOSQL DOCUMENTS · RELATIONAL SQL · EMBEDDED STORES</text>'
            )

        panel_svgs.append(f'''
    <g transform="translate({px}, {py})">
      <rect x="0" y="0" width="{pw}" height="{ph}" rx="9" fill="{t.surface_alt}" stroke="{t.border_subtle}" stroke-width="1"/>
      <text x="14" y="23" class="mono" font-size="10.5" font-weight="700" fill="{t.ink}" letter-spacing="1.1">{idx} · {esc(heading)}</text>
      <!-- Explicit LEARNING badge on every panel -->
      <rect x="{pw - 86}" y="10" width="72" height="19" rx="4" fill="{accent_bg}" stroke="{accent}" stroke-opacity="0.4" stroke-width="1"/>
      <circle cx="{pw - 76}" cy="19.5" r="2.3" fill="{accent}"/>
      <text x="{pw - 69}" y="22.8" class="mono" font-size="8.8" font-weight="700" fill="{accent}" letter-spacing="0.7">LEARNING</text>
      <line x1="14" y1="34" x2="{pw - 14}" y2="34" stroke="{t.border_subtle}" stroke-width="1"/>
      {"".join(pill_els)}
      {extra_note}
    </g>''')

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="900" height="296" viewBox="0 0 900 296" role="img" aria-label="Active Learning Stack and Databases">
  <defs>
    <style>
      .sans {{ font-family: {FONT_SANS}; }}
      .mono {{ font-family: {FONT_MONO}; }}
      @keyframes pulseDot {{
        0%, 100% {{ opacity: 1; }}
        50% {{ opacity: 0.35; }}
      }}
      .pdot {{ animation: pulseDot 2.2s ease-in-out infinite; }}
    </style>
  </defs>
  <rect x="0.5" y="0.5" width="899" height="295" rx="12" fill="{t.surface}" stroke="{t.border}" stroke-width="1"/>

  <!-- Top Section Bar -->
  <text x="20" y="28" class="mono" font-size="11.5" font-weight="700" fill="{t.ink}" letter-spacing="1.4">ACTIVE LEARNING STACK &amp; DATABASES</text>
  <g transform="translate(650, 14)">
    <rect x="0" y="0" width="232" height="22" rx="5" fill="{t.amber_bg}" stroke="{t.amber}" stroke-opacity="0.4" stroke-width="1"/>
    <circle cx="13" cy="11" r="3" fill="{t.amber}" class="pdot"/>
    <text x="23" y="14.5" class="mono" font-size="9.5" font-weight="700" fill="{t.amber}" letter-spacing="0.8">EVERY TOOL ACTIVELY IN PROGRESS</text>
  </g>
  <line x1="0.5" y1="44" x2="899.5" y2="44" stroke="{t.border}" stroke-width="1"/>

  {"".join(panel_svgs)}
</svg>'''


def build_focus_card(t: Theme) -> str:
    """
    368 x 190 Companion Card placed right beside the 520 x 190 auto-scanned
    Languages card (520 + 12 + 368 = 900px, identical 190px height!).
    """
    rows = [
        ("STUDYING", "B.Tech CSE · Data Science", t.cobalt),
        ("BUILDING", "Agentic AI & Campus Apps", t.amber),
        ("LEARNING", "Docker, CI/CD & Neural Nets", t.sage),
        ("TARGET", "AI/ML & Data Eng Internships", t.terra),
    ]
    row_els = []
    y = 66
    for label, val, color in rows:
        row_els.append(
            f'<circle cx="24" cy="{y - 4}" r="3" fill="{color}"/>'
            f'<text x="36" y="{y}" class="mono" font-size="9.8" font-weight="700" fill="{t.ink_muted}" letter-spacing="0.9">{label}</text>'
            f'<text x="116" y="{y}" class="sans" font-size="12.5" font-weight="600" fill="{t.ink}">{esc(val)}</text>'
        )
        y += 28

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="368" height="190" viewBox="0 0 368 190" role="img" aria-label="Current Focus and Engineering Trajectory">
  <defs>
    <style>
      .sans {{ font-family: {FONT_SANS}; }}
      .mono {{ font-family: {FONT_MONO}; }}
    </style>
  </defs>
  <rect x="0.5" y="0.5" width="367" height="189" rx="12" fill="{t.surface}" stroke="{t.border}" stroke-width="1"/>
  <rect x="20" y="0.5" width="44" height="2.5" rx="1.25" fill="{t.amber}"/>

  <text x="20" y="30" class="sans" font-size="15.5" font-weight="700" fill="{t.amber}">Current Focus</text>
  <text x="348" y="29" text-anchor="end" class="mono" font-size="9.5" fill="{t.ink_muted}" letter-spacing="0.9">STUDENT TRACK</text>
  <line x1="20" y1="42" x2="348" y2="42" stroke="{t.border_subtle}" stroke-width="1"/>

  {"".join(row_els)}

  <!-- Subtle bottom quote/signature -->
  <line x1="20" y1="164" x2="348" y2="164" stroke="{t.border_subtle}" stroke-width="1"/>
  <text x="20" y="180" class="mono" font-size="9.2" fill="{t.ink_muted}" letter-spacing="0.6">LEFT CARD AUTO-SCANS ALL REPOS BY USAGE ←</text>
</svg>'''


def build_footer(t: Theme) -> str:
    """
    900 x 64 Minimalist Architectural Signature Footer with subtle animated signal wave.
    """
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="900" height="64" viewBox="0 0 900 64" role="img" aria-label="Aditya Prakash Footer">
  <defs>
    <linearGradient id="foot-wave-{t.name}" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t.cobalt}" stop-opacity="0"/>
      <stop offset="30%" stop-color="{t.cobalt}" stop-opacity="0.7"/>
      <stop offset="50%" stop-color="{t.amber}" stop-opacity="0.9"/>
      <stop offset="70%" stop-color="{t.sage}" stop-opacity="0.7"/>
      <stop offset="100%" stop-color="{t.sage}" stop-opacity="0"/>
    </linearGradient>
    <style>
      .mono {{ font-family: {FONT_MONO}; }}
      .sans {{ font-family: {FONT_SANS}; }}
      @keyframes waveSlide {{
        from {{ stroke-dashoffset: 48; }}
        to {{ stroke-dashoffset: 0; }}
      }}
      .wline {{
        stroke-dasharray: 12 12;
        animation: waveSlide 3.2s linear infinite;
      }}
    </style>
  </defs>
  <rect x="0.5" y="0.5" width="899" height="63" rx="12" fill="{t.surface}" stroke="{t.border}" stroke-width="1"/>
  <!-- Subtle animated architectural wave at top edge -->
  <line x1="24" y1="12" x2="876" y2="12" stroke="url(#foot-wave-{t.name})" stroke-width="1.4" class="wline"/>

  <text x="24" y="42" class="mono" font-size="11" font-weight="600" fill="{t.ink}">ADITYA PRAKASH</text>
  <text x="150" y="42" class="mono" font-size="10.5" fill="{t.ink_muted}">// CSE (DATA SCIENCE) · BUILT WITH PRECISION &amp; CURIOSITY</text>
  <text x="876" y="42" text-anchor="end" class="mono" font-size="10.5" font-weight="600" fill="{t.amber}">OPEN FOR COLLABORATION</text>
</svg>'''


def write_and_validate(filename: str, svg_content: str) -> None:
    """Write SVG to assets/ and validate well-formed XML immediately."""
    ET.fromstring(svg_content)  # Raises ParseError if malformed
    out_path = ASSETS_DIR / filename
    out_path.write_text(svg_content, encoding="utf-8", newline="\n")


def main() -> None:
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)

    # Vector icons for action buttons (centered at 0,0 within 16x16 box)
    icon_linkedin = '<rect x="-6" y="-6" width="12" height="12" rx="2"/><path d="M-3 -1 v4 M-3 -3.5 v0.2 M0 3 v-2.5 a1.5 1.5 0 0 1 3 0 V3"/>'
    icon_mail = '<rect x="-6.5" y="-4.5" width="13" height="9" rx="1.5"/><path d="M-6 -4 L0 1 L6 -4"/>'
    icon_globe = '<circle cx="0" cy="0" r="6"/><path d="M-6 0 h12 M0 -6 a3.5 6 0 0 1 0 12 a3.5 6 0 0 1 0 -12"/>'
    icon_cap = '<path d="M-7 -1 L0 -5 L7 -1 L0 3 Z M-4.5 1 v3.5 c0 1 2 2 4.5 2 s4.5 -1 4.5 -2 V1"/>'

    # Vector emblems for the 4 project cards (centered at 0,0 within 20x20 box)
    emblem_eye = '<path d="M-8 0 C-5 -5 5 -5 8 0 C5 5 -5 5 -8 0 Z"/><circle cx="0" cy="0" r="2.6"/>'
    emblem_shield = '<path d="M0 -8 L7 -5 v5 c0 4.5 -3 7.5 -7 9 c-4 -1.5 -7 -4.5 -7 -9 v-5 Z"/><path d="M-3 0 L-1 2.2 L3.5 -2.2"/>'
    emblem_campus = '<path d="M-7 6 h14 M-5 6 v-6 M0 6 v-6 M5 6 v-6 M-7 0 L0 -6 L7 0 Z"/>'
    emblem_cube = '<polygon points="0,-7.5 7,-3.5 7,3.5 0,7.5 -7,3.5 -7,-3.5"/><path d="M0 0 L0 7.5 M0 0 L7 -3.5 M0 0 L-7 -3.5"/>'

    generated: List[str] = []

    for mode, theme in THEMES.items():
        # 1. Hero Masthead
        fname = f"hero-{mode}.svg"
        write_and_validate(fname, build_hero(theme))
        generated.append(fname)

        # 2. Action Bar Buttons (sum of widths + gaps fits comfortably inside 900px)
        buttons = [
            (f"btn-linkedin-{mode}.svg", 168, "LinkedIn", "", "cobalt", icon_linkedin, True),
            (f"btn-email-{mode}.svg", 246, "adityaorinal@gmail.com", "", "amber", icon_mail, True),
            (f"btn-demo-{mode}.svg", 206, "Live 3D Web Demo", "", "sage", icon_globe, True),
            (f"btn-edu-{mode}.svg", 232, "VIT Bhopal · CSE DS", "", "terra", icon_cap, False),
        ]
        for bname, bw, blabel, bsub, bacc, bico, barrow in buttons:
            write_and_validate(bname, build_action_button(theme, bw, blabel, bsub, bacc, bico, barrow))
            generated.append(bname)

        # 3. 2x2 Selected Builds Clickable Bento Cards
        cards = [
            (
                f"card-ai-{mode}.svg",
                "01",
                "Rem AI Companion",
                "ai.companion",
                "AUTONOMOUS AI",
                "Living desktop AI companion with real-time screen",
                "vision, cognitive distillation & natural RL.",
                "Python",
                "#3572A5",
                ["Vision", "RL", "Agents"],
                "amber",
                emblem_eye,
            ),
            (
                f"card-guardian-{mode}.svg",
                "02",
                "Project Guardian",
                "project-gurdian",
                "SPEECH AI",
                "Windows habit & GitHub commit auditor paired with",
                "an AI speech-to-speech Japanese & Kanji academy.",
                "Python",
                "#3572A5",
                ["Voice AI", "Automation"],
                "cobalt",
                emblem_shield,
            ),
            (
                f"card-vitlife-{mode}.svg",
                "03",
                "VIT Life Portal",
                "VITLIFE",
                "★ 2 · CAMPUS",
                "All-in-one university platform for VIT Bhopal:",
                "timetable, PYQs, clubs, roadmaps & live events.",
                "JavaScript",
                "#F1E05A",
                ["Python", "Full-Stack"],
                "sage",
                emblem_campus,
            ),
            (
                f"card-anime-{mode}.svg",
                "04",
                "Anime Club 3D",
                "anime-club",
                "LIVE · 3D WEB",
                "Cinematic scroll-driven software-rendered 3D event",
                "booking experience with live QR gate scanner.",
                "TypeScript",
                "#3178C6",
                ["3D Canvas", "Pages"],
                "terra",
                emblem_cube,
            ),
        ]
        for cargs in cards:
            write_and_validate(cargs[0], build_project_card(theme, *cargs[1:]))
            generated.append(cargs[0])

        # 4. Learning Stack + Dedicated Databases Panel
        fname = f"stack-{mode}.svg"
        write_and_validate(fname, build_learning_stack(theme))
        generated.append(fname)

        # 5. Companion Current Focus Card (exact 368x190 match for top-langs 520x190)
        fname = f"focus-{mode}.svg"
        write_and_validate(fname, build_focus_card(theme))
        generated.append(fname)

        # 6. Signature Footer
        fname = f"footer-{mode}.svg"
        write_and_validate(fname, build_footer(theme))
        generated.append(fname)

    print(f"Successfully generated and XML-validated {len(generated)} SVG assets in {ASSETS_DIR}")


if __name__ == "__main__":
    main()
