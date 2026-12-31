#!/usr/bin/env python3
"""Build hot-pot manga HyperFrames scenes. Every picture is inline SVG."""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
COMP = ROOT / "compositions"
COMP.mkdir(exist_ok=True)

INK = "#111111"
PAPER = "#f3ead6"
WOOD = "#c9843e"
WOOD_DARK = "#8a5424"
RED = "#c0392b"
BROTH_RED = "#b42318"
BROTH_CREAM = "#f0e0bc"
SKIN = "#f0c2a0"
SLEEVE = "#1f6f8b"
CREAM = "#fff8ee"
GREEN = "#2f7d4a"
MEAT = "#d97878"
WALL = "#e7c9a0"
NIGHT = "#2a2118"


def defs(prefix: str, seed: int) -> str:
    return f"""
    <defs>
      <filter id="{prefix}-ink" x="-6%" y="-6%" width="112%" height="112%">
        <feTurbulence type="fractalNoise" baseFrequency="0.045" numOctaves="3" seed="{seed}" result="n"/>
        <feDisplacementMap in="SourceGraphic" in2="n" scale="4" xChannelSelector="R" yChannelSelector="G"/>
      </filter>
      <filter id="{prefix}-inkb" x="-6%" y="-6%" width="112%" height="112%">
        <feTurbulence type="fractalNoise" baseFrequency="0.05" numOctaves="3" seed="{seed + 7}" result="n"/>
        <feDisplacementMap in="SourceGraphic" in2="n" scale="4" xChannelSelector="R" yChannelSelector="G"/>
      </filter>
      <clipPath id="{prefix}-c1"><polygon points="{{P1}}"/></clipPath>
      <clipPath id="{prefix}-c2"><polygon points="{{P2}}"/></clipPath>
      <clipPath id="{prefix}-c3"><polygon points="{{P3}}"/></clipPath>
    </defs>
    """


# Slightly skewed quadrilaterals, read top to bottom.
LAYOUTS = {
    "two": {
        "P1": "34,46 1046,30 1054,900 26,922",
        "P2": "26,950 1054,928 1046,1886 34,1870",
        "P3": "0,0 1,0 1,1 0,1",
    },
    "three": {
        "P1": "34,42 1046,28 1052,560 28,578",
        "P2": "28,604 1052,586 1048,1188 32,1206",
        "P3": "32,1232 1048,1214 1046,1884 34,1868",
    },
    "teach": {
        "P1": "36,40 1044,26 1050,700 30,722",
        "P2": "30,750 1050,728 1046,1288 34,1308",
        "P3": "34,1336 1046,1316 1044,1886 36,1870",
    },
}


def steam(prefix: str, x: int, y: int) -> str:
    return f"""
    <g id="{prefix}-steam" filter="url(#{prefix}-ink)" opacity="0.85">
      <path d="M{x-40} {y} C{x-52} {y-40} {x-20} {y-70} {x-36} {y-110}" fill="none" stroke="#f7f1e4" stroke-width="8" stroke-linecap="round"/>
      <path d="M{x+8} {y-6} C{x-4} {y-50} {x+28} {y-84} {x+10} {y-128}" fill="none" stroke="#f7f1e4" stroke-width="8" stroke-linecap="round"/>
      <path d="M{x+52} {y} C{x+40} {y-36} {x+70} {y-66} {x+54} {y-104}" fill="none" stroke="#efe6d4" stroke-width="7" stroke-linecap="round"/>
    </g>
    """


def pot(cx: int, cy: int, s: float = 1.0) -> str:
    rx, ry = int(210 * s), int(118 * s)
    return f"""
    <g>
      <ellipse cx="{cx}" cy="{cy + int(18*s)}" rx="{rx+18}" ry="{ry+10}" fill="{WOOD_DARK}"/>
      <ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="#3a2a22" stroke="{INK}" stroke-width="6"/>
      <path d="M{cx-rx+8} {cy} A{rx-8} {ry-8} 0 0 1 {cx} {cy-ry+8} L{cx} {cy+ry-8} A{rx-8} {ry-8} 0 0 1 {cx-rx+8} {cy} Z" fill="{BROTH_RED}"/>
      <path d="M{cx+rx-8} {cy} A{rx-8} {ry-8} 0 0 0 {cx} {cy-ry+8} L{cx} {cy+ry-8} A{rx-8} {ry-8} 0 0 0 {cx+rx-8} {cy} Z" fill="{BROTH_CREAM}"/>
      <path d="M{cx} {cy-ry+6} L{cx} {cy+ry-6}" stroke="{INK}" stroke-width="6"/>
      <circle cx="{cx-70}" cy="{cy-10}" r="10" fill="#7a120c"/>
      <circle cx="{cx-40}" cy="{cy+22}" r="8" fill="#8d1a12"/>
      <circle cx="{cx-96}" cy="{cy+18}" r="7" fill="#6e100c"/>
      <circle cx="{cx+58}" cy="{cy-6}" r="9" fill="#e8d7a8"/>
      <circle cx="{cx+92}" cy="{cy+20}" r="7" fill="#efe4c4"/>
      <ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="none" stroke="{INK}" stroke-width="6"/>
    </g>
    """


def table_fill(horizon: int = 430, shade_y: int = 980) -> str:
    return f"""
    <rect x="0" y="0" width="1080" height="1920" fill="{WALL}"/>
    <rect x="0" y="{horizon}" width="1080" height="{1920 - horizon}" fill="{WOOD}"/>
    <path d="M0 {horizon} L1080 {horizon}" stroke="{WOOD_DARK}" stroke-width="10"/>
    <ellipse cx="540" cy="{shade_y}" rx="470" ry="280" fill="{WOOD_DARK}" opacity="0.18"/>
    """


def plate(x: int, y: int, fill: str, n: int = 4) -> str:
    bits = "".join(
        f'<ellipse cx="{x - 28 + (i % 3) * 26}" cy="{y - 8 + (i // 3) * 18}" rx="16" ry="10" fill="{fill}" stroke="{INK}" stroke-width="3"/>'
        for i in range(n)
    )
    return f"""
    <g>
      <ellipse cx="{x}" cy="{y+10}" rx="78" ry="28" fill="#d9c7a4" stroke="{INK}" stroke-width="5"/>
      <ellipse cx="{x}" cy="{y}" rx="78" ry="28" fill="{CREAM}" stroke="{INK}" stroke-width="5"/>
      {bits}
    </g>
    """


def hands_chopsticks(prefix: str) -> str:
    return f"""
    <g id="{prefix}-hands" filter="url(#{prefix}-ink)">
      <path d="M150 1920 L210 1540 Q250 1460 330 1450 L390 1540 Q300 1640 286 1920 Z" fill="{SLEEVE}" stroke="{INK}" stroke-width="6"/>
      <path d="M930 1920 L870 1540 Q830 1460 750 1450 L690 1540 Q780 1640 794 1920 Z" fill="{SLEEVE}" stroke="{INK}" stroke-width="6"/>
      <path d="M250 1508 Q300 1458 360 1490 Q390 1548 340 1588 Q280 1600 250 1550 Z" fill="{SKIN}" stroke="{INK}" stroke-width="6"/>
      <path d="M830 1508 Q780 1458 720 1490 Q690 1548 740 1588 Q800 1600 830 1550 Z" fill="{SKIN}" stroke="{INK}" stroke-width="6"/>
      <path d="M318 1496 L470 1188" stroke="#5a3a22" stroke-width="10" stroke-linecap="round"/>
      <path d="M338 1508 L500 1204" stroke="#6b4528" stroke-width="10" stroke-linecap="round"/>
      <path d="M762 1496 L610 1188" stroke="#5a3a22" stroke-width="10" stroke-linecap="round"/>
      <path d="M742 1508 L580 1204" stroke="#6b4528" stroke-width="10" stroke-linecap="round"/>
    </g>
    """


def hands_stop(prefix: str) -> str:
    return f"""
    <g id="{prefix}-hands" filter="url(#{prefix}-ink)">
      <path d="M120 1920 L190 1500 Q250 1420 340 1460 L300 1920 Z" fill="{SLEEVE}" stroke="{INK}" stroke-width="6"/>
      <path d="M250 1488 Q310 1380 390 1420 Q430 1500 370 1568 Q290 1590 250 1520 Z" fill="{SKIN}" stroke="{INK}" stroke-width="6"/>
      <rect x="300" y="1310" width="36" height="120" rx="18" fill="{SKIN}" stroke="{INK}" stroke-width="6"/>
      <path d="M900 1920 L820 1560 Q780 1480 700 1500 L740 1920 Z" fill="{SLEEVE}" stroke="{INK}" stroke-width="6"/>
      <path d="M760 1520 Q700 1460 640 1500 Q620 1570 680 1610 Q750 1620 780 1560 Z" fill="{SKIN}" stroke="{INK}" stroke-width="6"/>
    </g>
    """


def hands_phone(prefix: str) -> str:
    return f"""
    <g id="{prefix}-hands" filter="url(#{prefix}-ink)">
      <path d="M300 1920 L340 1580 Q400 1500 500 1520 L470 1920 Z" fill="{SLEEVE}" stroke="{INK}" stroke-width="6"/>
      <path d="M780 1920 L740 1580 Q680 1500 580 1520 L610 1920 Z" fill="{SLEEVE}" stroke="{INK}" stroke-width="6"/>
      <rect x="430" y="1180" width="220" height="380" rx="28" fill="#1c1c1c" stroke="{INK}" stroke-width="6"/>
      <rect x="452" y="1220" width="176" height="280" rx="8" fill="#dfeaf2"/>
      <rect x="478" y="1250" width="124" height="124" fill="#111"/>
      <rect x="490" y="1262" width="28" height="28" fill="#fff"/>
      <rect x="562" y="1262" width="28" height="28" fill="#fff"/>
      <rect x="490" y="1334" width="28" height="28" fill="#fff"/>
      <rect x="526" y="1298" width="28" height="28" fill="#fff"/>
      <rect x="562" y="1334" width="28" height="28" fill="#fff"/>
      <path d="M360 1560 Q420 1500 470 1540 Q490 1600 430 1640 Q370 1630 350 1580 Z" fill="{SKIN}" stroke="{INK}" stroke-width="6"/>
      <path d="M720 1560 Q660 1500 610 1540 Q590 1600 650 1640 Q710 1630 730 1580 Z" fill="{SKIN}" stroke="{INK}" stroke-width="6"/>
    </g>
    """


def waiter(prefix: str, x: int, y: int) -> str:
    return f"""
    <g id="{prefix}-waiter" filter="url(#{prefix}-ink)">
      <ellipse cx="{x}" cy="{y+250}" rx="70" ry="16" fill="#000" opacity="0.15"/>
      <path d="M{x-70} {y+90} Q{x} {y+70} {x+70} {y+90} L{x+86} {y+230} Q{x} {y+258} {x-86} {y+230} Z" fill="#f4f0e6" stroke="{INK}" stroke-width="6"/>
      <path d="M{x-28} {y+96} L{x} {y+150} L{x+28} {y+96}" fill="#1c1c1c"/>
      <rect x="{x-16}" y="{y+168}" width="32" height="22" rx="3" fill="{RED}" stroke="{INK}" stroke-width="3"/>
      <circle cx="{x}" cy="{y+40}" r="52" fill="{SKIN}" stroke="{INK}" stroke-width="6"/>
      <path d="M{x-50} {y+28} Q{x-40} {y-20} {x} {y-24} Q{x+42} {y-18} {x+50} {y+30} Q{x+20} {y+8} {x} {y+8} Q{x-22} {y+8} {x-50} {y+28} Z" fill="#1c1a19" stroke="{INK}" stroke-width="4"/>
      <ellipse cx="{x-18}" cy="{y+42}" rx="6" ry="8" fill="{INK}"/>
      <ellipse cx="{x+18}" cy="{y+42}" rx="6" ry="8" fill="{INK}"/>
      <path d="M{x-14} {y+68} Q{x} {y+78} {x+14} {y+68}" fill="none" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>
    </g>
    """


def burst_svg(prefix: str, cx: int, cy: int) -> str:
    lengths = [78, 54, 86, 48, 72, 60, 90, 50, 76, 58, 82, 46]
    lines = []
    for i, leng in enumerate(lengths):
        ang = i * 30
        lines.append(
            f'<rect class="{prefix}-burst-line" x="{cx-5}" y="{cy-leng}" width="10" height="{leng}" fill="{RED}" transform="rotate({ang} {cx} {cy})"/>'
        )
    return f'<g id="{prefix}-burst" filter="url(#{prefix}-ink)">{"".join(lines)}</g>'


def panel_border(points: str, prefix: str, ink: str) -> str:
    return f'<polygon points="{points}" fill="none" stroke="{INK}" stroke-width="6" filter="url(#{ink})"/>'


def page_shell(prefix: str, layout: str, seed: int, panels_inner: list[str]) -> str:
    lay = LAYOUTS[layout]
    d = defs(prefix, seed).replace("{P1}", lay["P1"]).replace("{P2}", lay["P2"]).replace("{P3}", lay["P3"])
    keys = ["P1", "P2", "P3"][: len(panels_inner)]
    clips = [f"{prefix}-c1", f"{prefix}-c2", f"{prefix}-c3"]
    chunks = [
        f'<svg class="page" viewBox="0 0 1080 1920" width="1080" height="1920" data-layout-allow-overflow>',
        d,
        f'<rect width="1080" height="1920" fill="{PAPER}"/>',
    ]
    inks = [f"{prefix}-ink", f"{prefix}-inkb", f"{prefix}-ink"]
    for i, inner in enumerate(panels_inner):
        chunks.append(f'<g id="{prefix}-p{i+1}">')
        chunks.append(f'<polygon points="{lay[keys[i]]}" fill="{CREAM}"/>')
        chunks.append(f'<g clip-path="url(#{clips[i]})">{inner}</g>')
        chunks.append(panel_border(lay[keys[i]], prefix, inks[i]))
        chunks.append("</g>")
    chunks.append("</svg>")
    return "\n".join(chunks)


CSS = """
@font-face { font-family: "LessonHan"; src: url("assets/fonts/NotoSansSC-Bold.otf"); font-weight: 700; }
@font-face { font-family: "LessonSans"; src: url("assets/fonts/NotoSans-Regular.ttf"); font-weight: 400; }
@font-face { font-family: "LessonSans"; src: url("assets/fonts/NotoSans-Bold.ttf"); font-weight: 700; }
#root { position: absolute; inset: 0; overflow: hidden; background: #f3ead6; }
.stage { position: absolute; inset: 0; }
.page { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; }
svg text { font-family: "LessonHan", sans-serif; }
.bubble {
  position: absolute; background: #fffef8; border: 6px solid #111; border-radius: 48px;
  padding: 16px 28px 14px; text-align: center; min-width: 280px;
}
.bubble .han { font-family: "LessonHan", sans-serif; font-size: 64px; color: #111; line-height: 1; }
.bubble .py { font-family: "LessonSans", sans-serif; font-size: 28px; color: #333; margin-top: 6px; }
.bubble .vi { font-family: "LessonSans", sans-serif; font-size: 28px; color: #1f6f8b; margin-top: 2px; }
.bubble.shout { border-radius: 18px; background: #fff4c8; }
.card {
  position: absolute; background: #fffef8; border: 6px solid #111; padding: 18px 22px 16px; text-align: center;
}
.card .han { font-family: "LessonHan", sans-serif; font-size: 78px; color: #111; line-height: 1; }
.card .py { font-family: "LessonSans", sans-serif; font-size: 30px; color: #333; margin-top: 8px; }
.card .vi { font-family: "LessonSans", sans-serif; font-size: 30px; color: #1f6f8b; margin-top: 4px; }
.caption {
  position: absolute; left: 120px; width: 840px; text-align: center;
  font-family: "LessonSans", sans-serif; font-size: 30px; color: #1b1b1b;
  background: #fff8ee; border: 5px solid #111; padding: 10px 16px;
}
.burst-word {
  position: absolute; font-family: "LessonHan", sans-serif; font-weight: 700;
  font-size: 92px; color: #c0392b; text-align: center;
}
.choice {
  position: absolute; width: 280px; background: #fffef8; border: 6px solid #111;
  text-align: center; padding: 18px 10px;
}
.choice .han { font-family: "LessonHan", sans-serif; font-size: 84px; color: #111; }
.choice .vi { font-family: "LessonSans", sans-serif; font-size: 28px; color: #1f6f8b; }
"""


def scene_html(cid: str, duration: float, body: str, script: str) -> str:
    return f"""<template>
  <style>
    {CSS}
  </style>
  <div id="root" data-composition-id="{cid}" data-duration="{duration}" data-width="1080" data-height="1920">
    <div class="clip stage" data-start="0" data-duration="{duration}" data-track-index="0">
      {body}
    </div>
  </div>
  <script src="assets/gsap.min.js"></script>
  <script>
    const tl = gsap.timeline({{ paused: true }});
    {script}
    window.__timelines = window.__timelines || {{}};
    window.__timelines["{cid}"] = tl;
  </script>
</template>
"""


def steam_motion(prefix: str, duration: float) -> str:
    steps = max(2, int(duration / 0.4))
    lines = [f'tl.fromTo("#{prefix}-steam", {{ y: 8 }}, {{ y: -16, duration: 0.4, yoyo: true, repeat: {steps}, ease: "sine.inOut" }}, 0);']
    return "\n    ".join(lines)


def panel_in(prefix: str, n: int) -> str:
    bits = []
    for i in range(1, n + 1):
        bits.append(
            f'tl.fromTo("#{prefix}-p{i}", {{ opacity: 0, y: 24 }}, {{ opacity: 1, y: 0, duration: 0.28, ease: "power2.out" }}, {0.04 * (i - 1)});'
        )
    return "\n    ".join(bits)


SCENES = []


def add(cid, duration, body, script):
    SCENES.append((cid, duration, body, script))


# --- Scene drawings ---

def top_table(prefix, extra=""):
    """Art that lives inside the upper panel of a two-panel page."""
    return f"""
    {table_fill(300, 700)}
    {pot(540, 640, 1.0)}
    {steam(prefix, 540, 540)}
    {plate(230, 780, MEAT, 5)}
    {plate(850, 780, GREEN, 5)}
    {extra}
    """


def bot_table(prefix, extra=""):
    """Art that lives inside the lower panel of a two-panel page."""
    return f"""
    {table_fill(1080, 1400)}
    {pot(540, 1280, 0.95)}
    {steam(prefix, 540, 1180)}
    {extra}
    """


# 1 怎么说
p = "s01"
add(
    "s01",
    3.4,
    page_shell(
        p,
        "two",
        3,
        [
            top_table(p, waiter(p, 860, 360)),
            bot_table(p + "b", hands_chopsticks(p)),
        ],
    )
    + f"""
    <div class="bubble" id="{p}-bubble" style="left:120px; top:300px;">
      <div class="han">怎么说？</div>
      <div class="py">zěnme shuō?</div>
      <div class="vi">nói thế nào?</div>
    </div>
    {burst_svg(p, 540, 1088)}
    <div class="burst-word" id="{p}-burstword" style="left:400px; top:1000px; width:280px; font-size:120px;">？</div>
    <div class="caption" id="{p}-cap" style="top:1500px;">Bạn chưa biết gọi món lẩu này.</div>
    """,
    f"""
    {panel_in(p, 2)}
    {steam_motion(p, 3.0)}
    tl.fromTo("#{p}-bubble", {{ opacity: 0, scale: 0.8 }}, {{ opacity: 1, scale: 1, duration: 0.28, ease: "back.out(1.6)" }}, 0.2);
    tl.fromTo("#{p}-hands", {{ y: 40 }}, {{ y: 0, duration: 0.35, ease: "power2.out" }}, 0.15);
    tl.fromTo(".{p}-burst-line", {{ scaleY: 0, opacity: 0, transformOrigin: "50% 100%" }}, {{ scaleY: 1, opacity: 1, duration: 0.28, stagger: 0.02, ease: "power2.out" }}, 1.35);
    tl.fromTo("#{p}-burstword", {{ opacity: 0, scale: 0.4 }}, {{ opacity: 1, scale: 1, duration: 0.22, ease: "back.out(1.8)" }}, 1.45);
    tl.fromTo("#{p}-cap", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.2 }}, 1.6);
    tl.to("#{p}-cap", {{ opacity: 1, duration: 1.2 }}, 1.8);
    """,
)

# 2 鸳鸯锅
p = "s02"
add(
    "s02",
    5.0,
    page_shell(
        p,
        "two",
        5,
        [
            top_table(p),
            f"""
            {table_fill(1080, 1360)}
            {pot(540, 1220, 1.05)}
            {steam(p+"b", 540, 1120)}
            {hands_chopsticks(p)}
            """,
        ],
    )
    + f"""
    <div class="card" id="{p}-card" style="left:170px; top:300px; width:740px;">
      <div class="han">鸳鸯锅</div>
      <div class="py">yuānyāng guō</div>
      <div class="vi">lẩu uyên ương</div>
    </div>
    <div class="burst-word" id="{p}-la" style="left:250px; top:1400px; width:120px; color:#111; font-size:52px;">辣</div>
    <div class="burst-word" id="{p}-qing" style="left:710px; top:1400px; width:120px; color:#111; font-size:52px;">清</div>
    <div class="caption" id="{p}-cap" style="top:1720px;">Nồi chia đôi: một bên cay, một bên thanh.</div>
    """,
    f"""
    {panel_in(p, 2)}
    {steam_motion(p, 5.0)}
    tl.fromTo("#{p}-hands", {{ y: 30 }}, {{ y: -8, duration: 0.5, ease: "power2.out" }}, 0.2);
    tl.fromTo("#{p}-card", {{ opacity: 0, scale: 0.86 }}, {{ opacity: 1, scale: 1, duration: 0.3, ease: "back.out(1.4)" }}, 0.7);
    tl.fromTo("#{p}-cap", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.2 }}, 1.1);
    """,
)

# 3 吃饱了
p = "s03"
add(
    "s03",
    4.0,
    page_shell(
        p,
        "two",
        8,
        [
            top_table(p),
            f"""
            {table_fill(1080, 1400)}
            {plate(360, 1280, "#e8d7b0", 1)}
            {plate(700, 1300, "#e8d7b0", 1)}
            {hands_stop(p)}
            """,
        ],
    )
    + f"""
    <div class="bubble" id="{p}-bubble" style="left:300px; top:300px;">
      <div class="han">吃饱了</div>
      <div class="py">chī bǎo le</div>
      <div class="vi">no rồi</div>
    </div>
    <div class="caption" id="{p}-cap" style="top:1500px;">Bạn no rồi, đặt đũa xuống.</div>
    """,
    f"""
    {panel_in(p, 2)}
    {steam_motion(p, 4.0)}
    tl.fromTo("#{p}-bubble", {{ opacity: 0, y: 16 }}, {{ opacity: 1, y: 0, duration: 0.26, ease: "power2.out" }}, 0.25);
    tl.fromTo("#{p}-hands", {{ y: 50 }}, {{ y: 0, duration: 0.4, ease: "power2.out" }}, 1.3);
    tl.fromTo("#{p}-cap", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.2 }}, 1.6);
    """,
)

# 4 等……
p = "s04"
add(
    "s04",
    4.0,
    page_shell(
        p,
        "two",
        11,
        [
            top_table(p, waiter(p, 820, 360) + plate(820, 560, MEAT, 4)),
            bot_table(p + "b", hands_stop(p)),
        ],
    )
    + f"""
    <div class="bubble shout" id="{p}-bubble" style="left:140px; top:300px;">
      <div class="han">等……</div>
      <div class="py">děng……</div>
      <div class="vi">khoan……</div>
    </div>
    <div class="caption" id="{p}-cap" style="top:1500px;">Khoan đã, bạn chưa gọi thêm.</div>
    """,
    f"""
    {panel_in(p, 2)}
    {steam_motion(p, 4.0)}
    tl.fromTo("#{p}-waiter", {{ x: 80, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.4, ease: "power2.out" }}, 0.15);
    tl.fromTo("#{p}-bubble", {{ opacity: 0, scale: 0.7 }}, {{ opacity: 1, scale: 1, duration: 0.24, ease: "back.out(1.7)" }}, 0.55);
    tl.fromTo("#{p}-hands", {{ y: 40 }}, {{ y: 0, duration: 0.3, ease: "power2.out" }}, 0.7);
    tl.fromTo("#{p}-cap", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.2 }}, 1.2);
    """,
)

# 5 又一盘
p = "s05"
add(
    "s05",
    4.0,
    page_shell(
        p,
        "two",
        14,
        [
            top_table(p, plate(540, 820, MEAT, 6) + waiter(p, 860, 360)),
            f"{table_fill(1080, 1400)}{plate(540, 1240, MEAT, 6)}{hands_chopsticks(p)}",
        ],
    )
    + f"""
    {burst_svg(p, 540, 360)}
    <div class="burst-word" id="{p}-burstword" style="left:250px; top:300px; width:580px; color:#8b1e16;">又一盘？</div>
    <div class="bubble" id="{p}-bubble" style="left:250px; top:430px;">
      <div class="py">yòu yì pán?</div>
      <div class="vi">thêm một đĩa nữa?</div>
    </div>
    <div class="caption" id="{p}-cap" style="top:1500px;">Lại thêm một đĩa thịt nữa.</div>
    """,
    f"""
    {panel_in(p, 2)}
    {steam_motion(p, 4.0)}
    tl.fromTo(".{p}-burst-line", {{ scaleY: 0, opacity: 0 }}, {{ scaleY: 1, opacity: 1, duration: 0.26, stagger: 0.018, ease: "power2.out" }}, 0.2);
    tl.fromTo("#{p}-burstword", {{ opacity: 0, scale: 0.5 }}, {{ opacity: 1, scale: 1, duration: 0.24, ease: "back.out(1.8)" }}, 0.28);
    tl.fromTo("#{p}-bubble", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.2 }}, 0.55);
    tl.fromTo("#{p}-cap", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.2 }}, 1.1);
    """,
)

# 6 服务员，买单！
p = "s06"
add(
    "s06",
    5.0,
    page_shell(
        p,
        "two",
        17,
        [
            top_table(p, waiter(p, 800, 360)),
            f"{table_fill(1080, 1400)}{waiter(p+'b', 540, 1180)}{hands_stop(p)}",
        ],
    )
    + f"""
    <div class="bubble shout" id="{p}-bubble" style="left:150px; top:300px; min-width:520px;">
      <div class="han">服务员，买单！</div>
      <div class="py">fúwùyuán, mǎidān!</div>
      <div class="vi">phục vụ ơi, tính tiền!</div>
    </div>
    <div class="caption" id="{p}-cap" style="top:1500px;">Bạn gọi nhân viên để tính tiền.</div>
    """,
    f"""
    {panel_in(p, 2)}
    {steam_motion(p, 5.0)}
    tl.fromTo("#{p}-bubble", {{ opacity: 0, scale: 0.75 }}, {{ opacity: 1, scale: 1, duration: 0.26, ease: "back.out(1.6)" }}, 0.2);
    tl.fromTo("#{p}-hands", {{ rotation: -8 }}, {{ rotation: 10, duration: 0.18, yoyo: true, repeat: 5, ease: "sine.inOut" }}, 0.4);
    tl.fromTo("#{p}-waiter", {{ x: 40 }}, {{ x: 0, duration: 0.35, ease: "power2.out" }}, 0.3);
    tl.fromTo("#{p}-cap", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.2 }}, 1.4);
    """,
)

# 7 服务 + 员
p = "s07"
add(
    "s07",
    4.6,
    page_shell(
        p,
        "teach",
        20,
        [
            f'{table_fill()}{waiter(p, 540, 220)}',
            f'<rect x="0" y="0" width="1080" height="1920" fill="{CREAM}"/>',
            f'<rect x="0" y="0" width="1080" height="1920" fill="{PAPER}"/>',
        ],
    )
    + f"""
    <div class="card" id="{p}-a" style="left:90px; top:820px; width:280px;">
      <div class="han">服务</div>
      <div class="py">fúwù</div>
      <div class="vi">phục vụ</div>
    </div>
    <div class="burst-word" id="{p}-plus" style="left:390px; top:860px; width:80px; color:#111;">+</div>
    <div class="card" id="{p}-b" style="left:490px; top:820px; width:220px;">
      <div class="han">员</div>
      <div class="py">yuán</div>
      <div class="vi">viên</div>
    </div>
    <div class="card" id="{p}-c" style="left:200px; top:1400px; width:680px;">
      <div class="han">服务员</div>
      <div class="py">fúwùyuán</div>
      <div class="vi">nhân viên phục vụ</div>
    </div>
    """,
    f"""
    {panel_in(p, 3)}
    tl.fromTo("#{p}-waiter", {{ y: 20, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.3, ease: "power2.out" }}, 0.1);
    tl.fromTo("#{p}-a", {{ opacity: 0, x: -20 }}, {{ opacity: 1, x: 0, duration: 0.24, ease: "power2.out" }}, 0.4);
    tl.fromTo("#{p}-plus", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.16 }}, 0.7);
    tl.fromTo("#{p}-b", {{ opacity: 0, x: 20 }}, {{ opacity: 1, x: 0, duration: 0.24, ease: "power2.out" }}, 0.9);
    tl.fromTo("#{p}-c", {{ opacity: 0, scale: 0.86 }}, {{ opacity: 1, scale: 1, duration: 0.28, ease: "back.out(1.4)" }}, 1.5);
    """,
)

# 8 买 + 单
p = "s08"
add(
    "s08",
    7.0,
    page_shell(
        p,
        "teach",
        23,
        [
            f"{top_table(p)}<rect x='430' y='430' width='220' height='200' fill='#fffef8' stroke='{INK}' stroke-width='6'/><text x='540' y='545' text-anchor='middle' font-size='48' font-family='LessonHan' fill='{INK}'>账单</text>",
            f'<rect x="0" y="0" width="1080" height="1920" fill="{CREAM}"/>',
            f'<rect x="0" y="0" width="1080" height="1920" fill="{PAPER}"/>',
        ],
    )
    + f"""
    <div class="card" id="{p}-a" style="left:120px; top:820px; width:340px;">
      <div class="han">买</div>
      <div class="py">mǎi</div>
      <div class="vi">mua</div>
    </div>
    <div class="burst-word" id="{p}-plus" style="left:470px; top:860px; width:80px; color:#111;">+</div>
    <div class="card" id="{p}-b" style="left:580px; top:820px; width:340px;">
      <div class="han">单</div>
      <div class="py">dān</div>
      <div class="vi">đơn</div>
    </div>
    <div class="caption" id="{p}-cap" style="top:1480px;">买 là mua. 单 là đơn, tờ hóa đơn.</div>
    """,
    f"""
    {panel_in(p, 3)}
    tl.fromTo("#{p}-a", {{ opacity: 0, y: 16 }}, {{ opacity: 1, y: 0, duration: 0.26, ease: "power2.out" }}, 0.5);
    tl.fromTo("#{p}-plus", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.16 }}, 1.3);
    tl.fromTo("#{p}-b", {{ opacity: 0, y: 16 }}, {{ opacity: 1, y: 0, duration: 0.26, ease: "power2.out" }}, 1.6);
    tl.fromTo("#{p}-cap", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.2 }}, 2.4);
    """,
)

# 9 买单 normal + slow
p = "s09"
add(
    "s09",
    6.0,
    page_shell(
        p,
        "two",
        26,
        [
            top_table(p, waiter(p, 820, 360)),
            f'<rect x="0" y="0" width="1080" height="1920" fill="{CREAM}"/>',
        ],
    )
    + f"""
    <div class="card" id="{p}-card" style="left:180px; top:1120px; width:720px;">
      <div class="han">买单</div>
      <div class="py">mǎidān</div>
      <div class="vi">tính tiền</div>
    </div>
    <div class="caption" id="{p}-slow" style="top:1480px;">Nghe chậm: mǎi — dān</div>
    <div class="caption" id="{p}-cap" style="top:1560px;">Nói một lần bình thường, một lần chậm.</div>
    """,
    f"""
    {panel_in(p, 2)}
    {steam_motion(p, 6.0)}
    tl.fromTo("#{p}-card", {{ opacity: 0, scale: 0.86 }}, {{ opacity: 1, scale: 1, duration: 0.28, ease: "back.out(1.4)" }}, 0.3);
    tl.fromTo("#{p}-cap", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.2 }}, 0.7);
    tl.fromTo("#{p}-slow", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.2 }}, 2.6);
    tl.fromTo("#{p}-card", {{ y: 0 }}, {{ y: -8, duration: 0.4, yoyo: true, repeat: 3, ease: "sine.inOut" }}, 3.2);
    tl.fromTo("#{p}-card .han", {{ scale: 1 }}, {{ scale: 1.08, duration: 0.35, yoyo: true, repeat: 1, ease: "sine.inOut" }}, 2.7);
    """,
)

# 10 tip
p = "s10"
add(
    "s10",
    4.2,
    page_shell(
        p,
        "two",
        29,
        [
            f'<rect x="0" y="0" width="1080" height="1920" fill="{CREAM}"/>',
            f"{table_fill(1080, 1400)}{waiter(p, 540, 1180)}{plate(250, 1480, MEAT, 5)}{plate(830, 1480, GREEN, 5)}",
        ],
    )
    + f"""
    <div class="card" id="{p}-card" style="left:120px; top:300px; width:840px;">
      <div class="han">买单</div>
      <div class="py">mǎidān = mãi đơn</div>
      <div class="vi">tính tiền</div>
    </div>
    <div class="card" id="{p}-north" style="left:180px; top:560px; width:720px;">
      <div class="han">结账</div>
      <div class="py">jiézhàng</div>
      <div class="vi">miền Bắc Trung Quốc cũng nói từ này</div>
    </div>
    <div class="caption" id="{p}-cap" style="top:1500px;">买单 nghe gần như “mãi đơn”.</div>
    """,
    f"""
    {panel_in(p, 2)}
    {steam_motion(p, 4.2)}
    tl.fromTo("#{p}-card", {{ opacity: 0, y: -12 }}, {{ opacity: 1, y: 0, duration: 0.26, ease: "power2.out" }}, 0.15);
    tl.fromTo("#{p}-north", {{ opacity: 0, y: 12 }}, {{ opacity: 1, y: 0, duration: 0.26, ease: "power2.out" }}, 1.5);
    tl.fromTo("#{p}-cap", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.2 }}, 2.0);
    """,
)

# 11 买 ≠ 卖
p = "s11"
add(
    "s11",
    3.6,
    page_shell(
        p,
        "two",
        32,
        [
            f'<rect x="0" y="0" width="1080" height="1920" fill="#f7d7d0"/>',
            f'<rect x="0" y="0" width="1080" height="1920" fill="#d7eadc"/>{waiter(p, 540, 1180)}',
        ],
    )
    + f"""
    <div class="card" id="{p}-buy" style="left:140px; top:300px; width:340px;">
      <div class="han">买</div>
      <div class="py">mǎi</div>
      <div class="vi">mua</div>
    </div>
    <div class="burst-word" id="{p}-neq" style="left:470px; top:340px; width:140px; color:#111;">≠</div>
    <div class="card" id="{p}-sell" style="left:600px; top:300px; width:340px;">
      <div class="han">卖</div>
      <div class="py">mài</div>
      <div class="vi">bán</div>
    </div>
    <div class="caption" id="{p}-cap" style="top:1500px;">买 là mua. 卖 là bán. Thanh khác nhau.</div>
    """,
    f"""
    {panel_in(p, 2)}
    tl.fromTo("#{p}-buy", {{ opacity: 0, x: -24 }}, {{ opacity: 1, x: 0, duration: 0.24, ease: "power2.out" }}, 0.15);
    tl.fromTo("#{p}-neq", {{ opacity: 0, scale: 0.4 }}, {{ opacity: 1, scale: 1, duration: 0.2, ease: "back.out(1.8)" }}, 0.4);
    tl.fromTo("#{p}-sell", {{ opacity: 0, x: 24 }}, {{ opacity: 1, x: 0, duration: 0.24, ease: "power2.out" }}, 0.55);
    tl.fromTo("#{p}-cap", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.2 }}, 1.0);
    """,
)

# 12 扫码
p = "s12"
add(
    "s12",
    4.0,
    page_shell(
        p,
        "two",
        35,
        [
            top_table(p),
            f"{table_fill(1080, 1400)}{hands_phone(p)}<rect x='470' y='1120' width='140' height='140' fill='#111'/><rect x='490' y='1140' width='36' height='36' fill='#fff'/><rect x='554' y='1140' width='36' height='36' fill='#fff'/><rect x='490' y='1204' width='36' height='36' fill='#fff'/>",
        ],
    )
    + f"""
    <div class="card" id="{p}-card" style="left:200px; top:300px; width:680px;">
      <div class="han">扫码</div>
      <div class="py">sǎomǎ</div>
      <div class="vi">tảo mã · quét mã</div>
    </div>
    <div class="caption" id="{p}-cap" style="top:1680px;">Bạn quét mã để trả tiền.</div>
    """,
    f"""
    {panel_in(p, 2)}
    {steam_motion(p, 4.0)}
    tl.fromTo("#{p}-hands", {{ y: 40 }}, {{ y: 0, duration: 0.35, ease: "power2.out" }}, 0.15);
    tl.fromTo("#{p}-card", {{ opacity: 0, scale: 0.86 }}, {{ opacity: 1, scale: 1, duration: 0.28, ease: "back.out(1.4)" }}, 0.45);
    tl.fromTo("#{p}-cap", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.2 }}, 1.1);
    """,
)

# 13 不用小费
p = "s13"
add(
    "s13",
    4.2,
    page_shell(
        p,
        "two",
        38,
        [
            top_table(p, waiter(p, 540, 360)),
            f"{table_fill(1080, 1400)}{waiter(p+'b', 540, 1180)}",
        ],
    )
    + f"""
    <div class="bubble" id="{p}-bubble" style="left:200px; top:300px; min-width:520px;">
      <div class="han">不用小费</div>
      <div class="py">búyòng xiǎofèi</div>
      <div class="vi">không cần tiền tip</div>
    </div>
    <div class="card" id="{p}-card" style="left:250px; top:1480px; width:580px;">
      <div class="han">小费</div>
      <div class="py">xiǎofèi</div>
      <div class="vi">tiểu phí · tiền tip</div>
    </div>
    """,
    f"""
    {panel_in(p, 2)}
    {steam_motion(p, 4.2)}
    tl.fromTo("#{p}-bubble", {{ opacity: 0, y: 12 }}, {{ opacity: 1, y: 0, duration: 0.24, ease: "power2.out" }}, 0.2);
    tl.fromTo("#{p}-waiter", {{ rotation: -4 }}, {{ rotation: 4, duration: 0.3, yoyo: true, repeat: 3, ease: "sine.inOut" }}, 0.4);
    tl.fromTo("#{p}-card", {{ opacity: 0, scale: 0.86 }}, {{ opacity: 1, scale: 1, duration: 0.26, ease: "back.out(1.4)" }}, 1.6);
    """,
)

# 14 quiz
p = "s14"
add(
    "s14",
    5.0,
    page_shell(
        p,
        "two",
        41,
        [
            top_table(p, waiter(p, 800, 360)),
            f'<rect x="0" y="0" width="1080" height="1920" fill="{CREAM}"/>',
        ],
    )
    + f"""
    <div class="bubble shout" id="{p}-bubble" style="left:140px; top:300px; min-width:700px;">
      <div class="han">服务员，____单！</div>
      <div class="py">fúwùyuán, ____ dān!</div>
      <div class="vi">phục vụ ơi, ____ đơn!</div>
    </div>
    <div class="choice" id="{p}-mai" style="left:160px; top:1280px;">
      <div class="han">买</div>
      <div class="vi">mua</div>
    </div>
    <div class="choice" id="{p}-mai2" style="left:640px; top:1280px;">
      <div class="han">卖</div>
      <div class="vi">bán</div>
    </div>
    <div class="caption" id="{p}-cap" style="top:1560px;">买 hay 卖？ Chọn rồi nói thành tiếng.</div>
    """,
    f"""
    {panel_in(p, 2)}
    {steam_motion(p, 5.0)}
    tl.fromTo("#{p}-bubble", {{ opacity: 0, scale: 0.8 }}, {{ opacity: 1, scale: 1, duration: 0.26, ease: "back.out(1.5)" }}, 0.2);
    tl.fromTo("#{p}-mai", {{ opacity: 0, y: 20 }}, {{ opacity: 1, y: 0, duration: 0.24, ease: "power2.out" }}, 1.3);
    tl.fromTo("#{p}-mai2", {{ opacity: 0, y: 20 }}, {{ opacity: 1, y: 0, duration: 0.24, ease: "power2.out" }}, 1.55);
    tl.fromTo("#{p}-cap", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.2 }}, 2.0);
    """,
)


def write_index():
    t = 0.0
    hosts = []
    audio = []
    sfx = []
    voice = {
        "s01": [("s01.mp3", 1.872)],
        "s02": [("s02.mp3", 1.872)],
        "s03": [("s03.mp3", 1.872)],
        "s04": [("s04.mp3", 1.872)],
        "s05": [("s05.mp3", 1.872)],
        "s06": [("s06.mp3", 1.872)],
        "s07": [("s07.mp3", 3.840)],
        "s08": [("s08.mp3", 2.136)],
        "s09": [("s09a.mp3", 1.872), ("s09b.mp3", 1.872)],
        "s10": [("s10.mp3", 2.352)],
        "s11": [("s11.mp3", 2.040)],
        "s12": [("s12.mp3", 1.872)],
        "s13": [("s13.mp3", 2.760)],
        "s14": [("s14.mp3", 3.096)],
    }
    sfx_plan = {
        "s01": [("boil.wav", 0.1, 2.4, 0.35)],
        "s02": [("boil.wav", 0.1, 2.4, 0.35), ("clack.wav", 1.2, 0.07, 0.7)],
        "s03": [("clink.wav", 1.4, 0.09, 0.7)],
        "s04": [("whoosh.wav", 0.15, 0.28, 0.55), ("thud.wav", 0.7, 0.18, 0.5)],
        "s05": [("pop.wav", 0.25, 0.12, 0.7), ("clink.wav", 0.8, 0.09, 0.65)],
        "s06": [("whoosh.wav", 0.2, 0.28, 0.5)],
        "s07": [("pop.wav", 0.45, 0.12, 0.55), ("pop.wav", 1.0, 0.12, 0.55)],
        "s08": [("rustle.wav", 0.3, 0.35, 0.5)],
        "s09": [("clack.wav", 0.4, 0.07, 0.55)],
        "s10": [("pop.wav", 0.2, 0.12, 0.5)],
        "s11": [("whoosh.wav", 0.15, 0.28, 0.45)],
        "s12": [("beep.wav", 0.8, 0.16, 0.6)],
        "s13": [("pop.wav", 0.3, 0.12, 0.5)],
        "s14": [("clack.wav", 1.4, 0.07, 0.55)],
    }
    aid = 0
    sid = 0
    for cid, duration, _, _ in SCENES:
        hosts.append(
            f'      <div id="{cid}" data-composition-id="{cid}" data-composition-src="compositions/{cid}.html" data-start="{t:.2f}" data-duration="{duration:.2f}" data-track-index="0" data-track-kind="graphics" data-width="1080" data-height="1920"></div>'
        )
        vt = t + 0.18
        for fname, vdur in voice[cid]:
            aid += 1
            audio.append(
                f'      <audio id="v{aid}" class="clip" src="assets/audio/{fname}" data-start="{vt:.2f}" data-duration="{vdur:.3f}" data-track-index="2" data-volume="1"></audio>'
            )
            vt += vdur + 0.18
        for fname, off, sdur, vol in sfx_plan[cid]:
            sid += 1
            sfx.append(
                f'      <audio id="sfx{sid}" class="clip" src="assets/sfx/{fname}" data-start="{t + off:.2f}" data-duration="{sdur:.2f}" data-track-index="3" data-volume="{vol}"></audio>'
            )
        t += duration
    total = round(t, 2)
    html = f"""<!doctype html>
<html lang="zh">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="assets/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: #f3ead6; }}
      #root {{ position: relative; width: 1080px; height: 1920px; overflow: hidden; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{total}" data-width="1080" data-height="1920" data-fps="30">
{chr(10).join(hosts)}
{chr(10).join(audio)}
{chr(10).join(sfx)}
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      window.__timelines["main"] = gsap.timeline({{ paused: true }});
    </script>
  </body>
</html>
"""
    (ROOT / "index.html").write_text(html, encoding="utf-8")
    return total


def main():
    for cid, duration, body, script in SCENES:
        (COMP / f"{cid}.html").write_text(scene_html(cid, duration, body, script), encoding="utf-8")
    total = write_index()
    print(f"wrote {len(SCENES)} scenes, total {total}s")


if __name__ == "__main__":
    main()
