#!/usr/bin/env python3
"""
Generates dual-theme (Midnight Sapphire dark & Glacier Cobalt light) editorial
SVGs for the GitHub Profile README under assets/dark/ and assets/light/.
"""

import base64
from html import escape
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
PORTRAIT_PATH = ROOT / "assets" / "piyush-portrait.jpg"
UPLOADED_FALLBACK = Path(
    r"C:\Users\PIYUSH\.gemini\antigravity\brain\bdacca7f-7a69-4a11-85c0-2e1e6a6bd874\.user_uploaded\media_1796705859113_aa2335db.jpg"
)

THEMES = {
    "dark": {
        "bg_0": "#0F1B33",
        "bg_1": "#080F1E",
        "bg_hero_0": "#172A4D",
        "bg_hero_1": "#0B1528",
        "bg_hero_2": "#060C18",
        "card": "#0D182D",
        "card_alt": "#132342",
        "glow_strong": "#1D4ED8",
        "glow_soft": "#0284C7",
        "glow_dim": "#0F172A",
        "text_main": "#F1F5F9",
        "text_muted": "#94A3B8",
        "accent": "#38BDF8",
        "accent_bright": "#BAE6FD",
        "accent_deep": "#2563EB",
        "gold_trim": "#93C5FD",
        "border": "#38BDF8",
        "border_op": ".22",
        "card_stroke_op": ".30",
        "grid_op": ".08",
        "photo_wash_0": "#E2E8F0",
        "photo_wash_1": "#60A5FA",
        "photo_wash_2": "#1E3A8A",
        "grade_mid": "#0B1528",
        "grade_bot": "#060C18",
        "sheen": "#FFFFFF",
        "sheen_op": ".85",
        "ach_sheen_op": ".08",
        "pill_bg": "#112240",
        "pill_active": "#1D4ED8",
        "pill_text": "#BAE6FD",
        "trace_0": "#F8FAFC",
        "trace_1": "#7DD3FC",
        "sig_fill": "#BAE6FD",
        "scan_fill": "#F1F5F9",
        "scan_op": ".025",
    },
    "light": {
        "bg_0": "#FFFFFF",
        "bg_1": "#EFF6FF",
        "bg_hero_0": "#FFFFFF",
        "bg_hero_1": "#EFF6FF",
        "bg_hero_2": "#DBEAFE",
        "card": "#FFFFFF",
        "card_alt": "#F1F5F9",
        "glow_strong": "#BFDBFE",
        "glow_soft": "#93C5FD",
        "glow_dim": "#EFF6FF",
        "text_main": "#0F172A",
        "text_muted": "#475569",
        "accent": "#1D4ED8",
        "accent_bright": "#0369A1",
        "accent_deep": "#1E3A8A",
        "gold_trim": "#0284C7",
        "border": "#2563EB",
        "border_op": ".28",
        "card_stroke_op": ".38",
        "grid_op": ".09",
        "photo_wash_0": "#F8FAFC",
        "photo_wash_1": "#BAE6FD",
        "photo_wash_2": "#3B82F6",
        "grade_mid": "#1E3A8A",
        "grade_bot": "#0F172A",
        "sheen": "#38BDF8",
        "sheen_op": ".45",
        "ach_sheen_op": ".14",
        "pill_bg": "#EFF6FF",
        "pill_active": "#DBEAFE",
        "pill_text": "#1E3A8A",
        "trace_0": "#1E3A8A",
        "trace_1": "#0284C7",
        "sig_fill": "#1D4ED8",
        "scan_fill": "#1E3A8A",
        "scan_op": ".025",
    },
}


def ensure_portrait_b64() -> str:
    """Ensure clean 2x portrait JPEG exists and return base64 string."""
    if UPLOADED_FALLBACK.exists():
        img = Image.open(UPLOADED_FALLBACK).convert("RGB")
        rot = img.rotate(2.5, resample=Image.Resampling.BICUBIC, center=(400, 360))
        crop_w = 502
        crop_h = round(crop_w / (236 / 296))
        cropped = rot.crop((110, 68, 110 + crop_w, 68 + crop_h)).resize(
            (472, 592), Image.Resampling.LANCZOS
        )
        PORTRAIT_PATH.parent.mkdir(parents=True, exist_ok=True)
        cropped.save(PORTRAIT_PATH, format="JPEG", quality=88, optimize=True)

    return base64.b64encode(PORTRAIT_PATH.read_bytes()).decode("ascii")


def render_hero(t: dict, portrait_b64: str) -> str:
    is_dark = t["bg_0"].startswith("#0")
    grade_op_mid = ".45" if is_dark else ".25"
    grade_op_bot = ".85" if is_dark else ".65"
    pill_dot = t["accent"] if is_dark else "#1D4ED8"
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 480" width="1200" height="480" role="img" aria-labelledby="hero-title hero-desc">
  <title id="hero-title">Piyush Gupta — Blending human creativity with next-gen AI.</title>
  <desc id="hero-desc">CS Undergrad (SYCS) at BNN College Bhiwandi, Full-Stack Developer and AI Builder. Secondary CR, Avishkar 2026 participant.</desc>
  <defs>
    <radialGradient id="hero-bg" cx="72%" cy="38%" r="82%">
      <stop offset="0" stop-color="{t['bg_hero_0']}"/>
      <stop offset=".55" stop-color="{t['bg_hero_1']}"/>
      <stop offset="1" stop-color="{t['bg_hero_2']}"/>
    </radialGradient>
    <radialGradient id="hero-light-a" cx="50%" cy="50%" r="50%">
      <stop offset="0" stop-color="{t['glow_strong']}" stop-opacity=".65"/>
      <stop offset="1" stop-color="{t['glow_strong']}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="hero-light-b" cx="50%" cy="50%" r="50%">
      <stop offset="0" stop-color="{t['glow_soft']}" stop-opacity=".28"/>
      <stop offset="1" stop-color="{t['glow_soft']}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="hero-name-grad" gradientUnits="userSpaceOnUse" x1="60" y1="0" x2="420" y2="0">
      <stop offset="0" stop-color="{t['text_main']}"/>
      <stop offset=".55" stop-color="{t['accent_bright']}"/>
      <stop offset="1" stop-color="{t['accent']}"/>
    </linearGradient>
    <linearGradient id="hero-sheen" gradientUnits="userSpaceOnUse" x1="-260" y1="0" x2="-40" y2="0">
      <stop offset="0" stop-color="{t['text_main']}" stop-opacity="0"/>
      <stop offset=".5" stop-color="{t['sheen']}" stop-opacity="{t['sheen_op']}"/>
      <stop offset="1" stop-color="{t['text_main']}" stop-opacity="0"/>
      <animateTransform attributeName="gradientTransform" type="translate" values="0 0;760 0;760 0" keyTimes="0;.35;1" dur="8s" begin="3s" repeatCount="indefinite"/>
    </linearGradient>
    <linearGradient id="hero-scan" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="{t['accent']}" stop-opacity="0"/>
      <stop offset=".5" stop-color="{t['accent']}" stop-opacity=".08"/>
      <stop offset="1" stop-color="{t['accent']}" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="hero-rule" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{t['accent']}" stop-opacity="0"/>
      <stop offset=".2" stop-color="{t['accent_bright']}"/>
      <stop offset=".75" stop-color="{t['accent_deep']}"/>
      <stop offset="1" stop-color="{t['accent_deep']}" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="hero-orbit-grad" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{t['accent_bright']}" stop-opacity=".65"/>
      <stop offset="1" stop-color="{t['accent_deep']}" stop-opacity=".08"/>
    </linearGradient>
    <pattern id="hero-grid" width="40" height="40" patternUnits="userSpaceOnUse">
      <path d="M40 0H0V40" fill="none" stroke="{t['border']}" stroke-opacity="{t['grid_op']}" stroke-width="1"/>
    </pattern>
    <radialGradient id="hero-grid-fade" cx="68%" cy="45%" r="55%">
      <stop offset="0" stop-color="#fff"/>
      <stop offset="1" stop-color="#000"/>
    </radialGradient>
    <mask id="hero-grid-mask"><rect width="1200" height="480" fill="url(#hero-grid-fade)"/></mask>
    <filter id="hero-glow" x="-20%" y="-200%" width="140%" height="500%">
      <feGaussianBlur stdDeviation="4" result="b"/>
      <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
    <clipPath id="hero-arch"><path d="M847 380 V202 A118 118 0 0 1 1083 202 V380 Z"/></clipPath>
    <radialGradient id="hero-photo-wash" cx="50%" cy="30%" r="80%">
      <stop offset="0" stop-color="{t['photo_wash_0']}"/>
      <stop offset=".6" stop-color="{t['photo_wash_1']}"/>
      <stop offset="1" stop-color="{t['photo_wash_2']}"/>
    </radialGradient>
    <linearGradient id="hero-photo-grade" x1="0" y1="0" x2="0" y2="1">
      <stop offset=".62" stop-color="{t['grade_mid']}" stop-opacity="0"/>
      <stop offset=".88" stop-color="{t['grade_mid']}" stop-opacity="{grade_op_mid}"/>
      <stop offset="1" stop-color="{t['grade_bot']}" stop-opacity="{grade_op_bot}"/>
    </linearGradient>
    <linearGradient id="hero-photo-sheen" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#FFFFFF" stop-opacity="0"/>
      <stop offset=".5" stop-color="#FFFFFF" stop-opacity=".22"/>
      <stop offset="1" stop-color="#FFFFFF" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="hero-frame-grad" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{t['accent_bright']}"/>
      <stop offset=".5" stop-color="{t['accent_deep']}"/>
      <stop offset="1" stop-color="{t['gold_trim']}"/>
    </linearGradient>
    <clipPath id="hero-clip"><rect width="1200" height="480" rx="20"/></clipPath>
  </defs>
  <style>
    .hero-serif {{ font-family: Georgia, "Iowan Old Style", "Palatino Linotype", "Times New Roman", serif; }}
    .hero-mono {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, "Liberation Mono", monospace; }}
    .hero-rise {{ animation: hero-rise 1.4s cubic-bezier(.16,1,.3,1) both; }}
    .hero-fade {{ animation: hero-fade 1.6s cubic-bezier(.16,1,.3,1) both; }}
    .d1 {{ animation-delay: .15s; }} .d2 {{ animation-delay: .35s; }} .d3 {{ animation-delay: .6s; }}
    .d4 {{ animation-delay: .9s; }} .d5 {{ animation-delay: 1.2s; }} .d6 {{ animation-delay: 1.5s; }}
    .hero-draw {{ stroke-dasharray: 900; stroke-dashoffset: 900; animation: hero-draw 2.4s cubic-bezier(.65,0,.35,1) .9s forwards; }}
    .hero-signal {{ stroke-dasharray: 500; stroke-dashoffset: 500; animation: hero-draw 2.2s cubic-bezier(.65,0,.35,1) 2.2s forwards; }}
    .hero-portrait {{ animation: hero-photo 1.6s cubic-bezier(.16,1,.3,1) .5s both; }}
    .hero-frame {{ stroke-dasharray: 900; stroke-dashoffset: 900; animation: hero-draw 2.2s cubic-bezier(.65,0,.35,1) 1s forwards; }}
    @keyframes hero-photo {{ from {{ opacity: 0; transform: translateY(22px); }} to {{ opacity: 1; transform: none; }} }}
    @keyframes hero-rise {{ from {{ opacity: 0; transform: translateY(18px); }} to {{ opacity: 1; transform: none; }} }}
    @keyframes hero-fade {{ from {{ opacity: 0; }} to {{ opacity: 1; }} }}
    @keyframes hero-draw {{ to {{ stroke-dashoffset: 0; }} }}
    @media (prefers-reduced-motion: reduce) {{
      .hero-rise, .hero-fade, .hero-portrait {{ animation: none; }}
      .hero-frame, .hero-draw, .hero-signal {{ animation: none; stroke-dashoffset: 0; }}
    }}
  </style>
  <g clip-path="url(#hero-clip)">
    <rect width="1200" height="480" fill="url(#hero-bg)"/>
    <ellipse cx="900" cy="140" rx="420" ry="300" fill="url(#hero-light-a)">
      <animateTransform attributeName="transform" type="translate" values="0 0; -60 30; 0 0" dur="22s" repeatCount="indefinite" calcMode="spline" keySplines=".45 0 .55 1; .45 0 .55 1"/>
    </ellipse>
    <ellipse cx="180" cy="460" rx="360" ry="220" fill="url(#hero-light-b)">
      <animateTransform attributeName="transform" type="translate" values="0 0; 70 -25; 0 0" dur="28s" repeatCount="indefinite" calcMode="spline" keySplines=".45 0 .55 1; .45 0 .55 1"/>
    </ellipse>
    <rect width="1200" height="480" fill="url(#hero-grid)" mask="url(#hero-grid-mask)"/>
    <rect x="0" y="-140" width="1200" height="140" fill="url(#hero-scan)">
      <animate attributeName="y" values="-140;480" dur="11s" begin="2s" repeatCount="indefinite"/>
    </rect>
    <g fill="{t['accent']}">
      <circle cx="560" cy="120" r="1.4"><animate attributeName="opacity" values="0;.9;0" dur="4.2s" repeatCount="indefinite"/><animate attributeName="cy" values="120;96" dur="4.2s" repeatCount="indefinite"/></circle>
      <circle cx="700" cy="70" r="1.1"><animate attributeName="opacity" values="0;.8;0" dur="5.6s" begin="1s" repeatCount="indefinite"/><animate attributeName="cy" values="70;48" dur="5.6s" begin="1s" repeatCount="indefinite"/></circle>
      <circle cx="1120" cy="380" r="1.6"><animate attributeName="opacity" values="0;.9;0" dur="4.8s" begin="2s" repeatCount="indefinite"/><animate attributeName="cy" values="380;352" dur="4.8s" begin="2s" repeatCount="indefinite"/></circle>
      <circle cx="760" cy="420" r="1.2"><animate attributeName="opacity" values="0;.7;0" dur="6s" begin=".5s" repeatCount="indefinite"/><animate attributeName="cy" values="420;396" dur="6s" begin=".5s" repeatCount="indefinite"/></circle>
      <circle cx="1060" cy="60" r="1.3"><animate attributeName="opacity" values="0;.85;0" dur="5s" begin="3s" repeatCount="indefinite"/><animate attributeName="cy" values="60;40" dur="5s" begin="3s" repeatCount="indefinite"/></circle>
      <circle cx="640" cy="250" r="1"><animate attributeName="opacity" values="0;.7;0" dur="4.4s" begin="2.5s" repeatCount="indefinite"/><animate attributeName="cy" values="250;226" dur="4.4s" begin="2.5s" repeatCount="indefinite"/></circle>
    </g>
    <g transform="translate(965 232)" class="hero-fade d3">
      <circle r="212" fill="none" stroke="{t['border']}" stroke-opacity=".16" stroke-dasharray="1 10">
        <animateTransform attributeName="transform" type="rotate" from="0" to="-360" dur="140s" repeatCount="indefinite"/>
      </circle>
      <circle r="190" fill="none" stroke="url(#hero-orbit-grad)" stroke-width="1"/>
      <circle r="160" fill="none" stroke="{t['border']}" stroke-opacity=".22" stroke-dasharray="2 7"/>
      <g>
        <animateTransform attributeName="transform" type="rotate" from="360" to="0" dur="95s" repeatCount="indefinite"/>
        <circle cx="0" cy="160" r="2.5" fill="{t['text_main']}"/>
        <circle cx="-160" cy="0" r="2" fill="{t['accent']}" fill-opacity=".75"/>
      </g>
    </g>
    <g class="hero-portrait">
      <path d="M835 392 V202 A130 130 0 0 1 1095 202 V392 Z" fill="none" stroke="{t['border']}" stroke-opacity=".3">
        <animate attributeName="stroke-opacity" values=".18;.55;.18" dur="5s" repeatCount="indefinite"/>
      </path>
      <g clip-path="url(#hero-arch)">
        <rect x="847" y="84" width="236" height="296" fill="url(#hero-photo-wash)"/>
        <image href="data:image/jpeg;base64,{portrait_b64}" x="847" y="84" width="236" height="296" preserveAspectRatio="xMidYMid slice"/>
        <rect x="847" y="84" width="236" height="296" fill="url(#hero-photo-grade)"/>
        <rect x="700" y="84" width="90" height="296" fill="url(#hero-photo-sheen)" transform="skewX(-14)">
          <animate attributeName="x" values="700;1260;1260" keyTimes="0;.3;1" dur="9s" begin="3.5s" repeatCount="indefinite"/>
        </rect>
      </g>
      <path class="hero-frame" d="M847 380 V202 A118 118 0 0 1 1083 202 V380 Z" fill="none" stroke="url(#hero-frame-grad)" stroke-width="1.5"/>
      <path d="M829 290 v-22 h22" fill="none" stroke="{t['accent']}" stroke-opacity=".85"/>
      <path d="M1101 398 v-22 M1101 398 h-22" fill="none" stroke="{t['accent']}" stroke-opacity=".85"/>
    </g>
    <g transform="translate(965 232)" class="hero-fade d4">
      <g>
        <animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="70s" repeatCount="indefinite"/>
        <circle cx="190" cy="0" r="3.5" fill="{t['accent']}" filter="url(#hero-glow)"/>
        <circle cx="-134" cy="-134" r="2" fill="{t['accent_deep']}"/>
      </g>
      <g class="hero-mono" font-size="10.5" letter-spacing="1.6" fill="{t['text_muted']}">
        <g transform="translate(-118 -152)"><circle r="3" fill="{t['accent']}"/><text x="10" y="4">AI</text></g>
        <g transform="translate(150 -96)"><circle r="3" fill="{t['accent']}"/><text x="10" y="4">API</text></g>
        <g transform="translate(150 110)"><circle r="3" fill="{t['accent']}"/><text x="10" y="4">JS</text></g>
        <g transform="translate(-158 40)"><circle r="3" fill="{t['accent']}"/><text x="-14" y="4" text-anchor="end">UI</text></g>
      </g>
    </g>
    <path class="hero-signal" d="M600 342 C 680 338, 740 330, 780 318 S 828 300, 847 300" fill="none" stroke="{t['border']}" stroke-opacity=".55" stroke-width="1.2"/>
    <circle cx="600" cy="342" r="3" fill="{t['text_main']}" filter="url(#hero-glow)" opacity=".9">
      <animateMotion dur="5s" repeatCount="indefinite" begin="4.4s" path="M600 342 C 680 338, 740 330, 780 318 S 828 300, 847 300" keyPoints="0;1" keyTimes="0;1" calcMode="spline" keySplines=".45 0 .55 1"/>
    </circle>
    <g class="hero-fade d1" transform="translate(72 64)">
      <rect width="292" height="34" rx="17" fill="{t['card']}" stroke="{t['border']}" stroke-opacity=".32"/>
      <circle cx="20" cy="17" r="4" fill="{pill_dot}">
        <animate attributeName="opacity" values="1;.35;1" dur="2.4s" repeatCount="indefinite"/>
      </circle>
      <text class="hero-mono" x="34" y="21.5" font-size="12" fill="{t['text_muted']}">~/piyush<tspan fill="{t['accent']}"> $ </tspan><tspan fill="{t['text_main']}">build --with-ai</tspan></text>
      <rect x="272" y="10" width="7" height="14" fill="{t['accent']}">
        <animate attributeName="opacity" values="1;1;0;0" keyTimes="0;.5;.5;1" dur="1.1s" repeatCount="indefinite"/>
      </rect>
    </g>
    <g class="hero-rise d2">
      <line x1="72" y1="136" x2="104" y2="136" stroke="{t['accent']}"/>
      <text class="hero-mono" x="116" y="140" font-size="12.5" letter-spacing="3.2" fill="{t['accent']}">FULL-STACK · AI AGENTS · WEB ENGINEERING</text>
    </g>
    <text class="hero-serif hero-rise d3" x="68" y="230" font-size="92" font-weight="300" letter-spacing="-2.5" fill="{t['text_main']}">Piyush</text>
    <text class="hero-serif hero-rise d4" x="68" y="318" font-size="92" font-style="italic" font-weight="300" letter-spacing="-2.5" fill="url(#hero-name-grad)">Gupta<tspan fill="{t['accent']}">.</tspan></text>
    <g class="hero-fade d6" pointer-events="none">
      <text class="hero-serif" x="68" y="230" font-size="92" font-weight="300" letter-spacing="-2.5" fill="url(#hero-sheen)">Piyush</text>
      <text class="hero-serif" x="68" y="318" font-size="92" font-style="italic" font-weight="300" letter-spacing="-2.5" fill="url(#hero-sheen)">Gupta.</text>
    </g>
    <path class="hero-draw" d="M72 346 C 220 340, 420 352, 600 342" fill="none" stroke="url(#hero-rule)" stroke-width="2" stroke-linecap="round" filter="url(#hero-glow)"/>
    <text class="hero-mono hero-rise d5" x="72" y="384" font-size="13" letter-spacing="2.4" fill="{t['text_main']}">CS UNDERGRAD (SYCS)  ·  FULL-STACK DEVELOPER  ·  AI BUILDER</text>
    <text class="hero-serif hero-rise d6" x="72" y="420" font-size="19" font-style="italic" fill="{t['text_muted']}">Blending human creativity with next-gen AI.</text>
    <g class="hero-fade d6">
      <line x1="72" y1="446" x2="1128" y2="446" stroke="{t['border']}" stroke-opacity=".2"/>
      <text class="hero-mono" x="72" y="466" font-size="10.5" letter-spacing="1.8" fill="{t['text_muted']}">B.SC. CS · BNN COLLEGE BHIWANDI · SYCS (SEM 3: 7.73)</text>
      <text class="hero-mono" x="1128" y="466" text-anchor="end" font-size="10.5" letter-spacing="1.8" fill="{t['accent_bright']}">SECONDARY CR · AVISHKAR 2026 PARTICIPANT</text>
    </g>
    <rect x=".5" y=".5" width="1199" height="479" rx="19.5" fill="none" stroke="{t['border']}" stroke-opacity="{t['border_op']}"/>
  </g>
</svg>'''


def render_title(t: dict, uid: str, num: str, sec: str, head: str, em: str, tag: str) -> str:
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 120" width="1200" height="120" role="img" aria-label="{escape(num)} {escape(sec)}: {escape(head)} {escape(em)}">
  <defs>
    <linearGradient id="{uid}-line" gradientUnits="userSpaceOnUse" x1="40" y1="0" x2="1160" y2="0">
      <stop offset="0" stop-color="{t['accent']}"/><stop offset=".6" stop-color="{t['accent_deep']}"/><stop offset="1" stop-color="{t['accent_deep']}" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="{uid}-sheen" gradientUnits="userSpaceOnUse" x1="-300" y1="0" x2="0" y2="0">
      <stop offset="0" stop-color="{t['accent_bright']}"/><stop offset=".5" stop-color="{t['text_main']}"/><stop offset="1" stop-color="{t['accent_bright']}"/>
      <animateTransform attributeName="gradientTransform" type="translate" values="0 0;1500 0;1500 0" keyTimes="0;.4;1" dur="7s" begin="2s" repeatCount="indefinite"/>
    </linearGradient>
    <radialGradient id="{uid}-pulse"><stop offset="0" stop-color="{t['text_main']}"/><stop offset=".5" stop-color="{t['accent']}" stop-opacity=".6"/><stop offset="1" stop-color="{t['accent_deep']}" stop-opacity="0"/></radialGradient>
  </defs>
  <style>
    .{uid}-serif {{ font-family: Georgia, "Iowan Old Style", "Palatino Linotype", "Times New Roman", serif; }}
    .{uid}-mono {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, "Liberation Mono", monospace; }}
    .{uid}-in {{ animation: {uid}-in 1.1s cubic-bezier(.16,1,.3,1) both; }}
    .{uid}-d2 {{ animation-delay: .2s; }} .{uid}-d3 {{ animation-delay: .45s; }}
    .{uid}-draw {{ stroke-dasharray: 1200; stroke-dashoffset: 1200; animation: {uid}-draw 1.8s cubic-bezier(.65,0,.35,1) .5s forwards; }}
    @keyframes {uid}-in {{ from {{ opacity: 0; transform: translateY(14px); }} to {{ opacity: 1; transform: none; }} }}
    @keyframes {uid}-draw {{ to {{ stroke-dashoffset: 0; }} }}
    @media (prefers-reduced-motion: reduce) {{ .{uid}-in {{ animation: none; }} .{uid}-draw {{ animation: none; stroke-dashoffset: 0; }} }}
  </style>
  <g class="{uid}-in">
    <text class="{uid}-mono" x="40" y="34" font-size="12" letter-spacing="3" fill="{t['accent']}"><tspan fill="{t['accent_bright']}">{escape(num)}</tspan>   {escape(sec)}</text>
  </g>
  <g class="{uid}-in {uid}-d2">
    <text class="{uid}-serif" x="38" y="84" font-size="44" font-weight="300" letter-spacing="-1" fill="{t['text_main']}">{escape(head)} <tspan font-style="italic" fill="url(#{uid}-sheen)">{escape(em)}</tspan></text>
  </g>
  <g class="{uid}-in {uid}-d3">
    <text class="{uid}-mono" x="1160" y="34" text-anchor="end" font-size="10.5" letter-spacing="2.4" fill="{t['text_muted']}">{escape(tag)}</text>
  </g>
  <path class="{uid}-draw" d="M40 106 H1160" stroke="url(#{uid}-line)" stroke-width="1"/>
  <circle cx="40" cy="106" r="7" fill="url(#{uid}-pulse)" opacity="0">
    <animate attributeName="cx" values="40;1160" dur="6s" begin="2.3s" repeatCount="indefinite" calcMode="spline" keyTimes="0;1" keySplines=".45 0 .55 1"/>
    <animate attributeName="opacity" values="0;1;0" keyTimes="0;.15;1" dur="6s" begin="2.3s" repeatCount="indefinite"/>
  </circle>
</svg>'''


def render_about(t: dict) -> str:
    rows = [
        ("$", "whoami", 0.60, 0.41, 6),
        ("→", "Piyush Gupta · CS Undergrad (SYCS) · Full-Stack & AI Dev", 1.16, 0.53, 1),
        ("$", "cat education.txt", 2.04, 0.56, 17),
        ("→", "B.Sc. CS (2025–Now) · BNN College, Bhiwandi · Sem 3: 7.73", 2.75, 0.53, 1),
        ("$", "cat role.txt", 3.63, 0.48, 12),
        ("→", "Secondary CR (SYCS) · HSC Science (2022–2024)", 4.37, 0.53, 1),
        ("$", "ls ./projects", 5.25, 0.44, 13),
        ("→", "kavachscan  kairo-ai  fycs-study-hub  flash-crush  stresssense", 5.81, 0.53, 1),
        ("$", "echo $WORKFLOW", 6.69, 0.49, 14),
        ("→", "creativity + Gemini, Claude, ChatGPT, Antigravity, Cursor", 7.34, 0.53, 1),
    ]
    clips, texts = [], []
    for idx, (prompt, content, delay, dur, steps) in enumerate(rows):
        y_clip = 112 + idx * 25
        y_text = 128 + idx * 25
        width = min(706, int(len(content) * 8.6 + 44))
        p_col = t["accent"] if prompt == "$" else t["accent_deep"]
        txt_col = t["text_main"] if prompt == "$" else t["text_muted"]
        clips.append(
            f'    <clipPath id="ab-c{idx}"><rect class="ab-type" x="68" y="{y_clip}" width="{width}" height="22" style="animation-delay:{delay:.2f}s;animation-duration:{dur:.2f}s;animation-timing-function:steps({steps})"/></clipPath>'
        )
        texts.append(
            f'      <g clip-path="url(#ab-c{idx})"><text x="72" y="{y_text}" fill="{p_col}">{escape(prompt)}</text><text x="94" y="{y_text}" fill="{txt_col}">{escape(content)}</text></g>'
        )

    cards = [
        (70, "1.2s", "FAVORITE STACK", "JavaScript", "React · Next.js · Node.js · TypeScript"),
        (174, "1.7s", "BACKEND & AI", "Python + FastAPI", "KavachScan · Kairo AI · IBM AI cert"),
        (278, "2.2s", "CAMPUS & TEAM", "Secondary CR", "BNN College Bhiwandi · SYCS"),
    ]
    card_svg = []
    for y, delay, k, v, sub in cards:
        card_svg.append(
            f'''    <g class="ab-card" style="animation-delay:{delay}"><g transform="translate(836 {y})">
      <rect width="324" height="88" rx="14" fill="{t['card']}" stroke="{t['border']}" stroke-opacity="{t['card_stroke_op']}"/>
      <rect x="0" y="0" width="3" height="88" rx="1.5" fill="{t['accent']}"/>
      <text class="ab-mono" x="22" y="26" font-size="10" letter-spacing="2" fill="{t['accent']}">{escape(k)}</text>
      <text class="ab-serif" x="22" y="58" font-size="28" font-weight="300" fill="{t['text_main']}">{escape(v)}</text>
      <text class="ab-sans" x="22" y="78" font-size="12" fill="{t['text_muted']}">{escape(sub)}</text>
    </g></g>'''
        )

    term_fill = "#060C18" if t["bg_0"].startswith("#0") else "#F8FAFC"
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 420" width="1200" height="420" role="img" aria-labelledby="ab-t ab-d">
  <title id="ab-t">About Piyush Gupta</title>
  <desc id="ab-d">CS Undergrad (SYCS) at BNN College Bhiwandi (Sem 1: 7.09, Sem 2: 7.27, Sem 3: 7.73). HSC Science 2022-2024. Secondary CR. Favorite language JavaScript and JS frameworks; shipped KavachScan (FastAPI, React, Docker) and building Kairo AI in Python and TypeScript.</desc>
  <defs>
    <linearGradient id="ab-bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{t['bg_0']}"/><stop offset="1" stop-color="{t['bg_1']}"/></linearGradient>
    <radialGradient id="ab-glow" cx="80%" cy="20%" r="70%"><stop offset="0" stop-color="{t['glow_strong']}" stop-opacity=".45"/><stop offset="1" stop-color="{t['glow_dim']}" stop-opacity="0"/></radialGradient>
    <pattern id="ab-scan" width="4" height="4" patternUnits="userSpaceOnUse"><rect width="4" height="1" fill="{t['scan_fill']}" opacity="{t['scan_op']}"/></pattern>
{chr(10).join(clips)}
  </defs>
  <style>
    .ab-serif {{ font-family: Georgia, "Iowan Old Style", "Palatino Linotype", "Times New Roman", serif; }}
    .ab-mono {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, "Liberation Mono", monospace; }}
    .ab-sans {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; }}
    .ab-type {{ transform-box: fill-box; transform-origin: left center; animation-name: ab-type; animation-fill-mode: both; }}
    .ab-card {{ animation: ab-in 1s cubic-bezier(.16,1,.3,1) both; }}
    .ab-fade {{ animation: ab-fade 1s ease both; }}
    @keyframes ab-type {{ 0% {{ transform: scaleX(0); }} 85%, 100% {{ transform: scaleX(1); }} }}
    @keyframes ab-in {{ from {{ opacity: 0; transform: translateX(24px); }} to {{ opacity: 1; transform: none; }} }}
    @keyframes ab-fade {{ from {{ opacity: 0; }} to {{ opacity: 1; }} }}
    @media (prefers-reduced-motion: reduce) {{ .ab-type, .ab-card, .ab-fade {{ animation: none; }} }}
  </style>
  <rect width="1200" height="420" rx="20" fill="url(#ab-bg)"/>
  <rect width="1200" height="420" rx="20" fill="url(#ab-glow)"/>
  <rect x=".5" y=".5" width="1199" height="419" rx="19.5" fill="none" stroke="{t['border']}" stroke-opacity="{t['border_op']}"/>
  <g class="ab-fade">
    <rect x="40" y="40" width="760" height="340" rx="14" fill="{term_fill}" stroke="{t['border']}" stroke-opacity=".3"/>
    <rect x="40" y="40" width="760" height="340" rx="14" fill="url(#ab-scan)"/>
    <path d="M40 54 a14 14 0 0 1 14 -14 H786 a14 14 0 0 1 14 14 V76 H40 Z" fill="{t['card']}"/>
    <line x1="40" y1="76" x2="800" y2="76" stroke="{t['border']}" stroke-opacity=".22"/>
    <circle cx="62" cy="58" r="5" fill="{t['accent']}"/><circle cx="80" cy="58" r="5" fill="{t['accent_deep']}"/><circle cx="98" cy="58" r="5" fill="{t['card_alt']}"/>
    <text class="ab-mono" x="420" y="62" text-anchor="middle" font-size="11" letter-spacing="1.5" fill="{t['text_muted']}">piyush@bnn-cs: ~</text>
  </g>
  <g class="ab-mono" font-size="13.2">
{chr(10).join(texts)}
  </g>
  <rect x="72" y="364" width="8" height="14" fill="{t['accent']}" class="ab-fade" style="animation-delay:8.2s">
    <animate attributeName="opacity" values="1;1;0;0" keyTimes="0;.5;.5;1" dur="1.1s" repeatCount="indefinite"/>
  </rect>
{chr(10).join(card_svg)}
</svg>'''


def render_recognition(t: dict) -> str:
    scores = [
        (36, "SEM 1 · FYCS", "7.09", "SGPA · B.Sc. CS"),
        (266, "SEM 2 · FYCS", "7.27", "SGPA · B.Sc. CS"),
        (496, "SEM 3 · SYCS", "7.73", "SGPA · Current"),
        (726, "HSC · 2022–24", "Science", "BNN Junior College"),
        (956, "LEETCODE", "Active", "@piyushgupta66"),
    ]
    score_svg = "\n".join(
        f'''    <g transform="translate({x} 300)">
      <circle cx="0" cy="0" r="3.5" fill="{t['accent']}"/>
      <text class="ach-mono" y="34" font-size="11" letter-spacing="2" fill="{t['accent']}">{escape(lbl)}</text>
      <text class="ach-serif" y="78" font-size="38" font-weight="300" fill="{t['text_main']}">{escape(val)}</text>
      <text y="102">{escape(sub)}</text>
    </g>'''
        for x, lbl, val, sub in scores
    )
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 430" width="1200" height="430" role="img" aria-labelledby="ach-title ach-desc">
  <title id="ach-title">Recognition and Academics</title>
  <desc id="ach-desc">Avishkar 2026 registered competitor with Vyankatesh Pendu. Secondary CR (SYCS) at BNN College Bhiwandi. Sem 1: 7.09, Sem 2: 7.27, Sem 3: 7.73. HSC Science 2022 to 2024. LeetCode piyushgupta66.</desc>
  <defs>
    <linearGradient id="ach-bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{t['bg_0']}"/><stop offset="1" stop-color="{t['bg_1']}"/></linearGradient>
    <radialGradient id="ach-glow-a" cx="85%" cy="0%" r="90%"><stop offset="0" stop-color="{t['glow_strong']}" stop-opacity=".65"/><stop offset="1" stop-color="{t['glow_dim']}" stop-opacity="0"/></radialGradient>
    <radialGradient id="ach-glow-b" cx="90%" cy="0%" r="90%"><stop offset="0" stop-color="{t['glow_soft']}" stop-opacity=".35"/><stop offset="1" stop-color="{t['glow_dim']}" stop-opacity="0"/></radialGradient>
    <linearGradient id="ach-hair" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{t['gold_trim']}" stop-opacity="0"/><stop offset=".4" stop-color="{t['gold_trim']}"/><stop offset=".6" stop-color="{t['accent']}"/><stop offset="1" stop-color="{t['accent']}" stop-opacity="0"/></linearGradient>
    <linearGradient id="ach-outline" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{t['accent']}" stop-opacity=".42"/><stop offset="1" stop-color="{t['accent']}" stop-opacity="0"/></linearGradient>
    <linearGradient id="ach-sheen" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{t['text_main']}" stop-opacity="0"/><stop offset=".5" stop-color="{t['text_main']}" stop-opacity="{t['ach_sheen_op']}"/><stop offset="1" stop-color="{t['text_main']}" stop-opacity="0"/></linearGradient>
    <clipPath id="ach-clip-a"><rect x="0" y="0" width="700" height="250" rx="16"/></clipPath>
    <clipPath id="ach-clip-b"><rect x="0" y="0" width="476" height="250" rx="16"/></clipPath>
    <linearGradient id="ach-trace" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{t['trace_0']}"/><stop offset=".45" stop-color="{t['trace_1']}"/><stop offset="1" stop-color="{t['accent']}" stop-opacity="0"/></linearGradient>
  </defs>
  <style>
    .ach-serif {{ font-family: Georgia, "Iowan Old Style", "Palatino Linotype", "Times New Roman", serif; }}
    .ach-mono {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, "Liberation Mono", monospace; }}
    .ach-sans {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; }}
    .ach-in {{ animation: ach-in 1.2s cubic-bezier(.16,1,.3,1) both; }}
    .a1 {{ animation-delay: .1s; }} .a2 {{ animation-delay: .35s; }} .a3 {{ animation-delay: .6s; }}
    .ach-draw {{ stroke-dasharray: 1200; stroke-dashoffset: 1200; animation: ach-draw 2.6s cubic-bezier(.65,0,.35,1) .8s forwards; }}
    @keyframes ach-in {{ from {{ opacity: 0; transform: translateY(14px); }} to {{ opacity: 1; transform: none; }} }}
    @keyframes ach-draw {{ to {{ stroke-dashoffset: 0; }} }}
    .ach-trace-a {{ stroke-dasharray: 340 1900; stroke-dashoffset: 2240; animation: ach-trace 6s linear infinite; }}
    .ach-trace-b {{ stroke-dasharray: 260 1452; stroke-dashoffset: 1712; animation: ach-trace 6s linear -3s infinite; }}
    @keyframes ach-trace {{ to {{ stroke-dashoffset: 0; }} }}
    @media (prefers-reduced-motion: reduce) {{ .ach-in {{ animation: none; }} .ach-draw {{ animation: none; stroke-dashoffset: 0; }} .ach-trace-a, .ach-trace-b {{ display: none; }} }}
  </style>
  <rect width="1200" height="430" rx="20" fill="url(#ach-bg)"/>
  <rect x=".5" y=".5" width="1199" height="429" rx="19.5" fill="none" stroke="{t['border']}" stroke-opacity="{t['border_op']}"/>
  <g class="ach-in a1"><g transform="translate(24 24)">
    <g clip-path="url(#ach-clip-a)">
      <rect width="700" height="250" fill="{t['card']}"/>
      <rect width="700" height="250" fill="url(#ach-glow-a)"/>
      <text class="ach-serif" x="684" y="116" text-anchor="end" font-size="108" font-weight="300" letter-spacing="-4" fill="url(#ach-outline)">AVISHKAR</text>
      <rect x="-300" y="0" width="260" height="250" fill="url(#ach-sheen)" transform="skewX(-18)">
        <animate attributeName="x" values="-300;900;900" keyTimes="0;.35;1" dur="9s" begin="2s" repeatCount="indefinite"/>
      </rect>
    </g>
    <rect x=".5" y=".5" width="699" height="249" rx="15.5" fill="none" stroke="{t['border']}" stroke-opacity=".35"/>
    <rect class="ach-trace-a" x=".5" y=".5" width="699" height="249" rx="15.5" fill="none" stroke="url(#ach-trace)" stroke-width="1.8" stroke-linecap="round"/>
    <rect x="40" y="0" width="300" height="1" fill="url(#ach-hair)"/>
    <text class="ach-mono" x="36" y="154" font-size="12" letter-spacing="2.4" fill="{t['accent']}">MAHARASHTRA · RESEARCH &amp; INNOVATION</text>
    <text class="ach-serif" x="34" y="204" font-size="46" font-weight="300" letter-spacing="-1" fill="{t['text_main']}">Avishkar 2026</text>
    <text class="ach-sans" x="36" y="230" font-size="14" fill="{t['text_muted']}">Registered participant · Team with Vyankatesh Pendu</text>
  </g></g>
  <g class="ach-in a2"><g transform="translate(700 24)">
    <g transform="translate(24 0)">
      <g clip-path="url(#ach-clip-b)">
        <rect width="476" height="250" fill="{t['card']}"/>
        <rect width="476" height="250" fill="url(#ach-glow-b)"/>
        <text class="ach-serif" x="472" y="128" text-anchor="end" font-size="142" font-style="italic" font-weight="300" letter-spacing="-6" fill="none" stroke="{t['accent']}" stroke-opacity=".28">CR</text>
      </g>
      <rect x=".5" y=".5" width="475" height="249" rx="15.5" fill="none" stroke="{t['border']}" stroke-opacity=".3"/>
      <rect class="ach-trace-b" x=".5" y=".5" width="475" height="249" rx="15.5" fill="none" stroke="url(#ach-trace)" stroke-width="1.8" stroke-linecap="round"/>
      <rect x="40" y="0" width="220" height="1" fill="url(#ach-hair)"/>
      <text class="ach-mono" x="32" y="154" font-size="12" letter-spacing="2.2" fill="{t['accent']}">BNN COLLEGE BHIWANDI · SYCS</text>
      <text class="ach-serif" x="30" y="204" font-size="44" font-weight="300" letter-spacing="-1" fill="{t['text_main']}">Secondary CR</text>
      <text class="ach-sans" x="32" y="230" font-size="14" fill="{t['text_muted']}">Class Representative · B.Sc. CS (2025 – Present)</text>
    </g>
  </g></g>
  <path class="ach-draw" d="M24 300 H1176" stroke="{t['border']}" stroke-opacity=".35"/>
  <g class="ach-in a3 ach-sans" font-size="13" fill="{t['text_muted']}">
{score_svg}
  </g>
</svg>'''


def render_project_card(
    t: dict,
    pid: str,
    delay_trace: str,
    kicker: str,
    title: str,
    sub_italic: str,
    desc: str,
    built: str,
    metrics: list,
    chips: list,
    visual_svg: str,
) -> str:
    metric_svg = "\n".join(
        f'      <g transform="translate({56 + i * 205} 266)"><text class="{pid}-serif" font-size="32" font-weight="300" fill="{t["text_main"]}">{escape(v)}</text><text class="{pid}-sans" y="24" font-size="12.5" fill="{t["text_muted"]}">{escape(l)}</text></g>'
        for i, (v, l) in enumerate(metrics)
    )
    x_pos = 56
    chip_svg = []
    for j, ch in enumerate(chips):
        cw = max(44, len(ch) * 7 + 22)
        cx = x_pos + cw / 2
        dly = f"{1.00 + j * 0.12:.2f}s"
        chip_svg.append(
            f'<g class="{pid}-chip" style="animation-delay:{dly}"><rect x="{x_pos}" y="314" width="{cw}" height="26" rx="13" fill="{t["pill_bg"]}" stroke="{t["border"]}" stroke-opacity=".35"/><text class="{pid}-mono" x="{cx:.0f}" y="331" text-anchor="middle" font-size="11.5" fill="{t["pill_text"]}">{escape(ch)}</text></g>'
        )
        x_pos += cw + 8

    it_span = (
        f'<tspan class="{pid}-serif" font-size="22" font-style="italic" fill="{t["accent_bright"]}" dx="14">{escape(sub_italic)}</tspan>'
        if sub_italic
        else ""
    )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 370" width="1200" height="370" role="img" aria-labelledby="{pid}-t">
  <title id="{pid}-t">{escape(title)}: {escape(desc)}</title>
  <defs>
    <linearGradient id="{pid}-bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{t['bg_0']}"/><stop offset="1" stop-color="{t['bg_1']}"/></linearGradient>
    <radialGradient id="{pid}-glow" cx="82%" cy="30%" r="55%"><stop offset="0" stop-color="{t['glow_strong']}" stop-opacity=".55"/><stop offset="1" stop-color="{t['glow_dim']}" stop-opacity="0"/></radialGradient>
    <pattern id="{pid}-grid" width="28" height="28" patternUnits="userSpaceOnUse"><path d="M28 0H0V28" fill="none" stroke="{t['border']}" stroke-opacity="{t['grid_op']}"/></pattern>
    <filter id="{pid}-glowf" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="3" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
    <clipPath id="{pid}-clip"><rect width="1200" height="370" rx="18"/></clipPath>
    <linearGradient id="{pid}-trace" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{t['trace_0']}"/><stop offset=".45" stop-color="{t['trace_1']}"/><stop offset="1" stop-color="{t['accent']}" stop-opacity="0"/></linearGradient>
  </defs>
  <style>
    .{pid}-serif {{ font-family: Georgia, "Iowan Old Style", "Palatino Linotype", "Times New Roman", serif; }}
    .{pid}-mono {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, "Liberation Mono", monospace; }}
    .{pid}-sans {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; }}
    .{pid}-in {{ animation: {pid}-in 1.2s cubic-bezier(.16,1,.3,1) both; }}
    .{pid}-d1 {{ animation-delay: .15s; }} .{pid}-d2 {{ animation-delay: .4s; }}
    .{pid}-chip {{ animation: {pid}-chip .7s cubic-bezier(.34,1.56,.64,1) both; }}
    @keyframes {pid}-chip {{ from {{ opacity: 0; transform: translateY(8px); }} to {{ opacity: 1; transform: none; }} }}
    .{pid}-draw {{ stroke-dasharray: 600; stroke-dashoffset: 600; animation: {pid}-draw 2s cubic-bezier(.65,0,.35,1) .5s forwards; }}
    @keyframes {pid}-in {{ from {{ opacity: 0; transform: translateY(12px); }} to {{ opacity: 1; transform: none; }} }}
    @keyframes {pid}-draw {{ to {{ stroke-dashoffset: 0; }} }}
    .{pid}-trace {{ stroke-dasharray: 564 3136; stroke-dashoffset: 3700; animation: {pid}-trace 7s linear infinite; }}
    @keyframes {pid}-trace {{ to {{ stroke-dashoffset: 0; }} }}
    @media (prefers-reduced-motion: reduce) {{ .{pid}-in, .{pid}-chip {{ animation: none; }} .{pid}-draw {{ animation: none; stroke-dashoffset: 0; }} .{pid}-trace {{ display: none; }} }}
  </style>
  <g clip-path="url(#{pid}-clip)">
    <rect width="1200" height="370" fill="url(#{pid}-bg)"/>
    <rect x="720" width="480" height="370" fill="url(#{pid}-grid)"/>
    <rect width="1200" height="370" fill="url(#{pid}-glow)"/>
    <g class="{pid}-in {pid}-d1">
      <text class="{pid}-mono" x="56" y="62" font-size="12" letter-spacing="2.4" fill="{t['accent']}">{escape(kicker)}</text>
      <text class="{pid}-serif" x="54" y="126" font-size="50" font-weight="300" letter-spacing="-1.5" fill="{t['text_main']}">{escape(title)}{it_span}</text>
      <text class="{pid}-sans" x="56" y="166" font-size="16.5" fill="{t['text_muted']}">{escape(desc)}</text>
      <text class="{pid}-mono" x="56" y="200" font-size="12.2" fill="{t['accent_bright']}"><tspan fill="{t['accent']}">BUILT ›</tspan> {escape(built)}</text>
      <line class="{pid}-draw" x1="56" y1="226" x2="680" y2="226" stroke="{t['border']}" stroke-opacity=".35"/>
{metric_svg}
      {"".join(chip_svg)}
    </g>
    <g class="{pid}-in {pid}-d2"><g transform="translate(0 35)">
{visual_svg}
    </g></g>
    <rect x=".5" y=".5" width="1199" height="369" rx="17.5" fill="none" stroke="{t['border']}" stroke-opacity="{t['border_op']}"/>
    <rect class="{pid}-trace" style="animation-delay:{delay_trace}" x=".5" y=".5" width="1199" height="369" rx="17.5" fill="none" stroke="url(#{pid}-trace)" stroke-width="1.6" stroke-linecap="round"/>
  </g>
</svg>'''


def render_projects(t: dict) -> dict:
    stages = ["Listen", "Intent", "Route", "Run", "Reply"]
    stage_boxes = []
    for i, st in enumerate(stages):
        sx = 760 + i * 84
        bgn = f"{1.0 + i * 0.6:.1f}s"
        stage_boxes.append(
            f'''        <g transform="translate({sx} 112)">
          <rect width="76" height="58" rx="9" fill="{t['pill_bg']}" stroke="{t['border']}" stroke-opacity=".35">
            <animate attributeName="fill" values="{t['pill_bg']};{t['pill_active']};{t['pill_bg']};{t['pill_bg']}" keyTimes="0;.08;.2;1" dur="6s" begin="{bgn}" repeatCount="indefinite"/>
            <animate attributeName="stroke-opacity" values=".35;1;.35;.35" keyTimes="0;.08;.2;1" dur="6s" begin="{bgn}" repeatCount="indefinite"/>
          </rect>
          <text class="p1-mono" x="8" y="18" font-size="9" fill="{t['text_muted']}">0{i+1}</text>
          <text class="p1-mono" x="38" y="40" font-size="10" text-anchor="middle" fill="{t['text_main']}">{st}</text>
        </g>'''
        )
    vis_kairo = f'''      <g>
        <rect x="760" y="50" width="276" height="38" rx="12" fill="{t['card']}" fill-opacity=".85" stroke="{t['border']}" stroke-opacity=".35"/>
        <text class="p1-mono" x="776" y="74" font-size="12" fill="{t['text_main']}">&gt; kairo launch --workspace</text>
{chr(10).join(stage_boxes)}
        <text class="p1-mono" x="1176" y="214" font-size="12" text-anchor="end" fill="{t['accent_bright']}">desktop agent · local commands ready</text>
        <text class="p1-mono" x="1176" y="240" font-size="10.5" text-anchor="end" letter-spacing="1.4" fill="{t['text_muted']}">PYTHON · TYPESCRIPT · BATCH AUTOMATION</text>
      </g>'''

    vis_fycs = f'''      <g transform="translate(870 46)">
        <rect x="-40" y="22" width="150" height="196" rx="10" fill="{t['card_alt']}" stroke="{t['border']}" stroke-opacity=".22" transform="rotate(-9 35 120)"/>
        <rect x="-10" y="14" width="150" height="196" rx="10" fill="{t['card']}" stroke="{t['border']}" stroke-opacity=".3" transform="rotate(-3 65 112)"/>
        <g transform="rotate(4 120 110)">
          <rect x="44" y="8" width="150" height="200" rx="10" fill="{t['pill_bg']}" stroke="{t['border']}" stroke-opacity=".45"/>
          <g fill="{t['text_main']}" fill-opacity=".18">
            <rect x="64" y="34" width="110" height="5" rx="2.5"/><rect x="64" y="52" width="90" height="5" rx="2.5"/>
            <rect x="64" y="88" width="110" height="5" rx="2.5"/><rect x="64" y="124" width="100" height="5" rx="2.5"/>
            <rect x="64" y="160" width="110" height="5" rx="2.5"/><rect x="64" y="178" width="70" height="5" rx="2.5"/>
          </g>
          <rect x="64" y="70" width="104" height="5" rx="2.5" fill="{t['accent']}" filter="url(#p2-glowf)"/>
          <rect x="64" y="142" width="74" height="5" rx="2.5" fill="{t['accent_deep']}" filter="url(#p2-glowf)"/>
          <rect x="46" y="10" width="146" height="40" fill="{t['accent']}" fill-opacity=".12">
            <animate attributeName="y" values="10;166;10" dur="5s" repeatCount="indefinite" calcMode="spline" keySplines=".45 0 .55 1; .45 0 .55 1"/>
          </rect>
        </g>
        <g transform="translate(110 170)">
          <rect width="208" height="54" rx="10" fill="{t['card']}" fill-opacity=".94" stroke="{t['border']}" stroke-opacity=".4"/>
          <text class="p2-mono" x="14" y="22" font-size="10.5" fill="{t['text_main']}">Q · CS Semester PYQs?</text>
          <text class="p2-mono" x="14" y="40" font-size="10.5" fill="{t['accent']}">A · Notes &amp; labs synced</text>
        </g>
      </g>'''

    vis_flash = f'''      <g transform="translate(760 40)" class="p3-mono" font-size="13" text-anchor="middle">
        <text x="12" y="20" text-anchor="start" font-size="10.5" letter-spacing="2.2" fill="{t['text_muted']}">PDF · IMAGE · IN-BROWSER WORKER</text>
        <path d="M12 120 H70" stroke="{t['border']}" stroke-opacity=".5"/>
        <path class="p3-draw" d="M190 120 C 240 120, 250 64, 300 64" fill="none" stroke="{t['accent']}" stroke-width="1.6"/>
        <path d="M190 120 C 240 120, 250 176, 300 176" fill="none" stroke="{t['border']}" stroke-opacity=".45" stroke-dasharray="4 6"/>
        <rect x="70" y="98" width="120" height="44" rx="22" fill="{t['pill_bg']}" stroke="{t['border']}" stroke-opacity=".5"/>
        <text x="130" y="125" fill="{t['text_main']}">compress</text>
        <rect x="300" y="42" width="116" height="44" rx="22" fill="{t['pill_active']}" stroke="{t['accent']}"/>
        <text x="358" y="69" fill="{t['text_main']}">target KB</text>
        <rect x="300" y="154" width="116" height="44" rx="22" fill="{t['card']}" stroke="{t['border']}" stroke-opacity=".4"/>
        <text x="358" y="181" fill="{t['text_muted']}">drive export</text>
        <circle r="4.5" fill="{t['accent']}" filter="url(#p3-glowf)">
          <animateMotion dur="3.6s" repeatCount="indefinite" path="M12 120 H130 C 220 120, 250 64, 358 64" calcMode="spline" keyPoints="0;1" keyTimes="0;1" keySplines=".45 0 .55 1"/>
        </circle>
        <text x="12" y="236" text-anchor="start" font-size="10.5" letter-spacing="1.4" fill="{t['text_muted']}">zero server upload · Google Drive OAuth</text>
      </g>'''

    vis_stress = f'''      <g transform="translate(860 30)">
        <g transform="translate(0 200)">
          <path d="M0 0 L120 -46 L280 -46 L160 0 Z" fill="{t['pill_active']}" fill-opacity=".85" stroke="{t['accent']}" stroke-opacity=".75" stroke-dasharray="5 4"/>
          <text class="p4-mono" x="96" y="-17" font-size="10.5" fill="{t['text_main']}" transform="skewX(-38) translate(14 0)">web &amp; android core</text>
        </g>
        <g transform="translate(0 158)">
          <animateTransform attributeName="transform" type="translate" values="0 158; 0 152; 0 158" dur="6s" repeatCount="indefinite" calcMode="spline" keySplines=".45 0 .55 1; .45 0 .55 1"/>
          <path d="M0 0 L120 -46 L280 -46 L160 0 Z" fill="{t['pill_bg']}" fill-opacity=".92" stroke="{t['border']}" stroke-opacity=".5"/>
          <text class="p4-mono" x="96" y="-17" font-size="10.5" fill="{t['text_main']}" transform="skewX(-38) translate(14 0)">burnout logs</text>
        </g>
        <g transform="translate(0 116)">
          <animateTransform attributeName="transform" type="translate" values="0 116; 0 104; 0 116" dur="6s" repeatCount="indefinite" calcMode="spline" keySplines=".45 0 .55 1; .45 0 .55 1"/>
          <path d="M0 0 L120 -46 L280 -46 L160 0 Z" fill="{t['pill_bg']}" fill-opacity=".92" stroke="{t['border']}" stroke-opacity=".5"/>
          <text class="p4-mono" x="96" y="-17" font-size="10.5" fill="{t['text_main']}" transform="skewX(-38) translate(14 0)">cognitive state</text>
        </g>
        <g transform="translate(0 74)">
          <animateTransform attributeName="transform" type="translate" values="0 74; 0 56; 0 74" dur="6s" repeatCount="indefinite" calcMode="spline" keySplines=".45 0 .55 1; .45 0 .55 1"/>
          <path d="M0 0 L120 -46 L280 -46 L160 0 Z" fill="{t['pill_bg']}" fill-opacity=".92" stroke="{t['border']}" stroke-opacity=".5"/>
          <text class="p4-mono" x="96" y="-17" font-size="10.5" fill="{t['text_main']}" transform="skewX(-38) translate(14 0)">stress detection</text>
        </g>
      </g>
      <text class="p4-mono" x="1176" y="270" text-anchor="end" font-size="10.5" letter-spacing="1.4" fill="{t['text_muted']}">REAL-TIME WELLNESS TRACKING · WEB + ANDROID</text>'''

    is_dark = t["bg_0"].startswith("#0")
    v_safe = "#34D399" if is_dark else "#047857"
    v_warn = "#FBBF24" if is_dark else "#B45309"
    v_danger = "#FB7185" if is_dark else "#BE123C"
    vis_kavach = f'''      <g transform="translate(760 36)">
        <rect x="0" y="14" width="416" height="44" rx="12" fill="{t['card']}" fill-opacity=".9" stroke="{t['border']}" stroke-opacity=".35"/>
        <circle cx="24" cy="36" r="5" fill="{t['accent']}">
          <animate attributeName="opacity" values="1;.3;1" dur="2.2s" repeatCount="indefinite"/>
        </circle>
        <text class="p0-mono" x="42" y="40" font-size="11.5" letter-spacing="1.2" fill="{t['text_main']}">PRE-CLICK TRIAGE · UPI · URL · APK</text>
        <g transform="translate(0 78)">
          <rect width="130" height="58" rx="10" fill="{t['pill_bg']}" stroke="{t['border']}" stroke-opacity=".35">
            <animate attributeName="fill" values="{t['pill_bg']};{t['pill_active']};{t['pill_bg']};{t['pill_bg']}" keyTimes="0;.1;.25;1" dur="6s" begin="0.8s" repeatCount="indefinite"/>
          </rect>
          <text class="p0-mono" x="12" y="20" font-size="9" fill="{t['text_muted']}">01</text>
          <text class="p0-mono" x="65" y="41" font-size="11" text-anchor="middle" fill="{t['text_main']}">UPI QR</text>
        </g>
        <g transform="translate(143 78)">
          <rect width="130" height="58" rx="10" fill="{t['pill_bg']}" stroke="{t['border']}" stroke-opacity=".35">
            <animate attributeName="fill" values="{t['pill_bg']};{t['pill_active']};{t['pill_bg']};{t['pill_bg']}" keyTimes="0;.1;.25;1" dur="6s" begin="2.4s" repeatCount="indefinite"/>
          </rect>
          <text class="p0-mono" x="12" y="20" font-size="9" fill="{t['text_muted']}">02</text>
          <text class="p0-mono" x="65" y="41" font-size="11" text-anchor="middle" fill="{t['text_main']}">URL / SSRF</text>
        </g>
        <g transform="translate(286 78)">
          <rect width="130" height="58" rx="10" fill="{t['pill_bg']}" stroke="{t['border']}" stroke-opacity=".35">
            <animate attributeName="fill" values="{t['pill_bg']};{t['pill_active']};{t['pill_bg']};{t['pill_bg']}" keyTimes="0;.1;.25;1" dur="6s" begin="4.0s" repeatCount="indefinite"/>
          </rect>
          <text class="p0-mono" x="12" y="20" font-size="9" fill="{t['text_muted']}">03</text>
          <text class="p0-mono" x="65" y="41" font-size="11" text-anchor="middle" fill="{t['text_main']}">APK / DEX</text>
        </g>
        <g transform="translate(0 154)" class="p0-mono" font-size="10" text-anchor="middle">
          <rect x="0" y="0" width="128" height="32" rx="16" fill="{t['card']}" stroke="{v_safe}" stroke-opacity=".75"/>
          <text x="64" y="20" fill="{v_safe}">SAFE 0–29</text>
          <rect x="144" y="0" width="128" height="32" rx="16" fill="{t['card']}" stroke="{v_warn}" stroke-opacity=".75"/>
          <text x="208" y="20" fill="{v_warn}">WARN 30–64</text>
          <rect x="288" y="0" width="128" height="32" rx="16" fill="{t['card']}" stroke="{v_danger}" stroke-opacity=".75"/>
          <text x="352" y="20" fill="{v_danger}">DANGER 65+</text>
        </g>
        <text class="p0-mono" x="416" y="220" font-size="10.5" text-anchor="end" letter-spacing="1.2" fill="{t['accent_bright']}">VERCEL + RENDER DOCKER · ZERO-AUTH STATELESS</text>
        <text class="p0-mono" x="416" y="242" font-size="10" text-anchor="end" letter-spacing="1.2" fill="{t['text_muted']}">ZIP-BOMB GUARD · RATE LIMIT · 6 DEMO PRESETS</text>
      </g>'''

    return {
        "project-kavachscan.svg": render_project_card(
            t,
            "p0",
            "0.0s",
            "01 · CYBERSECURITY · FULL-STACK · v1.0.0",
            "KavachScan",
            "Pre-Click Triage",
            "Indian scam triage for UPI QR codes, phishing URLs & malicious APKs.",
            "FastAPI + Docker API, React/Vite UI, SSRF & zip-bomb guards",
            [("3 Scanners", "UPI QR · URL · APK static"), ("40/40", "Backend unit tests"), ("Dual Mode", "SQLite + browser storage")],
            ["FastAPI", "React", "Vite", "Docker", "Render", "Vercel"],
            vis_kavach,
        ),
        "project-kairo-ai.svg": render_project_card(
            t,
            "p1",
            "-1.4s",
            "02 · DESKTOP AI ASSISTANT · PRIVATE REPO",
            "Kairo AI",
            "Desktop-First",
            "Desktop-first AI assistant engineered for local automation and workflows.",
            "Python core engine, TypeScript UI layer & Windows batch scripts",
            [("77.8%", "Python core"), ("18.8%", "TypeScript UI"), ("2.1%", "Batchfile (1.3% other)")],
            ["Python", "TypeScript", "Batchfile", "Desktop AI", "In Development"],
            vis_kairo,
        ),
        "project-fycs-study-hub.svg": render_project_card(
            t,
            "p2",
            "-2.8s",
            "03 · EDTECH PORTAL · TEAM COLLABORATION",
            "FYCS Study Hub",
            "",
            "Mobile-first CS portal for notes, practicals, PYQs & assignments.",
            "Primary: Rishikesh Sahu · Secondary: Piyush Gupta (Google Auth + AI)",
            [("4 Modules", "Notes · Labs · PYQs · Tasks"), ("Google Auth", "Admin & student portal"), ("Team", "Primary + Secondary")],
            ["React", "Tailwind CSS", "Firebase", "AI Assistant", "Private Repo"],
            vis_fycs,
        ),
        "project-flash-crush-files.svg": render_project_card(
            t,
            "p3",
            "-4.2s",
            "04 · FILE UTILITY · PRIVACY-FIRST · 2026",
            "Flash Crush-Files",
            "Compressify v2",
            "Fast, private, in-browser PDF & image compressor and format converter.",
            "Canvas KB targeting, PDF reduction & universal Google Drive export",
            [("Up to 80%", "PDF size reduction"), ("5 Formats", "PNG · JPG · WebP · BMP · GIF"), ("100% Local", "No server uploads")],
            ["React", "Vite", "Tailwind CSS", "Vercel", "Drive OAuth"],
            vis_flash,
        ),
        "project-stresssense.svg": render_project_card(
            t,
            "p4",
            "-5.6s",
            "05 · COGNITIVE WELLNESS · WEB & ANDROID",
            "StressSense",
            "",
            "Real-time stress level detection and wellness tracking platform.",
            "Burnout monitoring, cognitive wellness flow & cross-platform build",
            [("Web + App", "Browser & Android"), ("Real-Time", "Stress level detection"), ("Wellness", "Burnout tracking")],
            ["JavaScript", "HTML5", "Android", "Vercel"],
            vis_stress,
        ),
    }


def render_toolkit(t: dict) -> str:
    panels = [
        (32, 32, "p1", "0.00s", "01  LANGUAGES", [("JavaScript", "40", "FAVORITE", "text_main"), ("TypeScript  ·  Python", "26", "", "text_main"), ("Java  ·  HTML  ·  CSS", "21", "", "text_muted")], ""),
        (420, 32, "p2", "-1.15s", "02  JS FRAMEWORKS & UI", [("React  ·  Next.js", "30", "", "text_main"), ("Tailwind CSS  ·  Vite", "24", "", "text_main"), ("Bootstrap", "22", "", "text_muted")], "RESPONSIVE CLIENT INTERFACES"),
        (808, 32, "p3", "-2.30s", "03  BACKEND & CLOUD", [("FastAPI  ·  Node.js", "30", "", "text_main"), ("Express · Firebase · Supabase", "21", "", "text_main"), ("SQLite · REST APIs · Render", "20", "", "text_muted")], "DOCKER · VERCEL · STATELESS API"),
        (32, 268, "p4", "-3.45s", "04  AI & AGENTIC IDES", [("Gemini · Claude · ChatGPT", "25", "", "text_main"), ("Antigravity · Cursor · Qoder", "23", "", "text_main"), ("Vibe Coding Workflow", "20", "", "text_muted")], "IBM AI FUNDAMENTALS CERTIFIED"),
        (420, 268, "p5", "-4.60s", "05  DESKTOP & AUTOMATION", [("Python  ·  Batchfile", "28", "", "text_main"), ("Docker  ·  GitHub Actions", "23", "", "text_main"), ("SVG · Static Analysis", "21", "", "text_muted")], "KAVACHSCAN & KAIRO AI CORE"),
        (808, 268, "p6", "-5.75s", "06  TOOLS & CS CORE", [("Git · GitHub · VS Code", "25", "", "text_main"), ("Postman · Figma · PowerShell", "21", "", "text_main"), ("B.Sc. CS · SYCS Core", "21", "", "text_muted")], ""),
    ]
    panel_svg = []
    for px, py, pc, pdel, head, lines, foot in panels:
        y_map = [92, 134, 168]
        line_tags = []
        for idx, (txt, fs, badge, col_k) in enumerate(lines):
            btag = f' <tspan font-size="12.5" class="tc-mono" fill="{t["accent"]}" dy="-16">{escape(badge)}</tspan>' if badge else ""
            line_tags.append(
                f'    <text class="tc-serif" x="24" y="{y_map[idx]}" font-size="{fs}" font-weight="300" fill="{t[col_k]}">{escape(txt)}{btag}</text>'
            )
        ftag = f'\n    <text class="tc-mono" x="24" y="188" font-size="10" letter-spacing="1.4" fill="{t["text_muted"]}">{escape(foot)}</text>' if foot else ""
        panel_svg.append(
            f'''  <g class="tc-panel tc-{pc}"><g transform="translate({px} {py})">
    <rect width="360" height="200" rx="14" fill="{t['card']}" fill-opacity=".9" stroke="{t['border']}" stroke-opacity=".26"/>
    <rect class="tc-trace" style="animation-delay:{pdel}" width="360" height="200" rx="14" fill="none" stroke="url(#tc-trace)" stroke-width="1.4" stroke-linecap="round"/>
    <text class="tc-mono" x="24" y="38" font-size="11" letter-spacing="2.4" fill="{t['accent']}">{escape(head)}</text>
{chr(10).join(line_tags)}{ftag}
  </g></g>'''
        )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 500" width="1200" height="500" role="img" aria-labelledby="tc-title tc-desc">
  <title id="tc-title">Tech stack</title>
  <desc id="tc-desc">Favorite stack JavaScript and JS frameworks (React, Next.js, Node.js, Express, TypeScript), FastAPI, Python, Batchfile, Docker, SQLite, Render, Tailwind CSS, Firebase, Supabase, Vercel, Git, Gemini, Claude, ChatGPT, Antigravity, Cursor, Qoder.</desc>
  <defs>
    <linearGradient id="tc-bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{t['bg_0']}"/><stop offset="1" stop-color="{t['bg_1']}"/></linearGradient>
    <radialGradient id="tc-glow" cx="50%" cy="50%" r="60%"><stop offset="0" stop-color="{t['glow_strong']}" stop-opacity=".38"/><stop offset="1" stop-color="{t['glow_dim']}" stop-opacity="0"/></radialGradient>
    <radialGradient id="tc-pulse"><stop offset="0" stop-color="{t['text_main']}"/><stop offset=".5" stop-color="{t['accent']}" stop-opacity=".6"/><stop offset="1" stop-color="{t['accent_deep']}" stop-opacity="0"/></radialGradient>
    <linearGradient id="tc-trace" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{t['trace_0']}"/><stop offset=".45" stop-color="{t['trace_1']}"/><stop offset="1" stop-color="{t['accent']}" stop-opacity="0"/></linearGradient>
  </defs>
  <style>
    .tc-serif {{ font-family: Georgia, "Iowan Old Style", "Palatino Linotype", "Times New Roman", serif; }}
    .tc-mono {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, "Liberation Mono", monospace; }}
    .tc-panel {{ animation: tc-in 1.1s cubic-bezier(.16,1,.3,1) both; }}
    .tc-p1 {{ animation-delay: .05s; }} .tc-p2 {{ animation-delay: .2s; }} .tc-p3 {{ animation-delay: .35s; }}
    .tc-p4 {{ animation-delay: .5s; }} .tc-p5 {{ animation-delay: .65s; }} .tc-p6 {{ animation-delay: .8s; }}
    .tc-web {{ stroke-dasharray: 1800; stroke-dashoffset: 1800; animation: tc-draw 3s cubic-bezier(.65,0,.35,1) 1s forwards; }}
    @keyframes tc-in {{ from {{ opacity: 0; transform: translateY(12px); }} to {{ opacity: 1; transform: none; }} }}
    @keyframes tc-draw {{ to {{ stroke-dashoffset: 0; }} }}
    .tc-trace {{ stroke-dasharray: 201 1120; stroke-dashoffset: 1321; animation: tc-trace 7s linear infinite; }}
    @keyframes tc-trace {{ to {{ stroke-dashoffset: 0; }} }}
    @media (prefers-reduced-motion: reduce) {{ .tc-panel {{ animation: none; }} .tc-web {{ animation: none; stroke-dashoffset: 0; }} .tc-trace {{ display: none; }} }}
  </style>
  <rect width="1200" height="500" rx="20" fill="url(#tc-bg)"/>
  <rect width="1200" height="500" rx="20" fill="url(#tc-glow)"/>
  <rect x=".5" y=".5" width="1199" height="499" rx="19.5" fill="none" stroke="{t['border']}" stroke-opacity="{t['border_op']}"/>
  <path class="tc-web" d="M24 250 H1176 M406 24 V476 M794 24 V476" fill="none" stroke="{t['border']}" stroke-opacity=".24"/>
  <circle cx="0" cy="250" r="8" fill="url(#tc-pulse)" opacity="0">
    <animate attributeName="cx" values="24;1176" dur="9s" begin="3s" repeatCount="indefinite" calcMode="spline" keyTimes="0;1" keySplines=".45 0 .55 1"/>
    <animate attributeName="opacity" values="0;1;1;0" keyTimes="0;.1;.9;1" dur="9s" begin="3s" repeatCount="indefinite"/>
  </circle>
  <g fill="{t['bg_1']}" stroke="{t['accent']}">
    <rect x="400" y="244" width="12" height="12" transform="rotate(45 406 250)"/>
    <rect x="788" y="244" width="12" height="12" transform="rotate(45 794 250)"/>
  </g>
{chr(10).join(panel_svg)}
</svg>'''


def render_certifications(t: dict) -> str:
    certs = [
        (40, "0.20s", "2.00s", "IBM SKILLSBUILD", "Artificial Intelligence", "Fundamentals", "Issued Feb 21, 2026 · Credly fab13010"),
        (422, "0.35s", "2.50s", "IBM SKILLSBUILD", "Customer Engagement:", "Problem Solving & Process Controls", "Issued Feb 12, 2026 · Credly 86e5d15b"),
        (804, "0.50s", "3.00s", "IBM SKILLSBUILD", "Customer Engagement:", "Communication & Personality Dynamics", "Issued Feb 12, 2026 · Credly 165e8323"),
    ]
    tiles = []
    for tx, dt, de, issuer, l1, l2, sub in certs:
        tiles.append(
            f'''  <g class="ce-tile" style="animation-delay:{dt}"><g transform="translate({tx} 36)">
    <rect width="356" height="188" rx="14" fill="{t['card']}" stroke="{t['border']}" stroke-opacity="{t['card_stroke_op']}"/>
    <rect width="356" height="188" rx="14" fill="none" stroke="url(#ce-edge)" stroke-width="1.3" class="ce-edge" style="animation-delay:{de}"/>
    <text class="ce-mono" x="24" y="38" font-size="11.5" letter-spacing="2.4" fill="{t['accent']}">{escape(issuer)}</text>
    <circle cx="328" cy="33" r="3.5" fill="{t['accent']}"/><circle cx="316" cy="33" r="3.5" fill="{t['accent_deep']}"/>
    <line x1="24" y1="56" x2="332" y2="56" stroke="{t['border']}" stroke-opacity=".18"/>
    <text class="ce-serif" x="24" y="92" font-size="21" font-weight="300" fill="{t['text_main']}">{escape(l1)}</text>
    <text class="ce-sans" x="24" y="120" font-size="14.5" fill="{t['accent_bright']}">{escape(l2)}</text>
    <text class="ce-mono" x="24" y="164" font-size="10.5" letter-spacing="1" fill="{t['text_muted']}">{escape(sub)}</text>
  </g></g>'''
        )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 260" width="1200" height="260" role="img" aria-labelledby="ce-t ce-d">
  <title id="ce-t">Verified IBM SkillsBuild Certifications</title>
  <desc id="ce-d">IBM SkillsBuild Artificial Intelligence Fundamentals (Feb 21, 2026); Customer Engagement: Problem Solving and Process Controls (Feb 12, 2026); Customer Engagement: Communication and Personality Dynamics (Feb 12, 2026).</desc>
  <defs>
    <linearGradient id="ce-bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{t['bg_0']}"/><stop offset="1" stop-color="{t['bg_1']}"/></linearGradient>
    <radialGradient id="ce-glow" cx="15%" cy="100%" r="70%"><stop offset="0" stop-color="{t['glow_strong']}" stop-opacity=".42"/><stop offset="1" stop-color="{t['glow_dim']}" stop-opacity="0"/></radialGradient>
    <linearGradient id="ce-edge" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{t['trace_0']}"/><stop offset=".5" stop-color="{t['trace_1']}"/><stop offset="1" stop-color="{t['accent']}" stop-opacity="0"/></linearGradient>
  </defs>
  <style>
    .ce-serif {{ font-family: Georgia, "Iowan Old Style", "Palatino Linotype", "Times New Roman", serif; }}
    .ce-mono {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, "Liberation Mono", monospace; }}
    .ce-sans {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; }}
    .ce-tile {{ animation: ce-in 1s cubic-bezier(.34,1.3,.64,1) both; }}
    .ce-edge {{ stroke-dasharray: 1088; stroke-dashoffset: 1088; animation: ce-edge 6s cubic-bezier(.65,0,.35,1) infinite; }}
    @keyframes ce-in {{ from {{ opacity: 0; transform: translateY(18px) scale(.97); }} to {{ opacity: 1; transform: none; }} }}
    @keyframes ce-edge {{ 0% {{ stroke-dashoffset: 1088; opacity: 1; }} 40% {{ stroke-dashoffset: 0; opacity: 1; }} 60%, 100% {{ stroke-dashoffset: 0; opacity: 0; }} }}
    @media (prefers-reduced-motion: reduce) {{ .ce-tile {{ animation: none; }} .ce-edge {{ display: none; }} }}
  </style>
  <rect width="1200" height="260" rx="20" fill="url(#ce-bg)"/>
  <rect width="1200" height="260" rx="20" fill="url(#ce-glow)"/>
  <rect x=".5" y=".5" width="1199" height="259" rx="19.5" fill="none" stroke="{t['border']}" stroke-opacity="{t['border_op']}"/>
{chr(10).join(tiles)}
</svg>'''


def render_footer(t: dict) -> str:
    sparks = [
        (451, 1.0, "7.3s", "2.4s", 108), (216, 1.5, "5.3s", "0.3s", 44),
        (208, 1.1, "5.5s", "0.4s", 94), (180, 1.2, "6.9s", "0.7s", 120),
        (716, 1.4, "7.3s", "3.5s", 68), (167, 1.4, "5.9s", "0.8s", 109),
        (240, 1.7, "6.0s", "3.4s", 53), (715, 1.1, "6.0s", "1.1s", 48),
        (697, 1.7, "4.2s", "1.2s", 94), (915, 1.5, "5.1s", "3.5s", 78),
        (374, 1.2, "6.8s", "4.2s", 113), (427, 1.7, "5.8s", "5.3s", 76),
    ]
    spark_svg = "\n".join(
        f'    <circle cx="{cx}" cy="230" r="{r}"><animate attributeName="cy" values="232;{ty}" dur="{dur}" begin="{beg}" repeatCount="indefinite"/><animate attributeName="opacity" values="0;.85;0" dur="{dur}" begin="{beg}" repeatCount="indefinite"/></circle>'
        for cx, r, dur, beg, ty in sparks
    )
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 230" width="1200" height="230" role="img" aria-labelledby="sig-title">
  <title id="sig-title">Piyush Gupta — Blending human creativity with next-gen AI.</title>
  <defs>
    <linearGradient id="sig-bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{t['bg_1']}"/><stop offset="1" stop-color="{t['bg_0']}"/></linearGradient>
    <radialGradient id="sig-glow" cx="50%" cy="100%" r="70%"><stop offset="0" stop-color="{t['glow_strong']}" stop-opacity=".45"/><stop offset="1" stop-color="{t['glow_dim']}" stop-opacity="0"/></radialGradient>
    <linearGradient id="sig-line" gradientUnits="userSpaceOnUse" x1="100" y1="0" x2="1100" y2="0"><stop offset="0" stop-color="{t['accent_deep']}" stop-opacity="0"/><stop offset=".5" stop-color="{t['accent']}"/><stop offset="1" stop-color="{t['accent_deep']}" stop-opacity="0"/></linearGradient>
  </defs>
  <style>
    .sig-serif {{ font-family: Georgia, "Iowan Old Style", "Palatino Linotype", "Times New Roman", serif; }}
    .sig-mono {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, "Liberation Mono", monospace; }}
    .sig-name {{ stroke: {t['sig_fill']}; stroke-width: 1; fill: {t['sig_fill']}; fill-opacity: 0; stroke-dasharray: 900; stroke-dashoffset: 900; animation: sig-write 3.6s cubic-bezier(.65,0,.35,1) .3s forwards; }}
    .sig-rule {{ stroke-dasharray: 1000; stroke-dashoffset: 1000; animation: sig-draw 2.4s cubic-bezier(.65,0,.35,1) 1.6s forwards; }}
    .sig-in {{ animation: sig-in 1.4s ease 2.6s both; }}
    @keyframes sig-write {{ 70% {{ stroke-dashoffset: 0; fill-opacity: 0; }} 100% {{ stroke-dashoffset: 0; fill-opacity: 1; }} }}
    @keyframes sig-draw {{ to {{ stroke-dashoffset: 0; }} }}
    @keyframes sig-in {{ from {{ opacity: 0; }} to {{ opacity: 1; }} }}
    @media (prefers-reduced-motion: reduce) {{ .sig-name {{ animation: none; stroke-dashoffset: 0; fill-opacity: 1; }} .sig-rule {{ animation: none; stroke-dashoffset: 0; }} .sig-in {{ animation: none; }} .sig-sparks {{ display: none; }} }}
  </style>
  <rect width="1200" height="230" rx="20" fill="url(#sig-bg)"/>
  <rect width="1200" height="230" rx="20" fill="url(#sig-glow)"/>
  <rect x=".5" y=".5" width="1199" height="229" rx="19.5" fill="none" stroke="{t['border']}" stroke-opacity="{t['border_op']}"/>
  <g class="sig-sparks" fill="{t['accent']}" opacity=".9">
{spark_svg}
  </g>
  <text class="sig-serif sig-name" x="600" y="104" text-anchor="middle" font-size="76" font-style="italic" font-weight="300" letter-spacing="-1">Piyush</text>
  <path class="sig-rule" d="M100 134 H1100" stroke="url(#sig-line)" stroke-width="1"/>
  <circle cx="600" cy="134" r="3" fill="{t['text_main']}" class="sig-in"><animate attributeName="r" values="3;5;3" dur="3.2s" repeatCount="indefinite"/></circle>
  <g class="sig-in">
    <text class="sig-serif" x="600" y="176" text-anchor="middle" font-size="20" font-style="italic" fill="{t['text_main']}">Blending human creativity with next-gen AI.</text>
    <text class="sig-mono" x="600" y="206" text-anchor="middle" font-size="11" letter-spacing="2.8" fill="{t['text_muted']}">BNN COLLEGE BHIWANDI · SYCS · FULL-STACK &amp; AI BUILDER</text>
  </g>
</svg>'''


def main() -> None:
    portrait_b64 = ensure_portrait_b64()
    titles = [
        ("title-about.svg", "ta", "01", "ABOUT", "Hello, I'm", "Piyush.", "WHO I AM"),
        ("title-recognition.svg", "tr", "02", "RECOGNITION", "Milestones &", "Academics.", "ON THE RECORD"),
        ("title-work.svg", "tw", "03", "SELECTED WORK", "Products,", "built with intent.", "SHIPPED & BUILDING"),
        ("title-toolkit.svg", "tt", "04", "TOOLKIT", "Tools I", "reach for.", "STACK & WORKFLOW"),
        ("title-commits.svg", "tc", "05", "COMMIT LOG", "A year of", "building.", "PAST 12 MONTHS"),
        ("title-certifications.svg", "te", "06", "CERTIFICATIONS", "Verified", "credentials.", "IBM SKILLSBUILD"),
        ("title-connect.svg", "tn", "07", "CONNECT", "Let's build", "something together.", "GET IN TOUCH"),
    ]

    count = 0
    for mode, theme in THEMES.items():
        out_dir = ROOT / "assets" / mode
        out_dir.mkdir(parents=True, exist_ok=True)
        files = {
            "piyush-hero-portrait.svg": render_hero(theme, portrait_b64),
            "about-intro.svg": render_about(theme),
            "achievement-motif.svg": render_recognition(theme),
            "tech-constellation.svg": render_toolkit(theme),
            "certifications.svg": render_certifications(theme),
            "footer-signature.svg": render_footer(theme),
        }
        for fname, uid, num, sec, head, em, tag in titles:
            files[fname] = render_title(theme, uid, num, sec, head, em, tag)
        files.update(render_projects(theme))

        for fname, content in files.items():
            (out_dir / fname).write_text(content + "\n", encoding="utf-8")
            count += 1

    print(f"Generated {count} SVGs across assets/dark and assets/light.")


if __name__ == "__main__":
    main()
