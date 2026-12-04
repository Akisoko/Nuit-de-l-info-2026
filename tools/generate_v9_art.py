"""Generate additional hand-inked SVG assets for Horizon 2046 V9."""
from pathlib import Path
import math, random, html

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'public' / 'assets' / 'engine-art'
OUT.mkdir(exist_ok=True)

ink = '#302b26'
paper = '#e5dbc0'
red = '#833c32'
dark = '#4d4840'
gold = '#c99746'
sage = '#778366'
R = random.Random(2026)

def esc(s):
    return html.escape(str(s))

def path(d, f='none', s=ink, w=2, extra=''):
    return f'<path d="{d}" fill="{f}" stroke="{s}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round" {extra}/>'

def rect(x, y, w, h, f='none', s=ink, sw=2, extra=''):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{f}" stroke="{s}" stroke-width="{sw}" {extra}/>'

def ellipse(x, y, rx, ry, f='none', s=ink, w=2):
    return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{f}" stroke="{s}" stroke-width="{w}"/>'

def text(x, y, t, size=16, fill=ink, anchor='middle'):
    return f'<text x="{x}" y="{y}" fill="{fill}" font-size="{size}" text-anchor="{anchor}" font-family="Georgia,serif" letter-spacing="1">{esc(t)}</text>'

def group(body, x=0, y=0, scale=1):
    return f'<g transform="translate({x} {y}) scale({scale})">{body}</g>'

def svg(body, w=1200, h=680, vx=0, vy=0):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vx} {vy} {w} {h}" width="{w}" height="{h}">'
        '<defs>'
        '<pattern id="hatch" width="7" height="7" patternUnits="userSpaceOnUse"><path d="M-2 2L2 -2M0 7L7 0M5 9L9 5" stroke="#302b26" stroke-width=".65" opacity=".55"/></pattern>'
        '<pattern id="cross" width="6" height="6" patternUnits="userSpaceOnUse"><path d="M0 0L6 6M6 0L0 6" stroke="#302b26" stroke-width=".5" opacity=".45"/></pattern>'
        '<pattern id="paper" width="23" height="19" patternUnits="userSpaceOnUse"><path d="M1 4h3m8 9h2m5-9h2m-16 13h2" stroke="#665746" opacity=".18" stroke-width=".7"/></pattern>'
        '</defs>'
        f'{body}</svg>'
    )

def write(name, body, w=1200, h=680, vx=0, vy=0):
    (OUT / f'{name}.svg').write_text(svg(body, w, h, vx, vy), encoding='utf-8')

def scratch(x, y, w, h, n=100, op=.22):
    a = []
    for _ in range(n):
        xx = x + R.random() * w
        yy = y + R.random() * h
        ll = R.uniform(2, 17)
        a.append(path(f'M{xx:.1f} {yy:.1f}l{ll:.1f} {-ll*.32:.1f}', s=ink, w=R.choice([.5, .7, 1]), extra=f'opacity="{op}"'))
    return ''.join(a)

def column(x):
    return group(rect(0, 93, 29, 400, '#b0a58e') + rect(4, 100, 21, 385, 'url(#hatch)', 'none') + path('M-8 80H37V97H-8ZM-4 485H33V503H-4Z', '#d4c6a9') + path('M8 106V476M20 106V476', s=ink, w=1), x)

def wall(palette):
    bg, dado = palette
    b = rect(0, 0, 1200, 680, bg, 'none') + rect(0, 0, 1200, 680, 'url(#paper)', 'none')
    b += rect(0, 0, 1200, 66, '#403a33', 'none') + rect(0, 66, 1200, 16, '#a99b82') + rect(0, 83, 1200, 8, '#ded1b2')
    b += rect(0, 397, 1200, 113, dado) + rect(0, 397, 1200, 113, 'url(#hatch)', 'none') + path('M0 393H1200M0 399H1200M0 506H1200', s=ink, w=3)
    for i in range(0, 1200, 120):
        b += rect(i + 7, 411, 106, 81, 'none', ink, 1) + rect(i + 11, 416, 98, 71, 'none', ink, .8)
    b += rect(0, 510, 1200, 170, '#b6a98e') + rect(0, 510, 1200, 170, 'url(#paper)', 'none')
    for y in [520, 549, 583, 624, 672]:
        b += path(f'M0 {y}H1200', s=ink, w=1.1)
    for row, (y1, y2) in enumerate(zip([520, 549, 583, 624], [549, 583, 624, 672])):
        for x in range(-60 if row % 2 else 0, 1200, 155):
            b += path(f'M{x} {y1}v{y2-y1}', s=ink, w=.8)
    b += scratch(0, 90, 1200, 300, 380, .13) + scratch(0, 520, 1200, 155, 190, .28)
    b += rect(0, 646, 1200, 34, '#302b26', 'none') + path('M0 646H1200', s='#d7c8a9', w=1)
    return b

def arch(x, y, w, h, label, accent='#8e8067'):
    d = f'M0 {h}V{w*.46} Q0 0 {w/2} 0 Q{w} 0 {w} {w*.46}V{h}Z'
    b = path(d, '#a99b81', ink, 3)
    b += path(f'M8 {h}V{w*.48} Q8 10 {w/2} 10 Q{w-8} 10 {w-8} {w*.48}V{h}Z', '#3b3630', ink, 2)
    b += path(f'M18 {h}V{w*.5}Q18 22 {w/2} 22Q{w-18} 22 {w-18} {w*.5}V{h}Z', '#24221f')
    for i in range(3):
        b += path(f'M{20+i*6} {h-4}V{w*.52}', s='#746653', w=1)
    b += rect(-4, h - 9, w + 8, 12, accent) + rect(-2, -34, w + 4, 24, '#d7c6a6') + text(w / 2, -18, label, 11 if len(label) > 11 else 13)
    return group(b, x, y)

def frame(x, y, w, h, body):
    a = rect(0, 0, w, h, '#7c6d55', ink, 3) + rect(5, 5, w - 10, h - 10, '#bca98a', ink, 1) + rect(12, 12, w - 24, h - 24, '#e1d3b6', ink, 2) + rect(16, 16, w - 32, h - 32, 'url(#paper)', 'none')
    a += body + path(f'M2 2L12 12M{w-2} 2l-10 10M2 {h-2}l10 -10M{w-2} {h-2}l-10 -10', s=ink, w=1)
    return group(a, x, y)

# 1. Traveler walking frames (3 frames)
def traveler_frame(stride=0, bob=0):
    coat = '#873f34'
    hair = '#322d28'
    skin = '#e6d4b0'
    b = f'<g transform="translate(0 {bob})">'
    b += path('M39 143Q21 160 19 218L13 280L83 280L82 219Q80 166 63 143Z', coat, ink, 3)
    b += path('M39 143L47 188L64 143M47 188V274M24 173L31 238L14 263M73 174L66 236L86 253', s=ink, w=2)
    b += path('M40 143L47 155L57 146V128H40Z', skin, ink, 2)
    b += path('M24 73Q19 37 48 28Q76 23 85 51L85 87L96 101L85 105L83 123Q67 145 47 133Q28 121 24 96Z', skin, ink, 2.5)
    b += path('M22 86Q5 51 28 31Q56 7 82 32Q97 44 85 71L79 52L67 69L60 46L49 68L38 53L32 92Z', hair, ink, 3)
    b += path('M67 83Q75 79 82 84M71 88L78 88M77 115Q83 117 86 113M27 89Q12 82 19 98L29 102', s=ink, w=2)
    b += ellipse(77, 88, 2, 3, ink, 'none')
    b += path('M33 157L74 215L62 231L22 177Z', '#b7a481', ink, 2) + rect(52, 222, 39, 40, '#8e7757') + rect(58, 226, 27, 29, 'url(#hatch)', 'none')
    # Arms swing with stride
    la = -stride * 10
    ra = stride * 10
    b += path(f'M19 219L{13+la} 251Q{9+la} 263 {18+la} 267Q{27+la} 262 {29+la} 250L32 222', skin, ink, 2)
    b += path(f'M67 219L{80+ra} 250Q{88+ra} 264 {94+ra} 253L82 218', skin, ink, 2)
    # Legs swing with stride
    l1 = stride * 14
    l2 = -stride * 14
    b += path(f'M17 278L{20+l1} 332L{12+l1} 356H{40+l1}L47 284L{56+l2} 332L{53+l2} 356H{84+l2}L77 275Z', dark, ink, 2.6)
    b += path(f'M{12+l1} 356H{40+l1}V365H{7+l1}Q{0+l1} 360 {12+l1} 356M{53+l2} 356H{84+l2}L{91+l2} 364H{51+l2}Z', ink, ink, 2)
    b += scratch(22, 158, 51, 116, 45, .3)
    b += '</g>'
    return b

write('traveler-walk-1', traveler_frame(1, -2), 100, 370)
write('traveler-walk-2', traveler_frame(0, 1), 100, 370)
write('traveler-walk-3', traveler_frame(-1, -2), 100, 370)

# 2. Curator subtle animation frame (blinking / gesture)
def curator_blink():
    coat = '#5b5b4b'
    hair = '#d5ccba'
    skin = '#e6d4b0'
    b = path('M39 143Q21 160 19 218L13 280L83 280L82 219Q80 166 63 143Z', coat, ink, 3)
    b += path('M39 143L47 188L64 143M47 188V274M24 173L31 238L14 263M73 174L66 236L86 253', s=ink, w=2)
    b += path('M40 143L47 155L57 146V128H40Z', skin, ink, 2)
    b += path('M24 73Q19 37 48 28Q76 23 85 51L85 87L96 101L85 105L83 123Q67 145 47 133Q28 121 24 96Z', skin, ink, 2.5)
    b += path('M22 86Q5 51 28 31Q56 7 82 32Q97 44 85 71L79 52L67 69L60 46L49 68L38 53L32 92Z', hair, ink, 3)
    b += path('M67 83Q75 79 82 84M73 88H81M77 115Q83 117 86 113M27 89Q12 82 19 98L29 102', s=ink, w=2)
    b += ellipse(75, 88, 13, 9, 'none', ink, 1.5) + path('M62 88L37 85M88 89L93 91', s=ink, w=1.5)
    b += path('M13 278L19 333L12 356H42L47 284L56 333L53 356H85L79 275Z', dark, ink, 2.6)
    b += path('M12 356H42V365H7Q0 360 12 356M53 356H85L92 364H51Z', ink, ink, 2)
    b += path('M19 219L13 251Q9 263 18 267Q27 262 29 250L32 222M67 219L81 244Q92 248 96 236L82 218', skin, ink, 2)
    b += scratch(22, 158, 51, 116, 45, .3)
    return b

write('curator-2', curator_blink(), 100, 370)

# 3. Inventory / Puzzle items
# Fragment icon
frag = (
    path('M50 8L82 36L68 88L32 88L18 36Z', '#dfc896', ink, 2.5)
    + path('M50 8L50 88M18 36L82 36M32 88L50 36L68 88', s=red, w=1.6)
    + ellipse(50, 44, 10, 10, '#f6ebd2', ink, 1.8)
)
write('fragment-icon', frag, 100, 100)

# Lens prop/icon
lens = (
    rect(12, 68, 76, 20, '#7d7059', ink, 2)
    + path('M32 68L42 48H58L68 68Z', '#a99b81', ink, 2)
    + ellipse(50, 34, 24, 24, '#cbb992', ink, 3)
    + ellipse(50, 34, 17, 17, '#a8c2ba', ink, 2)
    + path('M39 27L48 19M41 37L55 24', s='#f4efe1', w=2.2)
)
write('item-lens', lens, 100, 100)

# Kinetic/solar cell prop/icon
cell = (
    rect(22, 16, 56, 72, '#4d5d56', ink, 2.8)
    + rect(38, 8, 24, 9, '#b59c6b', ink, 2)
    + rect(29, 25, 42, 46, '#2e3835', ink, 1.5)
    + path('M54 31L42 49H52L46 65L60 45H50Z', '#e7c473', ink, 1.6)
    + rect(28, 75, 44, 7, '#a99b81', ink, 1.2)
)
write('item-cell', cell, 100, 100)

# Combined projector icon
proj = (
    rect(16, 36, 54, 40, '#8d7a5e', ink, 2.6)
    + path('M70 44L90 32V80L70 68Z', '#b59c6b', ink, 2.2)
    + ellipse(35, 56, 11, 11, '#a8c2ba', ink, 2)
    + ellipse(56, 56, 6, 6, '#e7c473', ink, 1.6)
    + path('M22 76L14 90M64 76L72 90M43 76V90', s=ink, w=3)
)
write('item-projector', proj, 100, 100)

# 4. Obscure AI terminal illustration (for intro dialogue)
ai_art = (
    rect(0, 0, 260, 160, '#22201c', ink, 2)
    + rect(14, 14, 232, 132, '#2d332c', '#9eb595', 2)
    + rect(24, 24, 212, 82, '#171c17', '#6a8262', 1.5)
    + text(130, 52, 'OBSCURE-IA // 2026', 13, '#b8d7a8')
    + text(130, 74, '> prompt: ????????', 12, '#e2b578')
    + text(130, 94, 'SAUT TEMPOREL -> 2046', 11, '#d97a63')
    + rect(30, 116, 200, 18, '#3f453c', '#889483', 1)
    + text(130, 129, '[ INITIALISATION MÉMOIRE ]', 9, '#d8d5c3')
)
write('ai-terminal', ai_art, 260, 160)

# 5. Central door in Atelier -> Galerie Éphémère
door_ephemere = arch(6, 40, 88, 262, 'ÉPHÉMÈRE', '#8b5c49')
write('atelier-door-ephemere', door_ephemere, 100, 308)

# 6. Ephemere 7th room background & layers
ep_bg = wall(('#d3c5ad', '#8f7d6a'))
ep_bg += text(600, 42, 'CABINET DES HASARDS & CONCOURS LÉPINE', 20, '#e2d3b5')
for x in [148, 1022]:
    ep_bg += column(x)
ep_bg += path('M0 0H1200V680H0Z', s=ink, w=10) + text(22, 666, 'HORIZON  /  06', 11, '#ded0b2', 'start') + text(1178, 666, 'EXPOSITION ÉPHÉMÈRE 2006–2046', 11, '#ded0b2', 'end')
write('ephemere', ep_bg, 1200, 680)

# Ephemere layer 1: Return door to Atelier
write('ephemere-1', arch(6, 40, 111, 270, 'Atelier'), 123, 316)

# Ephemere layer 2: Hasards Heureux (Penicilline / Post-it / Velcro)
haz_body = (
    ellipse(100, 72, 46, 46, '#b7b09a', ink, 2)
    + ellipse(86, 62, 12, 8, '#d8c9a8', ink, 1.5)
    + ellipse(114, 78, 10, 14, '#8b9d77', ink, 1.5)
    + rect(36, 124, 54, 42, '#e8cf7a', ink, 2)
    + path('M72 166L90 148H72Z', '#cbb15f', ink, 1.5)
    + path('M114 148Q136 122 158 148Q136 164 114 148Z', '#a96352', ink, 2)
)
ep2 = (
    path('M119 85V132M96 132H142', s=ink, w=2) + path('M92 132Q119 104 146 132Z', '#8c795e')
    + frame(16, 98, 206, 214, group(haz_body, 3, 14, 1))
    + rect(31, 326, 176, 42, '#e6d9bb', ink, 1)
    + text(119, 343, '1928–2026', 14, red) + text(119, 359, 'HASARDS HEUREUX', 10)
    + rect(10, 386, 218, 14, '#74654f') + rect(26, 400, 186, 25, '#a4977c') + rect(26, 400, 186, 25, 'url(#hatch)', 'none')
)
write('ephemere-2', ep2, 238, 432)

# Ephemere layer 3: Concours Lépine (gears, lightbulb, kinetic shoe)
lep_body = (
    ellipse(100, 66, 34, 34, '#e7c473', ink, 2.2)
    + rect(86, 98, 28, 18, '#7c6d55', ink, 2)
    + path('M100 18V28M56 66H66M134 66H144M68 34L75 41M132 34L125 41', s=red, w=2.5)
    + path('M46 154H136Q152 154 152 136L122 128L96 116L62 136Z', '#873f34', ink, 2.2)
    + ellipse(68, 154, 10, 10, '#bca98a', ink, 1.8) + ellipse(126, 154, 10, 10, '#bca98a', ink, 1.8)
)
ep3 = (
    path('M119 85V132M96 132H142', s=ink, w=2) + path('M92 132Q119 104 146 132Z', '#8c795e')
    + frame(16, 98, 206, 214, group(lep_body, 3, 14, 1))
    + rect(31, 326, 176, 42, '#e6d9bb', ink, 1)
    + text(119, 343, '1901–2034', 14, red) + text(119, 359, 'CONCOURS LÉPINE', 10)
    + rect(10, 386, 218, 14, '#74654f') + rect(26, 400, 186, 25, '#a4977c') + rect(26, 400, 186, 25, 'url(#hatch)', 'none')
)
write('ephemere-3', ep3, 238, 432)

# Ephemere layer 4: 20e Nuit de l'Info (Moon + Laptop + 20)
ndi_body = (
    ellipse(134, 58, 30, 30, '#e7c473', ink, 2)
    + ellipse(144, 52, 22, 22, '#e1d3b6', 'none', 0)
    + path('M42 124H152L166 156H28Z', '#4d4840', ink, 2.2)
    + rect(48, 72, 98, 52, '#2d332c', ink, 2)
    + text(97, 104, '20e ÉDITION', 12, '#e7c473')
)
ep4 = (
    path('M119 85V132M96 132H142', s=ink, w=2) + path('M92 132Q119 104 146 132Z', '#8c795e')
    + frame(16, 98, 206, 214, group(ndi_body, 3, 14, 1))
    + rect(31, 326, 176, 42, '#e6d9bb', ink, 1)
    + text(119, 343, '2006–2026', 14, red) + text(119, 359, 'NUIT DE L’INFO', 10)
    + rect(10, 386, 218, 14, '#74654f') + rect(26, 400, 186, 25, '#a4977c') + rect(26, 400, 186, 25, 'url(#hatch)', 'none')
)
write('ephemere-4', ep4, 238, 432)

# Ephemere layer 5: Prototype 2046 pedestal (unlit vs illuminated)
def proto_case(lit=False):
    glow = '#e7c473' if lit else '#8e8272'
    inner = '#c8ded3' if lit else '#928c7f'
    b = rect(20, 40, 110, 140, inner, ink, 2.5)
    if lit:
        b += path('M75 56L95 96L75 136L55 96Z', glow, ink, 2) + ellipse(75, 96, 36, 36, 'none', red, 1.6)
        b += path('M32 70L118 120M118 70L32 120', s=glow, w=1.5)
    else:
        b += text(75, 112, '?', 44, ink)
    b += rect(10, 180, 130, 16, '#74654f', ink, 2)
    b += rect(22, 196, 106, 56, '#a4977c', ink, 2) + rect(26, 200, 98, 48, 'url(#hatch)', 'none')
    b += rect(34, 210, 82, 24, paper, ink, 1) + text(75, 226, '2046' if lit else 'SCELLÉ', 11, red if lit else ink)
    return b

write('ephemere-proto-off', proto_case(False), 150, 260)
write('ephemere-proto-on', proto_case(True), 150, 260)

# Ephemere layer 6: Right arch back to Hall
write('ephemere-5', arch(6, 40, 111, 270, 'Vestibule'), 123, 316)

print('Generated V9 SVG assets successfully.')
