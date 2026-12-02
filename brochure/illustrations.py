"""Bespoke corporate-editorial SVG illustrations & QR helpers for AWS SCD Pune 2026 Brochure.
Palette strictly anchored to the website & design brief:
  - Near Black: #010101 / #141414
  - Warm Beige / Cream: #DCD4C2 / #ECE6D8 / #F5F1E8 / #CDC3AF
  - Vermilion Red-Orange: #FD0B03 / #9F180F
  - AWS Orange: #FF9900
  - Warm Brown & Muted Grey: #5C413C / #524E46 / #8D897F
"""

import base64
import os
import qrcode
import qrcode.image.svg


def load_asset_data_uri(path: str, mime: str) -> str:
    """Read a local image/SVG asset and encode as a self-contained data URI."""
    with open(path, "rb") as f:
        raw = f.read()
    b64 = base64.b64encode(raw).decode("ascii")
    return f"data:{mime};base64,{b64}"


def make_qr_svg(data: str, fg: str = "#010101", bg: str = "#ECE6D8") -> str:
    """Generate a crisp, scannable pure-SVG QR code with zero raster blur."""
    qr = qrcode.QRCode(
        version=None,
        error_correction=qrcode.constants.ERROR_CORRECT_M,
        box_size=10,
        border=1,
    )
    qr.add_data(data)
    qr.make(fit=True)
    matrix = qr.get_matrix()
    n = len(matrix)
    rects = []
    for r, row in enumerate(matrix):
        for c, val in enumerate(row):
            if val:
                rects.append(f'<rect x="{c}" y="{r}" width="1" height="1" fill="{fg}"/>')
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {n} {n}" '
        f'width="100%" height="100%" shape-rendering="crispEdges">'
        f'<rect width="{n}" height="{n}" fill="{bg}"/>'
        + "".join(rects)
        + "</svg>"
    )


def svg_cover_art() -> str:
    """Page 01: Full-bleed vertical architectural cloud monoliths + sweeping curve lines + builder silhouettes."""
    waves = []
    for i in range(18):
        dy = i * 14
        dx = i * 5
        opacity = 0.28 + (i / 18) * 0.62
        stroke = "#FF9900" if i % 3 == 0 else ("#FD0B03" if i % 3 == 1 else "#DCD4C2")
        waves.append(
            f'<path d="M {24 + dx},980 C {120 + dx * 0.6},{660 - dy * 0.5} '
            f'{290 - dx * 0.4},{540 + dy * 0.4} {420},{185 + dy * 0.85}" '
            f'fill="none" stroke="{stroke}" stroke-width="1.35" opacity="{opacity:.2f}"/>'
        )
    return f"""
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 420 980" width="100%" height="100%" preserveAspectRatio="xMidYMid slice">
  <defs>
    <pattern id="coverGrid" width="28" height="28" patternUnits="userSpaceOnUse">
      <path d="M 28 0 L 0 0 0 28" fill="none" stroke="#DCD4C2" stroke-width="0.6" opacity="0.14"/>
    </pattern>
  </defs>
  <rect width="420" height="980" fill="#010101"/>
  <rect width="420" height="980" fill="url(#coverGrid)"/>

  <!-- Top Telemetry Coordinate Band -->
  <g stroke="#FF9900" stroke-width="1.6" fill="none">
    <path d="M 26,68 L 26,38 L 56,38"/>
    <path d="M 394,68 L 394,38 L 364,38"/>
  </g>
  <text x="40" y="59" font-family="Space Mono, monospace" font-size="10.5" fill="#8D897F">PNQ // 18.5793° N · 73.9818° E</text>
  <text x="380" y="59" text-anchor="end" font-family="Space Mono, monospace" font-size="10.5" fill="#FF9900">[SCD 26]</text>

  <!-- Sweeping Architectural Wave Field -->
  <g>{''.join(waves)}</g>

  <!-- Upper Orbital Cloud Halo -->
  <circle cx="210" cy="222" r="132" fill="none" stroke="#DCD4C2" stroke-width="1" stroke-dasharray="4 6" opacity="0.35"/>
  <path d="M 78,318 A 132,132 0 0 1 342,318" fill="none" stroke="#FF9900" stroke-width="2.4" stroke-dasharray="6 5"/>
  <circle cx="210" cy="210" r="34" fill="#FD0B03"/>
  <circle cx="210" cy="210" r="46" fill="none" stroke="#DCD4C2" stroke-width="1.5"/>

  <!-- Network Nodes -->
  <g stroke="#DCD4C2" stroke-width="1.4">
    <line x1="64" y1="358" x2="210" y2="210" stroke-dasharray="4 4"/>
    <line x1="210" y1="210" x2="362" y2="338" stroke-dasharray="4 4"/>
    <line x1="362" y1="338" x2="310" y2="460" stroke-dasharray="4 4"/>
    <circle cx="64" cy="358" r="8" fill="#DCD4C2"/>
    <circle cx="362" cy="338" r="10" fill="#FF9900" stroke="#010101"/>
  </g>

  <!-- Abstract Architectural Monoliths -->
  <g stroke="#DCD4C2" stroke-width="1.5">
    <rect x="34" y="495" width="72" height="335" fill="#141414"/>
    <rect x="106" y="405" width="84" height="425" fill="#1E1C19"/>
    <rect x="190" y="315" width="88" height="515" fill="#0D0D0D"/>
    <rect x="278" y="445" width="76" height="385" fill="#1A1815"/>
    <rect x="354" y="535" width="38" height="295" fill="#121110"/>
    <!-- Vermilion & Orange Accent Slabs -->
    <rect x="190" y="315" width="88" height="22" fill="#FD0B03" stroke="none"/>
    <rect x="106" y="405" width="84" height="15" fill="#FF9900" stroke="none"/>
    <rect x="34" y="495" width="72" height="11" fill="#DCD4C2" stroke="none"/>
    <rect x="278" y="445" width="76" height="10" fill="#FF9900" stroke="none"/>
  </g>

  <!-- Architectural Horizon Platform -->
  <rect x="22" y="830" width="376" height="6" fill="#DCD4C2"/>

  <!-- Simplified Corporate Builder Silhouettes on Platform -->
  <g fill="#ECE6D8">
    <circle cx="72" cy="748" r="12"/>
    <path d="M 55,764 L 89,764 L 94,798 L 83,798 L 79,830 L 65,830 L 61,798 L 50,798 Z"/>
    <circle cx="234" cy="728" r="14" fill="#FF9900"/>
    <path d="M 214,746 L 254,746 L 261,790 L 246,790 L 242,830 L 226,830 L 222,790 L 207,790 Z" fill="#ECE6D8"/>
    <rect x="246" y="754" width="22" height="16" fill="#FD0B03" stroke="#010101" stroke-width="1"/>
    <circle cx="322" cy="750" r="11"/>
    <path d="M 307,765 L 337,765 L 341,798 L 330,798 L 327,830 L 317,830 L 314,798 L 303,798 Z" fill="#8D897F"/>
  </g>

  <!-- Bottom Margin Callout -->
  <text x="34" y="896" font-family="Space Mono, monospace" font-size="10.5" fill="#8D897F">BUILT FOR STUDENT BUILDERS // PUNE, IN</text>
  <rect x="34" y="912" width="90" height="4" fill="#FD0B03"/>
  <rect x="132" y="912" width="40" height="4" fill="#FF9900"/>
</svg>"""


def svg_who_are_we() -> str:
    """Page 03 Divider: Simplified corporate silhouettes assembling cloud architectural blocks."""
    return """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 540 620" width="100%" height="100%">
  <rect width="540" height="620" fill="#ECE6D8"/>
  <!-- Sweeping Editorial Arch Curve -->
  <path d="M 0,620 L 0,180 C 120,70 360,70 540,220 L 540,620 Z" fill="#DCD4C2"/>
  <path d="M 40,540 A 230,230 0 0 1 500,540" fill="none" stroke="#010101" stroke-width="2"/>
  <path d="M 90,540 A 180,180 0 0 1 450,540" fill="none" stroke="#8D897F" stroke-width="1.2" stroke-dasharray="5 5"/>

  <!-- Central Geometric Modular Structure -->
  <rect x="145" y="420" width="110" height="120" fill="#010101"/>
  <rect x="285" y="420" width="110" height="120" fill="#010101"/>
  <rect x="215" y="300" width="110" height="110" fill="#FD0B03" stroke="#010101" stroke-width="2"/>
  <rect x="190" y="210" width="160" height="72" fill="#FF9900" stroke="#010101" stroke-width="2"/>
  <!-- Cloud Pixel Grid inside top block -->
  <g fill="#010101">
    <rect x="242" y="232" width="12" height="12"/>
    <rect x="256" y="232" width="12" height="12"/>
    <rect x="270" y="232" width="12" height="12"/>
    <rect x="228" y="246" width="12" height="12"/>
    <rect x="284" y="246" width="12" height="12"/>
    <rect x="242" y="260" width="40" height="8"/>
  </g>

  <!-- Connector Nodes -->
  <line x1="270" y1="120" x2="270" y2="210" stroke="#010101" stroke-width="1.5" stroke-dasharray="4 4"/>
  <circle cx="270" cy="112" r="14" fill="#010101"/>
  <circle cx="270" cy="112" r="6" fill="#FF9900"/>

  <!-- 3 Collaborative Builder Silhouettes -->
  <!-- Left Builder -->
  <g>
    <circle cx="110" cy="396" r="16" fill="#010101"/>
    <path d="M 88,418 L 132,418 L 146,472 L 128,476 L 122,540 L 98,540 L 92,476 L 76,472 Z" fill="#524E46"/>
    <!-- Arm connecting block -->
    <path d="M 128,424 L 185,375" stroke="#010101" stroke-width="7" stroke-linecap="round"/>
  </g>
  <!-- Right Builder -->
  <g>
    <circle cx="432" cy="396" r="16" fill="#010101"/>
    <path d="M 410,418 L 454,418 L 468,472 L 450,476 L 444,540 L 420,540 L 414,476 L 398,472 Z" fill="#010101"/>
    <path d="M 412,424 L 352,375" stroke="#FD0B03" stroke-width="7" stroke-linecap="round"/>
  </g>
  <!-- Center Elevated Architect Silhouette -->
  <g>
    <circle cx="270" cy="158" r="14" fill="#010101"/>
    <path d="M 252,175 L 288,175 L 296,210 L 244,210 Z" fill="#010101"/>
  </g>

  <!-- Base Datum Line -->
  <rect x="40" y="540" width="460" height="4" fill="#010101"/>
  <text x="48" y="572" font-family="Space Mono, monospace" font-size="11" font-weight="700" fill="#524E46">FIG 01 // ARCHITECTURAL COMMUNITY COLLABORATION</text>
</svg>"""


def svg_who_mini() -> str:
    """Page 04 inline conceptual illustration: Builder Bridge & Ecosystem Nodes."""
    return """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 420 150" width="100%" height="100%">
  <rect width="420" height="150" fill="#ECE6D8" stroke="#010101" stroke-width="1.5"/>
  <line x1="20" y1="125" x2="400" y2="125" stroke="#010101" stroke-width="2"/>
  <g stroke="#010101" stroke-width="1.5" fill="none">
    <path d="M 65,125 L 65,65 L 170,65 L 170,125"/>
    <path d="M 250,125 L 250,48 L 355,48 L 355,125"/>
    <path d="M 170,82 Q 210,38 250,82" stroke="#FD0B03" stroke-width="2.5"/>
  </g>
  <rect x="85" y="42" width="65" height="23" fill="#FF9900" stroke="#010101" stroke-width="1.5"/>
  <rect x="270" y="28" width="65" height="20" fill="#010101"/>
  <circle cx="210" cy="36" r="10" fill="#FD0B03" stroke="#010101" stroke-width="1.5"/>
  <!-- Mini Figures -->
  <circle cx="42" cy="92" r="7" fill="#010101"/>
  <rect x="35" y="101" width="14" height="24" fill="#524E46"/>
  <circle cx="210" cy="92" r="7" fill="#010101"/>
  <rect x="203" y="101" width="14" height="24" fill="#FD0B03"/>
  <circle cx="378" cy="92" r="7" fill="#010101"/>
  <rect x="371" y="101" width="14" height="24" fill="#010101"/>
</svg>"""


def svg_our_reach() -> str:
    """Page 05 Divider: Abstract global connectivity & Pune network orbital artwork."""
    return """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 560 560" width="100%" height="100%">
  <rect width="560" height="560" fill="#010101"/>
  <!-- Concentric Orbital Meridian Rings -->
  <g fill="none" stroke="#DCD4C2" opacity="0.25">
    <circle cx="280" cy="280" r="220" stroke-width="1"/>
    <circle cx="280" cy="280" r="165" stroke-width="1" stroke-dasharray="6 4"/>
    <circle cx="280" cy="280" r="110" stroke-width="1.2"/>
    <ellipse cx="280" cy="280" rx="220" ry="88" stroke-width="1" transform="rotate(-24 280 280)"/>
    <ellipse cx="280" cy="280" rx="220" ry="88" stroke-width="1" transform="rotate(24 280 280)"/>
  </g>
  <!-- Crosshair Axis -->
  <line x1="20" y1="280" x2="540" y2="280" stroke="#8D897F" stroke-width="0.8" opacity="0.4"/>
  <line x1="280" y1="20" x2="280" y2="540" stroke="#8D897F" stroke-width="0.8" opacity="0.4"/>

  <!-- Network Vector Connections -->
  <g stroke="#FF9900" stroke-width="1.8">
    <line x1="280" y1="280" x2="120" y2="145"/>
    <line x1="280" y1="280" x2="435" y2="155"/>
    <line x1="280" y1="280" x2="112" y2="395"/>
    <line x1="280" y1="280" x2="445" y2="410"/>
    <line x1="280" y1="280" x2="280" y2="74"/>
    <line x1="120" y1="145" x2="280" y2="74" stroke="#DCD4C2" stroke-width="1" stroke-dasharray="3 3"/>
    <line x1="435" y1="155" x2="280" y2="74" stroke="#DCD4C2" stroke-width="1" stroke-dasharray="3 3"/>
    <line x1="112" y1="395" x2="445" y2="410" stroke="#FD0B03" stroke-width="1.4" stroke-dasharray="4 4"/>
  </g>

  <!-- Central Pune SBG Hub -->
  <circle cx="280" cy="280" r="46" fill="#FD0B03" stroke="#DCD4C2" stroke-width="2"/>
  <circle cx="280" cy="280" r="24" fill="#010101"/>
  <circle cx="280" cy="280" r="9" fill="#FF9900"/>

  <!-- Satellite Community Nodes with Mini Silhouettes -->
  <g>
    <circle cx="120" cy="145" r="28" fill="#DCD4C2" stroke="#010101" stroke-width="2"/>
    <circle cx="120" cy="138" r="6" fill="#010101"/>
    <path d="M 109,158 C 109,149 131,149 131,158" fill="#010101"/>

    <circle cx="435" cy="155" r="28" fill="#FF9900" stroke="#010101" stroke-width="2"/>
    <circle cx="435" cy="148" r="6" fill="#010101"/>
    <path d="M 424,168 C 424,159 446,159 446,168" fill="#010101"/>

    <circle cx="112" cy="395" r="26" fill="#ECE6D8"/>
    <circle cx="112" cy="389" r="6" fill="#FD0B03"/>
    <path d="M 101,407 C 101,398 123,398 123,407" fill="#010101"/>

    <circle cx="445" cy="410" r="26" fill="#524E46" stroke="#DCD4C2" stroke-width="1.5"/>
    <circle cx="445" cy="404" r="6" fill="#ECE6D8"/>
    <path d="M 434,422 C 434,413 456,413 456,422" fill="#ECE6D8"/>

    <circle cx="280" cy="74" r="22" fill="#ECE6D8"/>
    <rect x="272" y="66" width="16" height="16" fill="#FD0B03"/>
  </g>

  <text x="280" y="528" text-anchor="middle" font-family="Space Mono, monospace" font-size="11" fill="#8D897F">FIG 02 // GLOBAL AWS NETWORK -> PUNE BUILDER TOPOLOGY</text>
</svg>"""


def svg_past_events() -> str:
    """Page 07 Divider: Geometric architectural stage & timeline blocks."""
    return """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 540 540" width="100%" height="100%">
  <rect width="540" height="540" fill="#DCD4C2"/>
  <!-- Architectural Stage Frame -->
  <rect x="45" y="45" width="450" height="450" fill="#ECE6D8" stroke="#010101" stroke-width="2"/>
  <!-- Diagonal Spotlight Cones -->
  <polygon points="140,45 270,45 350,410 70,410" fill="#FF9900" opacity="0.16"/>
  <polygon points="310,45 430,45 480,410 210,410" fill="#FD0B03" opacity="0.10"/>

  <!-- Stepped Architectural Timeline Blocks -->
  <rect x="80" y="340" width="90" height="70" fill="#8D897F" stroke="#010101" stroke-width="1.5"/>
  <rect x="190" y="280" width="100" height="130" fill="#524E46" stroke="#010101" stroke-width="1.5"/>
  <rect x="310" y="210" width="120" height="200" fill="#010101"/>
  <rect x="310" y="210" width="120" height="18" fill="#FD0B03"/>
  <rect x="190" y="280" width="100" height="14" fill="#FF9900"/>

  <!-- Keynote Speaker Silhouette on tallest stage block -->
  <circle cx="370" cy="146" r="14" fill="#010101"/>
  <path d="M 350,164 L 390,164 L 396,210 L 344,210 Z" fill="#010101"/>
  <!-- Attendee Silhouettes on Steps -->
  <circle cx="125" cy="306" r="11" fill="#010101"/>
  <path d="M 110,320 L 140,320 L 143,340 L 107,340 Z" fill="#010101"/>
  <circle cx="240" cy="244" r="12" fill="#010101"/>
  <path d="M 224,259 L 256,259 L 260,280 L 220,280 Z" fill="#FD0B03"/>

  <!-- Progression Curve -->
  <path d="M 75,305 Q 210,200 345,140" fill="none" stroke="#FD0B03" stroke-width="2.2" stroke-dasharray="5 4"/>
  <rect x="70" y="410" width="400" height="5" fill="#010101"/>
  <text x="80" y="458" font-family="Space Mono, monospace" font-size="11" font-weight="700" fill="#010101">FIG 03 // BOOTCAMPS · STUDY JAMS · HANDS-ON LABS</text>
</svg>"""


def svg_event_overview() -> str:
    """Page 11 Divider: Architectural conference hall & cloud portal."""
    return """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 540 540" width="100%" height="100%">
  <rect width="540" height="540" fill="#010101"/>
  <!-- Architectural Perspective Grid -->
  <polygon points="0,0 160,110 160,420 0,540" fill="#141414" stroke="#33302B" stroke-width="1.5"/>
  <polygon points="540,0 380,110 380,420 540,540" fill="#141414" stroke="#33302B" stroke-width="1.5"/>
  <rect x="160" y="110" width="220" height="310" fill="#ECE6D8" stroke="#010101" stroke-width="2"/>
  <!-- Light Band Inside Hall -->
  <rect x="160" y="110" width="220" height="36" fill="#FD0B03"/>
  <rect x="160" y="146" width="220" height="14" fill="#FF9900"/>
  <!-- Geometric Stage Screen -->
  <rect x="194" y="188" width="152" height="92" fill="#010101"/>
  <line x1="214" y1="214" x2="326" y2="214" stroke="#FF9900" stroke-width="4"/>
  <line x1="214" y1="234" x2="296" y2="234" stroke="#DCD4C2" stroke-width="2.5"/>
  <line x1="214" y1="252" x2="274" y2="252" stroke="#FD0B03" stroke-width="2.5"/>
  <!-- Speaker Silhouette at Stage -->
  <circle cx="270" cy="316" r="14" fill="#010101"/>
  <path d="M 248,334 L 292,334 L 304,420 L 236,420 Z" fill="#010101"/>
  <!-- Tiered Audience Row Silhouettes -->
  <g fill="#DCD4C2">
    <circle cx="95" cy="456" r="11"/><rect x="82" y="470" width="26" height="45"/>
    <circle cx="155" cy="448" r="11"/><rect x="142" y="462" width="26" height="53"/>
    <circle cx="385" cy="448" r="11"/><rect x="372" y="462" width="26" height="53"/>
    <circle cx="445" cy="456" r="11"/><rect x="432" y="470" width="26" height="45"/>
  </g>
  <rect x="40" y="512" width="460" height="4" fill="#FF9900"/>
</svg>"""


def svg_venue_map() -> str:
    """Page 12: Clean architectural radar map for Seasons 24, Wagholi, Pune (inspired by src/venue.ts)."""
    return """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 560 300" width="100%" height="100%">
  <defs>
    <pattern id="mapGrid" width="28" height="28" patternUnits="userSpaceOnUse">
      <path d="M 28 0 L 0 0 0 28" fill="none" stroke="rgba(1,1,1,0.10)" stroke-width="1"/>
    </pattern>
  </defs>
  <rect width="560" height="300" fill="#ECE6D8" stroke="#010101" stroke-width="2"/>
  <rect width="560" height="300" fill="url(#mapGrid)"/>

  <!-- Minor Local Street Grid -->
  <g stroke="#B8B1A4" stroke-width="1.2" fill="none">
    <path d="M 35,70 L 160,65 L 220,105 L 330,85 L 440,55"/>
    <path d="M 100,245 L 210,235 L 315,260 L 460,240"/>
    <path d="M 220,105 L 245,190 M 330,85 L 360,210"/>
  </g>

  <!-- Secondary Collector Roads -->
  <g stroke="#524E46" stroke-width="2.4" fill="none">
    <path d="M 65,260 C 110,210 140,185 170,175"/>
    <path d="M 300,150 C 310,105 322,60 335,28"/>
    <path d="M 420,115 C 445,165 480,215 520,255"/>
  </g>

  <!-- Primary Arterial: Pune - Ahmednagar Hwy -->
  <path d="M 18,224 C 130,196 220,170 300,145 C 390,116 460,102 542,92"
        fill="none" stroke="#010101" stroke-width="8" stroke-linecap="round"/>
  <path d="M 18,224 C 130,196 220,170 300,145 C 390,116 460,102 542,92"
        fill="none" stroke="#ECE6D8" stroke-width="1.5" stroke-dasharray="7 6"/>

  <!-- Landmarks -->
  <g font-family="Space Mono, monospace" font-size="9" font-weight="700">
    <!-- Ramwadi Metro -->
    <rect x="28" y="232" width="136" height="22" fill="#010101"/>
    <text x="36" y="246" fill="#ECE6D8">[METRO] RAMWADI (12m)</text>
    <!-- PNQ Airport -->
    <rect x="34" y="42" width="128" height="22" fill="#DCD4C2" stroke="#010101" stroke-width="1"/>
    <text x="42" y="56" fill="#010101">[PNQ] AIRPORT (11 KM)</text>
    <!-- Wagheshwar Temple -->
    <rect x="380" y="48" width="142" height="22" fill="#DCD4C2" stroke="#010101" stroke-width="1"/>
    <text x="388" y="62" fill="#010101">WAGHESHWAR TEMPLE</text>
  </g>

  <!-- Target Reticle: Seasons 24 -->
  <circle cx="300" cy="145" r="28" fill="#FD0B03" opacity="0.18"/>
  <circle cx="300" cy="145" r="18" fill="none" stroke="#FD0B03" stroke-width="1.8" stroke-dasharray="4 3"/>
  <circle cx="300" cy="145" r="7" fill="#FD0B03" stroke="#010101" stroke-width="1.5"/>
  <rect x="318" y="128" width="160" height="34" fill="#010101"/>
  <text x="326" y="143" font-family="Space Mono, monospace" font-size="10" font-weight="700" fill="#FF9900">SEASONS 24 WAGHOLI</text>
  <text x="326" y="156" font-family="Space Mono, monospace" font-size="8.5" fill="#ECE6D8">18.5793° N · 73.9818° E</text>

  <!-- North & Scale -->
  <text x="528" y="280" text-anchor="end" font-family="Space Mono, monospace" font-size="9" font-weight="700" fill="#524E46">PUNE–NAGAR HWY · N ▲</text>
</svg>"""


def svg_speakers_podium() -> str:
    """Page 14 Browser Inset: Minimal corporate keynote speaker at architectural podium."""
    return """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 240 280" width="100%" height="100%">
  <rect width="240" height="280" fill="#ECE6D8"/>
  <!-- Architectural Halo Arcs -->
  <circle cx="120" cy="95" r="68" fill="#DCD4C2"/>
  <path d="M 48,95 A 72,72 0 0 1 192,95" fill="none" stroke="#FD0B03" stroke-width="2" stroke-dasharray="5 4"/>
  <!-- Speaker Silhouette -->
  <circle cx="120" cy="78" r="18" fill="#010101"/>
  <path d="M 86,102 L 154,102 L 166,158 L 74,158 Z" fill="#524E46"/>
  <!-- Gesturing Hand -->
  <path d="M 86,108 L 58,90" stroke="#010101" stroke-width="7" stroke-linecap="round"/>
  <!-- Podium -->
  <rect x="64" y="156" width="112" height="14" fill="#010101"/>
  <rect x="74" y="170" width="92" height="92" fill="#FD0B03" stroke="#010101" stroke-width="2"/>
  <rect x="92" y="190" width="56" height="8" fill="#FF9900"/>
  <rect x="92" y="206" width="38" height="4" fill="#ECE6D8"/>
  <!-- Mic -->
  <path d="M 152,156 Q 162,126 142,116" fill="none" stroke="#010101" stroke-width="2.5"/>
  <circle cx="140" cy="115" r="4" fill="#010101"/>
</svg>"""


def svg_audience_network() -> str:
    """Page 15 Browser Inset: Tall portrait connected diverse builder silhouettes on geometric nodes."""
    return """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 460" width="100%" height="100%" preserveAspectRatio="xMidYMid slice">
  <defs>
    <pattern id="audGrid" width="24" height="24" patternUnits="userSpaceOnUse">
      <path d="M 24 0 L 0 0 0 24" fill="none" stroke="rgba(1,1,1,0.08)" stroke-width="1"/>
    </pattern>
  </defs>
  <rect width="320" height="460" fill="#ECE6D8"/>
  <rect width="320" height="460" fill="url(#audGrid)"/>
  <!-- Concentric Community Orbit -->
  <circle cx="160" cy="222" r="128" fill="none" stroke="#8D897F" stroke-width="1" stroke-dasharray="5 4"/>
  <circle cx="160" cy="222" r="78" fill="none" stroke="#FD0B03" stroke-width="1.2" opacity="0.5"/>
  <!-- Connection Mesh -->
  <g stroke="#010101" stroke-width="1.5" stroke-dasharray="4 3">
    <line x1="74" y1="155" x2="160" y2="105"/>
    <line x1="160" y1="105" x2="246" y2="160"/>
    <line x1="74" y1="155" x2="160" y2="225"/>
    <line x1="246" y1="160" x2="160" y2="225"/>
    <line x1="160" y1="225" x2="96" y2="322"/>
    <line x1="160" y1="225" x2="226" y2="326"/>
    <line x1="96" y1="322" x2="226" y2="326"/>
  </g>
  <!-- Isometric Node Pads + Simplified Figures -->
  <g>
    <!-- Top Hub -->
    <ellipse cx="160" cy="118" rx="34" ry="12" fill="#FF9900" stroke="#010101" stroke-width="1.5"/>
    <circle cx="160" cy="74" r="11" fill="#010101"/>
    <path d="M 147,87 L 173,87 L 175,118 L 145,118 Z" fill="#010101"/>
    <!-- Left Mid -->
    <ellipse cx="74" cy="168" rx="30" ry="11" fill="#DCD4C2" stroke="#010101" stroke-width="1.5"/>
    <circle cx="74" cy="126" r="10" fill="#010101"/>
    <path d="M 62,138 L 86,138 L 88,168 L 60,168 Z" fill="#FD0B03"/>
    <!-- Right Mid -->
    <ellipse cx="246" cy="172" rx="30" ry="11" fill="#DCD4C2" stroke="#010101" stroke-width="1.5"/>
    <circle cx="246" cy="130" r="10" fill="#010101"/>
    <path d="M 234,142 L 258,142 L 260,172 L 232,172 Z" fill="#524E46"/>
    <!-- Center Bridge Node -->
    <ellipse cx="160" cy="236" rx="32" ry="11" fill="#FD0B03" stroke="#010101" stroke-width="1.5"/>
    <circle cx="160" cy="194" r="10" fill="#010101"/>
    <path d="M 148,206 L 172,206 L 174,236 L 146,236 Z" fill="#ECE6D8" stroke="#010101" stroke-width="1.5"/>
    <!-- Bottom Left -->
    <ellipse cx="96" cy="334" rx="32" ry="11" fill="#DCD4C2" stroke="#010101" stroke-width="1.5"/>
    <circle cx="96" cy="290" r="10" fill="#010101"/>
    <path d="M 84,302 L 108,302 L 110,334 L 82,334 Z" fill="#010101"/>
    <!-- Bottom Right -->
    <ellipse cx="226" cy="338" rx="32" ry="11" fill="#FF9900" stroke="#010101" stroke-width="1.5"/>
    <circle cx="226" cy="294" r="10" fill="#010101"/>
    <path d="M 214,306 L 238,306 L 240,338 L 212,338 Z" fill="#524E46"/>
  </g>
  <rect x="26" y="402" width="268" height="26" fill="#010101"/>
  <text x="160" y="419" text-anchor="middle" font-family="Space Mono, monospace" font-size="9" font-weight="700" fill="#FF9900">STUDENTS · BUILDERS · PRACTITIONERS</text>
</svg>"""


def svg_event_flow() -> str:
    """Page 16 Divider: Architectural stepped schedule & time-axis geometry."""
    return """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 540 540" width="100%" height="100%">
  <rect width="540" height="540" fill="#ECE6D8"/>
  <!-- Architectural Time Dial -->
  <circle cx="270" cy="240" r="170" fill="#DCD4C2" stroke="#010101" stroke-width="2"/>
  <circle cx="270" cy="240" r="126" fill="none" stroke="#8D897F" stroke-width="1.2" stroke-dasharray="6 4"/>
  <!-- Time Arc Sweep (08:00 to 17:00) -->
  <path d="M 105,200 A 170,170 0 1 1 415,330" fill="none" stroke="#FD0B03" stroke-width="10"/>
  <path d="M 150,122 A 170,170 0 0 1 390,122" fill="none" stroke="#FF9900" stroke-width="10"/>

  <!-- Stepped Schedule Blocks -->
  <rect x="85" y="370" width="70" height="90" fill="#010101"/>
  <rect x="170" y="325" width="70" height="135" fill="#524E46"/>
  <rect x="255" y="270" width="70" height="190" fill="#FD0B03" stroke="#010101" stroke-width="1.5"/>
  <rect x="340" y="220" width="70" height="240" fill="#FF9900" stroke="#010101" stroke-width="1.5"/>
  <rect x="425" y="310" width="50" height="150" fill="#010101"/>

  <!-- Clock Hands -->
  <line x1="270" y1="240" x2="270" y2="128" stroke="#010101" stroke-width="4" stroke-linecap="round"/>
  <line x1="270" y1="240" x2="352" y2="240" stroke="#FD0B03" stroke-width="4" stroke-linecap="round"/>
  <circle cx="270" cy="240" r="10" fill="#010101"/>

  <!-- Ascending Silhouette -->
  <circle cx="375" cy="182" r="11" fill="#010101"/>
  <path d="M 362,195 L 388,195 L 392,220 L 358,220 Z" fill="#010101"/>

  <rect x="65" y="460" width="420" height="4" fill="#010101"/>
  <text x="65" y="492" font-family="Space Mono, monospace" font-size="11" font-weight="700" fill="#010101">08:00 AM IST -> 05:00 PM IST // FULL-DAY AGENDA</text>
</svg>"""


def svg_tiers_bridge() -> str:
    """Page 18 Divider: Architectural bridge linking Corporate Sponsors & Student Builders."""
    return """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 540 540" width="100%" height="100%">
  <rect width="540" height="540" fill="#010101"/>
  <!-- Architectural Pillars -->
  <rect x="68" y="180" width="94" height="290" fill="#DCD4C2"/>
  <rect x="378" y="180" width="94" height="290" fill="#DCD4C2"/>
  <rect x="68" y="180" width="94" height="22" fill="#FF9900"/>
  <rect x="378" y="180" width="94" height="22" fill="#FD0B03"/>

  <!-- Keystone Span Arch -->
  <path d="M 162,255 C 210,120 330,120 378,255" fill="none" stroke="#FF9900" stroke-width="14"/>
  <path d="M 162,295 C 215,175 325,175 378,295" fill="none" stroke="#FD0B03" stroke-width="6"/>
  <polygon points="246,136 294,136 286,184 254,184" fill="#FD0B03" stroke="#DCD4C2" stroke-width="2"/>

  <!-- Pillar Silhouettes -->
  <circle cx="115" cy="144" r="13" fill="#ECE6D8"/>
  <path d="M 98,160 L 132,160 L 135,180 L 95,180 Z" fill="#ECE6D8"/>
  <circle cx="425" cy="144" r="13" fill="#ECE6D8"/>
  <path d="M 408,160 L 442,160 L 445,180 L 405,180 Z" fill="#ECE6D8"/>

  <!-- Structural Tension Lines -->
  <line x1="162" y1="340" x2="378" y2="340" stroke="#8D897F" stroke-width="1.5" stroke-dasharray="5 5"/>
  <line x1="162" y1="400" x2="378" y2="400" stroke="#8D897F" stroke-width="1.5" stroke-dasharray="5 5"/>
  <rect x="44" y="470" width="452" height="5" fill="#FF9900"/>
  <text x="270" y="505" text-anchor="middle" font-family="Space Mono, monospace" font-size="11" fill="#8D897F">SPONSORS × AWS SBG BSIOTR // VALUE ARCHITECTURE</text>
</svg>"""


def svg_why_sponsor_hero() -> str:
    """Page 22: Minimal corporate illustration of mutual partnership & growth."""
    return """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 280 280" width="100%" height="100%">
  <rect width="280" height="280" fill="#ECE6D8" stroke="#010101" stroke-width="1.5"/>
  <!-- Rising Bar Steps -->
  <rect x="28" y="198" width="44" height="54" fill="#DCD4C2" stroke="#010101" stroke-width="1.5"/>
  <rect x="86" y="160" width="44" height="92" fill="#8D897F" stroke="#010101" stroke-width="1.5"/>
  <rect x="144" y="118" width="44" height="134" fill="#FF9900" stroke="#010101" stroke-width="1.5"/>
  <rect x="202" y="72" width="48" height="180" fill="#FD0B03" stroke="#010101" stroke-width="1.5"/>
  <!-- Growth Vector -->
  <path d="M 38,166 L 106,124 L 166,86 L 226,42" fill="none" stroke="#010101" stroke-width="2.5"/>
  <polygon points="226,42 212,44 221,56" fill="#010101"/>
  <!-- Two Corporate Figures Shaking / Connecting -->
  <circle cx="96" cy="46" r="10" fill="#010101"/>
  <path d="M 84,58 L 108,58 L 114,92 L 78,92 Z" fill="#010101"/>
  <circle cx="152" cy="46" r="10" fill="#010101"/>
  <path d="M 140,58 L 164,58 L 170,92 L 134,92 Z" fill="#524E46"/>
  <line x1="108" y1="68" x2="140" y2="68" stroke="#FD0B03" stroke-width="4" stroke-linecap="round"/>
</svg>"""


def svg_pillar_icon(kind: str) -> str:
    """Minimal geometric 36x36 vector icons for Why Sponsor Us pillars."""
    icons = {
        "visibility": '<circle cx="18" cy="18" r="13" fill="none" stroke="#010101" stroke-width="2"/><circle cx="18" cy="18" r="6" fill="#FD0B03"/><circle cx="18" cy="18" r="2.2" fill="#ECE6D8"/>',
        "talent": '<circle cx="18" cy="11" r="5" fill="#010101"/><path d="M 8,30 C 8,21 28,21 28,30" fill="#FF9900" stroke="#010101" stroke-width="1.5"/><rect x="24" y="6" width="8" height="8" fill="#FD0B03"/>',
        "engagement": '<rect x="5" y="7" width="18" height="14" fill="#010101"/><rect x="13" y="15" width="18" height="14" fill="#FF9900" stroke="#010101" stroke-width="1.5"/>',
        "networking": '<circle cx="9" cy="18" r="4" fill="#010101"/><circle cx="27" cy="10" r="4" fill="#FD0B03"/><circle cx="27" cy="26" r="4" fill="#FF9900"/><line x1="13" y1="16" x2="23" y2="11" stroke="#010101" stroke-width="2"/><line x1="13" y1="20" x2="23" y2="25" stroke="#010101" stroke-width="2"/>',
        "marketing": '<polygon points="6,15 24,7 24,29 6,21" fill="#FD0B03" stroke="#010101" stroke-width="1.5"/><line x1="27" y1="12" x2="32" y2="10" stroke="#010101" stroke-width="2"/><line x1="27" y1="18" x2="33" y2="18" stroke="#010101" stroke-width="2"/><line x1="27" y1="24" x2="32" y2="26" stroke="#010101" stroke-width="2"/>',
        "csr": '<rect x="6" y="20" width="24" height="10" fill="#010101"/><polygon points="18,6 28,18 8,18" fill="#FF9900" stroke="#010101" stroke-width="1.5"/>',
    }
    body = icons.get(kind, icons["visibility"])
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 36 36" width="32" height="32">{body}</svg>'
