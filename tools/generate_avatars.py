"""Generate refined, modern editorial-style SVG avatars and portraits for Horizon 2046."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DIRS = [ROOT / 'public' / 'assets' / 'engine-art', ROOT / 'public' / 'assets' / 'scenes']

COMMON_DEFS = """<defs>
  <linearGradient id="skin" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0%" stop-color="#f5dec4"/>
    <stop offset="100%" stop-color="#e3be9a"/>
  </linearGradient>
  <linearGradient id="travCoat" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0%" stop-color="#a84938"/>
    <stop offset="100%" stop-color="#762d22"/>
  </linearGradient>
  <linearGradient id="travScarf" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0%" stop-color="#e8b86d"/>
    <stop offset="100%" stop-color="#c98d3f"/>
  </linearGradient>
  <linearGradient id="curCoat" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0%" stop-color="#4e6357"/>
    <stop offset="100%" stop-color="#314138"/>
  </linearGradient>
  <linearGradient id="hairDark" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0%" stop-color="#3b322d"/>
    <stop offset="100%" stop-color="#221c19"/>
  </linearGradient>
  <linearGradient id="hairSilver" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0%" stop-color="#ebe4d5"/>
    <stop offset="100%" stop-color="#bfb49e"/>
  </linearGradient>
  <radialGradient id="travBg" cx="50%" cy="38%" r="65%">
    <stop offset="0%" stop-color="#e9ddc4"/>
    <stop offset="100%" stop-color="#b9a888"/>
  </radialGradient>
  <radialGradient id="curBg" cx="50%" cy="38%" r="65%">
    <stop offset="0%" stop-color="#dce2d5"/>
    <stop offset="100%" stop-color="#96a391"/>
  </radialGradient>
  <radialGradient id="narBg" cx="50%" cy="45%" r="60%">
    <stop offset="0%" stop-color="#3b352d"/>
    <stop offset="100%" stop-color="#191612"/>
  </radialGradient>
</defs>"""

INK = '#241f1c'

def wrap_svg(body, w=120, h=370, vb=None):
    vb = vb or f'0 0 {w} {h}'
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" width="{w}" height="{h}">{COMMON_DEFS}{body}</svg>'

def traveler_svg(stride=0, bob=0, walking=False):
    # stride in [-1, 0, 1]
    l_hip = stride * 12
    r_hip = -stride * 12
    l_arm = -stride * 9
    r_arm = stride * 9
    scarf_lift = -3 if walking else 0

    body = f'<g transform="translate(0 {bob})">'
    # Back arm
    body += (
        f'<path d="M44 136 Q{30+l_arm} 170 {28+l_arm} 208" fill="none" stroke="#6d291f" stroke-width="13" stroke-linecap="round"/>'
        f'<path d="M44 136 Q{30+l_arm} 170 {28+l_arm} 208" fill="none" stroke="{INK}" stroke-width="2" stroke-linecap="round"/>'
        f'<circle cx="{28+l_arm}" cy="211" r="6" fill="url(#skin)" stroke="{INK}" stroke-width="1.8"/>'
    )
    # Legs (trousers + sleek boots)
    # Back leg
    body += (
        f'<path d="M51 240 L{45+l_hip} 302 L{42+l_hip} 348" fill="none" stroke="#36322f" stroke-width="15" stroke-linecap="round" stroke-linejoin="round"/>'
        f'<path d="M51 240 L{45+l_hip} 302 L{42+l_hip} 348" fill="none" stroke="{INK}" stroke-width="2" stroke-linecap="round"/>'
        f'<path d="M{34+l_hip} 346 H{54+l_hip} Q{58+l_hip} 358 {45+l_hip} 358 H{33+l_hip} Z" fill="#231e1b" stroke="{INK}" stroke-width="2"/>'
    )
    # Front leg
    body += (
        f'<path d="M67 240 L{69+r_hip} 302 L{70+r_hip} 348" fill="none" stroke="#47413c" stroke-width="15" stroke-linecap="round" stroke-linejoin="round"/>'
        f'<path d="M67 240 L{69+r_hip} 302 L{70+r_hip} 348" fill="none" stroke="{INK}" stroke-width="2" stroke-linecap="round"/>'
        f'<path d="M{62+r_hip} 346 H{84+r_hip} Q{90+r_hip} 358 {75+r_hip} 358 H{61+r_hip} Z" fill="#231e1b" stroke="{INK}" stroke-width="2"/>'
    )
    # Coat torso (tailored silhouette)
    body += (
        f'<path d="M41 124 Q60 118 79 124 L89 246 Q60 253 31 246 Z" fill="url(#travCoat)" stroke="{INK}" stroke-width="2.4" stroke-linejoin="round"/>'
        f'<path d="M58 132 V246 M43 130 L57 166 L75 130" fill="none" stroke="{INK}" stroke-width="1.6" opacity="0.65"/>'
        # Collar & inner shirt
        f'<path d="M48 121 L59 138 L71 121 Z" fill="#efe6d2" stroke="{INK}" stroke-width="1.6"/>'
    )
    # Satchel strap & messenger bag
    body += (
        f'<path d="M42 128 L82 204" stroke="#8a6a43" stroke-width="5.5" stroke-linecap="round"/>'
        f'<path d="M42 128 L82 204" stroke="{INK}" stroke-width="1.4" stroke-linecap="round"/>'
        f'<rect x="72" y="196" width="24" height="28" rx="4" fill="#9c784c" stroke="{INK}" stroke-width="2"/>'
        f'<path d="M72 206 H96" stroke="{INK}" stroke-width="1.6"/>'
        f'<circle cx="84" cy="208" r="2.2" fill="#e7c473"/>'
    )
    # Flowing warm scarf
    body += (
        f'<path d="M42 119 Q60 130 78 119 Q82 132 62 135 Q40 134 42 119 Z" fill="url(#travScarf)" stroke="{INK}" stroke-width="2"/>'
        f'<path d="M47 128 Q32 {148+scarf_lift} 26 {168+scarf_lift} L38 {171+scarf_lift} Q44 150 55 131 Z" fill="url(#travScarf)" stroke="{INK}" stroke-width="1.8" stroke-linejoin="round"/>'
    )
    # Neck & Head (smooth editorial curves, profile-3/4 facing right)
    body += (
        f'<rect x="52" y="102" width="14" height="20" rx="5" fill="url(#skin)" stroke="{INK}" stroke-width="2"/>'
        f'<path d="M39 68 Q39 38 61 38 Q82 38 83 66 Q84 96 68 106 Q54 111 44 100 Q39 89 39 68 Z" fill="url(#skin)" stroke="{INK}" stroke-width="2.2"/>'
        # Ear
        f'<path d="M41 72 Q35 72 36 80 Q37 87 42 86" fill="#ebc9a6" stroke="{INK}" stroke-width="1.8"/>'
        # Expressive eyes & brow
        f'<path d="M58 67 Q64 64 70 66 M75 66 Q79 64 82 67" fill="none" stroke="{INK}" stroke-width="1.8" stroke-linecap="round"/>'
        f'<ellipse cx="64" cy="74" rx="2.5" ry="3.2" fill="{INK}"/>'
        f'<ellipse cx="77" cy="74" rx="2.3" ry="3.2" fill="{INK}"/>'
        f'<circle cx="65" cy="72.6" r="0.9" fill="#fff"/>'
        f'<circle cx="78" cy="72.6" r="0.9" fill="#fff"/>'
        # Soft nose & friendly subtle smile
        f'<path d="M72 75 Q75 83 71 86" fill="none" stroke="{INK}" stroke-width="1.7" stroke-linecap="round"/>'
        f'<path d="M62 93 Q68 96 74 92" fill="none" stroke="{INK}" stroke-width="1.8" stroke-linecap="round"/>'
        f'<ellipse cx="56" cy="83" rx="4.2" ry="2.2" fill="#d98972" opacity="0.35"/>'
        # Stylish layered hair
        f'<path d="M36 74 Q32 45 48 33 Q67 22 83 37 Q91 48 84 61 Q78 49 65 49 Q52 49 44 63 Q42 71 40 76 Z" fill="url(#hairDark)" stroke="{INK}" stroke-width="2.2" stroke-linejoin="round"/>'
        f'<path d="M51 39 Q65 32 76 42" fill="none" stroke="#66584f" stroke-width="1.4" stroke-linecap="round"/>'
    )
    # Front arm
    body += (
        f'<path d="M76 135 Q{86+r_arm} 170 {81+r_arm} 206" fill="none" stroke="url(#travCoat)" stroke-width="13" stroke-linecap="round"/>'
        f'<path d="M76 135 Q{86+r_arm} 170 {81+r_arm} 206" fill="none" stroke="{INK}" stroke-width="2" stroke-linecap="round"/>'
        f'<circle cx="{81+r_arm}" cy="210" r="6" fill="url(#skin)" stroke="{INK}" stroke-width="1.8"/>'
    )
    body += '</g>'
    return wrap_svg(body, 120, 370)

def curator_svg(blink=False):
    # Refined museum archivist facing slightly left (toward the visitor)
    eye = (
        f'<path d="M40 74 Q44 76 48 74 M54 74 Q58 76 62 74" fill="none" stroke="{INK}" stroke-width="1.8" stroke-linecap="round"/>'
        if blink else
        f'<ellipse cx="44" cy="74" rx="2.3" ry="3" fill="{INK}"/><ellipse cx="58" cy="74" rx="2.4" ry="3" fill="{INK}"/><circle cx="43.5" cy="72.6" r="0.9" fill="#fff"/><circle cx="57.5" cy="72.6" r="0.9" fill="#fff"/>'
    )
    hand_lift = -8 if blink else 0
    body = (
        # Legs & loafers
        f'<path d="M51 244 L49 348 M69 244 L71 348" stroke="#2c2d29" stroke-width="14" stroke-linecap="round"/>'
        f'<path d="M51 244 L49 348 M69 244 L71 348" stroke="{INK}" stroke-width="2" stroke-linecap="round"/>'
        f'<path d="M37 348 H57 V358 H34 Q31 351 37 348 Z M63 348 H84 Q88 358 76 358 H63 Z" fill="#231e1b" stroke="{INK}" stroke-width="2"/>'
        # Back arm holding leather archive folio
        f'<path d="M78 134 Q90 172 82 206" fill="none" stroke="#2b3830" stroke-width="13" stroke-linecap="round"/>'
        f'<path d="M78 134 Q90 172 82 206" fill="none" stroke="{INK}" stroke-width="2" stroke-linecap="round"/>'
        f'<rect x="74" y="186" width="18" height="32" rx="2" transform="rotate(10 83 202)" fill="#8c6844" stroke="{INK}" stroke-width="1.8"/>'
        # Coat & warm cream turtleneck
        f'<path d="M40 124 Q60 116 80 124 L89 250 Q60 257 31 250 Z" fill="url(#curCoat)" stroke="{INK}" stroke-width="2.4" stroke-linejoin="round"/>'
        f'<path d="M49 120 L58 144 L69 120 Z" fill="#efe6d2" stroke="{INK}" stroke-width="1.6"/>'
        f'<path d="M58 144 V249" stroke="{INK}" stroke-width="1.5" opacity="0.6"/>'
        f'<circle cx="63" cy="166" r="2.1" fill="#d9b46d"/><circle cx="63" cy="192" r="2.1" fill="#d9b46d"/>'
        # Neck & Head (facing left toward player)
        f'<rect x="53" y="102" width="14" height="20" rx="5" fill="url(#skin)" stroke="{INK}" stroke-width="2"/>'
        f'<path d="M37 66 Q37 38 59 38 Q81 38 81 68 Q81 94 69 104 Q55 111 43 101 Q37 90 37 66 Z" fill="url(#skin)" stroke="{INK}" stroke-width="2.2"/>'
        f'<path d="M79 72 Q85 72 84 80 Q83 87 78 86" fill="#ebc9a6" stroke="{INK}" stroke-width="1.8"/>'
        # Silver-grey bob/bun hair
        f'<path d="M37 62 Q33 40 50 30 Q69 22 83 37 Q90 50 83 74 Q77 52 62 48 Q46 46 37 62 Z" fill="url(#hairSilver)" stroke="{INK}" stroke-width="2.2" stroke-linejoin="round"/>'
        f'<circle cx="84" cy="46" r="10" fill="url(#hairSilver)" stroke="{INK}" stroke-width="2"/>'
        # Glasses + Eyes + Gentle smile
        f'<path d="M41 66 Q45 64 50 66 M55 66 Q60 64 64 66" fill="none" stroke="{INK}" stroke-width="1.5" stroke-linecap="round"/>'
        + eye +
        f'<circle cx="44" cy="74" r="7.5" fill="none" stroke="#b9934c" stroke-width="1.8"/>'
        f'<circle cx="59" cy="74" r="7.5" fill="none" stroke="#b9934c" stroke-width="1.8"/>'
        f'<path d="M51 74 H52 M66 73 L79 71" stroke="#b9934c" stroke-width="1.6"/>'
        f'<path d="M48 76 Q46 83 50 86" fill="none" stroke="{INK}" stroke-width="1.6" stroke-linecap="round"/>'
        f'<path d="M47 93 Q53 96 59 92" fill="none" stroke="{INK}" stroke-width="1.7" stroke-linecap="round"/>'
        # Front arm gesturing warmly
        f'<path d="M43 135 Q28 {166+hand_lift} 35 {196+hand_lift}" fill="none" stroke="url(#curCoat)" stroke-width="13" stroke-linecap="round"/>'
        f'<path d="M43 135 Q28 {166+hand_lift} 35 {196+hand_lift}" fill="none" stroke="{INK}" stroke-width="2" stroke-linecap="round"/>'
        f'<circle cx="35" cy="{199+hand_lift}" r="5.8" fill="url(#skin)" stroke="{INK}" stroke-width="1.8"/>'
    )
    return wrap_svg(body, 120, 370)

def portrait_traveler():
    body = (
        '<rect width="160" height="160" rx="18" fill="url(#travBg)"/>'
        '<circle cx="80" cy="80" r="68" fill="none" stroke="#8a7454" stroke-width="1.2" opacity="0.55"/>'
        '<g transform="translate(20 6) scale(1.0)">'
        '<path d="M24 154 Q30 118 60 116 Q90 118 96 154 Z" fill="url(#travCoat)" stroke="#241f1c" stroke-width="2.4"/>'
        '<path d="M35 118 Q60 132 85 118 Q87 134 60 136 Q33 134 35 118 Z" fill="url(#travScarf)" stroke="#241f1c" stroke-width="2"/>'
        '<rect x="51" y="96" width="18" height="24" rx="6" fill="url(#skin)" stroke="#241f1c" stroke-width="2"/>'
        '<path d="M33 62 Q33 28 60 28 Q87 28 87 62 Q87 95 60 105 Q33 95 33 62 Z" fill="url(#skin)" stroke="#241f1c" stroke-width="2.4"/>'
        '<path d="M30 66 Q26 36 45 22 Q64 12 83 26 Q94 39 89 65 Q82 46 65 44 Q46 43 35 61 Z" fill="url(#hairDark)" stroke="#241f1c" stroke-width="2.4"/>'
        '<path d="M44 59 Q50 56 56 59 M65 59 Q71 56 77 59" fill="none" stroke="#241f1c" stroke-width="2" stroke-linecap="round"/>'
        '<ellipse cx="50" cy="67" rx="3" ry="3.8" fill="#241f1c"/><ellipse cx="71" cy="67" rx="3" ry="3.8" fill="#241f1c"/>'
        '<circle cx="51.2" cy="65.4" r="1.1" fill="#fff"/><circle cx="72.2" cy="65.4" r="1.1" fill="#fff"/>'
        '<path d="M60 67 Q62 76 58 79" fill="none" stroke="#241f1c" stroke-width="1.8" stroke-linecap="round"/>'
        '<path d="M51 87 Q60 92 69 87" fill="none" stroke="#241f1c" stroke-width="2" stroke-linecap="round"/>'
        '<ellipse cx="42" cy="76" rx="5" ry="2.6" fill="#d98972" opacity="0.35"/>'
        '<ellipse cx="78" cy="76" rx="5" ry="2.6" fill="#d98972" opacity="0.35"/>'
        '</g>'
    )
    return wrap_svg(body, 160, 160)

def portrait_curator():
    body = (
        '<rect width="160" height="160" rx="18" fill="url(#curBg)"/>'
        '<circle cx="80" cy="80" r="68" fill="none" stroke="#536355" stroke-width="1.2" opacity="0.55"/>'
        '<g transform="translate(20 8)">'
        '<path d="M22 152 Q28 118 60 116 Q92 118 98 152 Z" fill="url(#curCoat)" stroke="#241f1c" stroke-width="2.4"/>'
        '<path d="M46 116 L60 138 L74 116 Z" fill="#efe6d2" stroke="#241f1c" stroke-width="1.8"/>'
        '<rect x="51" y="96" width="18" height="23" rx="6" fill="url(#skin)" stroke="#241f1c" stroke-width="2"/>'
        '<circle cx="87" cy="40" r="12" fill="url(#hairSilver)" stroke="#241f1c" stroke-width="2"/>'
        '<path d="M33 62 Q33 28 60 28 Q87 28 87 62 Q87 95 60 105 Q33 95 33 62 Z" fill="url(#skin)" stroke="#241f1c" stroke-width="2.4"/>'
        '<path d="M31 63 Q27 35 46 21 Q66 13 84 28 Q94 42 87 68 Q78 46 60 44 Q42 43 31 63 Z" fill="url(#hairSilver)" stroke="#241f1c" stroke-width="2.3"/>'
        '<path d="M43 58 Q49 55 55 58 M65 58 Q71 55 77 58" fill="none" stroke="#241f1c" stroke-width="1.8" stroke-linecap="round"/>'
        '<ellipse cx="49" cy="67" rx="2.8" ry="3.5" fill="#241f1c"/><ellipse cx="71" cy="67" rx="2.8" ry="3.5" fill="#241f1c"/>'
        '<circle cx="50" cy="65.6" r="1" fill="#fff"/><circle cx="72" cy="65.6" r="1" fill="#fff"/>'
        '<circle cx="49" cy="67" r="9.5" fill="none" stroke="#c29a4f" stroke-width="2"/>'
        '<circle cx="71" cy="67" r="9.5" fill="none" stroke="#c29a4f" stroke-width="2"/>'
        '<path d="M58.5 67 H61.5" stroke="#c29a4f" stroke-width="2"/>'
        '<path d="M60 67 Q62 76 58 79" fill="none" stroke="#241f1c" stroke-width="1.8" stroke-linecap="round"/>'
        '<path d="M51 88 Q60 93 69 87" fill="none" stroke="#241f1c" stroke-width="1.9" stroke-linecap="round"/>'
        '</g>'
    )
    return wrap_svg(body, 160, 160)

def portrait_narrator():
    # Sleek celestial astrolabe / museum emblem for the narrator / archive voice
    body = (
        '<rect width="160" height="160" rx="18" fill="url(#narBg)"/>'
        '<circle cx="80" cy="80" r="56" fill="none" stroke="#d9a566" stroke-width="1.5" opacity="0.8"/>'
        '<circle cx="80" cy="80" r="44" fill="none" stroke="#d9a566" stroke-width="1" stroke-dasharray="4 4" opacity="0.65"/>'
        '<path d="M80 20 V34 M80 126 V140 M20 80 H34 M126 80 H140" stroke="#e7c473" stroke-width="1.8" stroke-linecap="round"/>'
        '<path d="M80 42 L92 68 L118 80 L92 92 L80 118 L68 92 L42 80 L68 68 Z" fill="#d9a566" stroke="#f5ebd4" stroke-width="1.5" stroke-linejoin="round"/>'
        '<circle cx="80" cy="80" r="9" fill="#191612" stroke="#f5ebd4" stroke-width="1.8"/>'
    )
    return wrap_svg(body, 160, 160)

files = {
    'traveler.svg': traveler_svg(0, 0, False),
    'traveler-walk-1.svg': traveler_svg(1, -2, True),
    'traveler-walk-2.svg': traveler_svg(0, 1, True),
    'traveler-walk-3.svg': traveler_svg(-1, -2, True),
    'curator.svg': curator_svg(False),
    'curator-2.svg': curator_svg(True),
    'traveler-portrait.svg': portrait_traveler(),
    'curator-portrait.svg': portrait_curator(),
    'narrator-portrait.svg': portrait_narrator(),
}

for d in DIRS:
    for fname, content in files.items():
        (d / fname).write_text(content, encoding='utf-8')

(ROOT / 'public' / 'assets' / 'engine-art' / 'hall-6.svg').write_text(files['curator.svg'], encoding='utf-8')
print('Refined avatars + hall-6.svg written.')
