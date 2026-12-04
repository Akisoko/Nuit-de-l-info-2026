"""Upgrade all 7 museum room SVG backgrounds with atmospheric lighting, distinct architecture, and perspective depth."""
from pathlib import Path
import math, random, html

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'public' / 'assets' / 'engine-art'
R = random.Random(2046)

THEMES = {
    'hall': {
        'title': 'MUSÉE DES POSSIBLES',
        'sub': 'VESTIBULE  ·  2006 — 2046',
        'num': '00',
        'wallTop': '#2d2824',
        'wallBot': '#4a4138',
        'dado': '#352f29',
        'trim': '#c8a974',
        'floor1': '#3d342b',
        'floor2': '#2a231c',
        'glow': '#f5c77e',
        'sky': '#182238',
        'motif': 'rotunda',
    },
    'science': {
        'title': 'GALERIE I — COMPRENDRE',
        'sub': 'UNIVERS, PHYSIQUE & OBSERVATION',
        'num': '01',
        'wallTop': '#1d2738',
        'wallBot': '#2b394f',
        'dado': '#1b2433',
        'trim': '#8eb4d8',
        'floor1': '#293242',
        'floor2': '#1a202b',
        'glow': '#8fd3ff',
        'sky': '#0f172a',
        'motif': 'observatory',
    },
    'health': {
        'title': 'GALERIE II — SOIGNER',
        'sub': 'MÉDECINE, CELLULES & PROXIMITÉ',
        'num': '02',
        'wallTop': '#3b2422',
        'wallBot': '#543430',
        'dado': '#331f1d',
        'trim': '#e0a289',
        'floor1': '#442e2a',
        'floor2': '#2b1c19',
        'glow': '#ffb399',
        'sky': '#2a1918',
        'motif': 'apothecary',
    },
    'planet': {
        'title': 'GALERIE III — PRÉSERVER',
        'sub': 'CLIMAT, EAU & ÉNERGIES PARTAGÉES',
        'num': '03',
        'wallTop': '#1e332a',
        'wallBot': '#2d4b3e',
        'dado': '#1b2d25',
        'trim': '#98cfa9',
        'floor1': '#2b3e34',
        'floor2': '#1a2821',
        'glow': '#a6f0c6',
        'sky': '#16302b',
        'motif': 'greenhouse',
    },
    'people': {
        'title': 'GALERIE IV — COOPÉRER',
        'sub': 'SAVOIRS OUVERTS, SOLIDARITÉ & RÉPARATION',
        'num': '04',
        'wallTop': '#392d1f',
        'wallBot': '#54422c',
        'dado': '#31261a',
        'trim': '#e2be82',
        'floor1': '#453726',
        'floor2': '#2c2217',
        'glow': '#ffd58a',
        'sky': '#261e14',
        'motif': 'agora',
    },
    'atelier': {
        'title': 'L’ATELIER DES VISITEURS',
        'sub': 'TERMINAL DE MÉMOIRE & CAPSULE TEMPORELLE',
        'num': '05',
        'wallTop': '#27262d',
        'wallBot': '#3b3944',
        'dado': '#232229',
        'trim': '#d4b483',
        'floor1': '#36333a',
        'floor2': '#222026',
        'glow': '#f4c87a',
        'sky': '#1b1a24',
        'motif': 'workshop',
    },
    'ephemere': {
        'title': 'CABINET ÉPHÉMÈRE',
        'sub': 'HASARDS HEUREUX, CONCOURS LÉPINE & 20e NUIT DE L’INFO',
        'num': '06',
        'wallTop': '#2d2033',
        'wallBot': '#43304c',
        'dado': '#261b2b',
        'trim': '#e6b17a',
        'floor1': '#36283c',
        'floor2': '#211826',
        'glow': '#f8be7d',
        'sky': '#1a1122',
        'motif': 'curiosity',
    },
}

def render_room(rid, t):
    defs = f"""<defs>
      <linearGradient id="wallG" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0%" stop-color="{t['wallTop']}"/>
        <stop offset="100%" stop-color="{t['wallBot']}"/>
      </linearGradient>
      <linearGradient id="floorG" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0%" stop-color="{t['floor1']}"/>
        <stop offset="100%" stop-color="{t['floor2']}"/>
      </linearGradient>
      <linearGradient id="colG" x1="0" y1="0" x2="1" y2="0">
        <stop offset="0%" stop-color="#1b1917" stop-opacity="0.55"/>
        <stop offset="40%" stop-color="#fff8e8" stop-opacity="0.16"/>
        <stop offset="100%" stop-color="#141210" stop-opacity="0.65"/>
      </linearGradient>
      <radialGradient id="spotG" cx="50%" cy="0%" r="85%">
        <stop offset="0%" stop-color="{t['glow']}" stop-opacity="0.34"/>
        <stop offset="60%" stop-color="{t['glow']}" stop-opacity="0.08"/>
        <stop offset="100%" stop-color="{t['glow']}" stop-opacity="0"/>
      </radialGradient>
      <linearGradient id="skyG" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0%" stop-color="{t['sky']}"/>
        <stop offset="100%" stop-color="{t['wallTop']}"/>
      </linearGradient>
    </defs>"""

    ink = '#1a1714'
    trim = t['trim']
    b = [
        f'<rect width="1200" height="680" fill="url(#wallG)"/>',
        # Ceiling cornice
        f'<rect width="1200" height="70" fill="#141312" opacity="0.72"/>',
        f'<rect y="68" width="1200" height="6" fill="{trim}" opacity="0.55"/>',
        f'<rect y="74" width="1200" height="3" fill="{ink}" opacity="0.7"/>',
    ]

    # Motif architectural en arrière-plan selon la salle
    m = t['motif']
    if m == 'rotunda':
        b.append(f'<path d="M260 74 Q600 185 940 74 Z" fill="url(#skyG)" stroke="{trim}" stroke-width="1.5" opacity="0.8"/>')
        for sx, sy in [(380,96),(450,115),(540,94),(620,120),(710,98),(800,112),(500,104),(670,105)]:
            b.append(f'<circle cx="{sx}" cy="{sy}" r="1.6" fill="#ffe8b8" opacity="0.8"/>')
        # Subtle horizon circles behind arches
        b.append(f'<circle cx="600" cy="260" r="210" fill="none" stroke="{trim}" stroke-width="1" opacity="0.12"/>')
        b.append(f'<circle cx="600" cy="260" r="290" fill="none" stroke="{trim}" stroke-width="1" stroke-dasharray="6 8" opacity="0.12"/>')
    elif m == 'observatory':
        b.append(f'<path d="M180 74 H1020 L950 140 H250 Z" fill="url(#skyG)" opacity="0.7" stroke="{trim}" stroke-width="1"/>')
        for i in range(28):
            sx = 220 + (i * 73) % 760
            sy = 84 + (i * 29) % 48
            b.append(f'<circle cx="{sx}" cy="{sy}" r="{1 + (i % 2)*0.7}" fill="#cdeaff" opacity="0.7"/>')
        b.append(f'<circle cx="600" cy="240" r="190" fill="none" stroke="{trim}" stroke-width="1" stroke-dasharray="4 6" opacity="0.16"/>')
    elif m == 'apothecary':
        for x in [230, 500, 770]:
            b.append(f'<path d="M{x} 395 V170 Q{x+80} 105 {x+160} 170 V395" fill="none" stroke="{trim}" stroke-width="1.2" opacity="0.18"/>')
    elif m == 'greenhouse':
        b.append(f'<path d="M160 74 L240 155 H960 L1040 74 Z" fill="url(#skyG)" opacity="0.55" stroke="{trim}" stroke-width="1"/>')
        for gx in range(220, 1000, 95):
            b.append(f'<line x1="{gx}" y1="74" x2="{gx}" y2="155" stroke="{trim}" stroke-width="1" opacity="0.35"/>')
    elif m == 'agora':
        for bx in range(180, 1040, 140):
            b.append(f'<rect x="{bx}" y="130" width="90" height="250" rx="45" fill="none" stroke="{trim}" stroke-width="1" opacity="0.14"/>')
    elif m == 'workshop':
        for gx in range(160, 1040, 40):
            b.append(f'<line x1="{gx}" y1="90" x2="{gx}" y2="395" stroke="{trim}" stroke-width="0.6" opacity="0.08"/>')
        for gy in range(100, 395, 40):
            b.append(f'<line x1="160" y1="{gy}" x2="1040" y2="{gy}" stroke="{trim}" stroke-width="0.6" opacity="0.08"/>')
    elif m == 'curiosity':
        for sx, sy in [(210,125),(360,105),(600,115),(840,105),(990,125)]:
            b.append(f'<circle cx="{sx}" cy="{sy}" r="3" fill="{trim}" opacity="0.45"/><line x1="{sx}" y1="74" x2="{sx}" y2="{sy}" stroke="{trim}" stroke-width="0.8" opacity="0.35"/>')

    # Dado / Lambris raffiné
    b.append(f'<rect y="396" width="1200" height="114" fill="{t["dado"]}" stroke="{ink}" stroke-width="1.5"/>')
    b.append(f'<line x1="0" y1="396" x2="1200" y2="396" stroke="{trim}" stroke-width="2" opacity="0.65"/>')
    b.append(f'<line x1="0" y1="402" x2="1200" y2="402" stroke="{trim}" stroke-width="0.8" opacity="0.35"/>')
    for i in range(0, 1200, 120):
        b.append(f'<rect x="{i+10}" y="414" width="100" height="80" rx="4" fill="none" stroke="{trim}" stroke-width="0.8" opacity="0.22"/>')

    # Floor with perspective grid lines!
    b.append(f'<rect y="510" width="1200" height="170" fill="url(#floorG)"/>')
    b.append(f'<line x1="0" y1="510" x2="1200" y2="510" stroke="{trim}" stroke-width="1.5" opacity="0.4"/>')
    for y in [524, 546, 576, 616, 664]:
        b.append(f'<line x1="0" y1="{y}" x2="1200" y2="{y}" stroke="#000" stroke-width="1" opacity="0.32"/>')
    # Perspective receding lines toward center (600, 260)
    for fx in range(-200, 1450, 140):
        top_x = 600 + (fx - 600) * 0.62
        b.append(f'<line x1="{top_x:.1f}" y1="510" x2="{fx}" y2="680" stroke="#000" stroke-width="1" opacity="0.28"/>')
    # Floor reflection sheen
    b.append(f'<ellipse cx="600" cy="560" rx="520" ry="44" fill="{t["glow"]}" opacity="0.06"/>')

    # Spotlights from ceiling above exhibit positions
    spot_xs = [128, 353, 578, 803, 1100] if rid == 'hall' else [309, 579, 849] if rid != 'atelier' else [385, 600, 815]
    for sx in spot_xs:
        b.append(f'<polygon points="{sx-18},74 {sx+18},74 {sx+145},515 {sx-145},515" fill="url(#spotG)"/>')
        b.append(f'<rect x="{sx-16}" y="68" width="32" height="7" rx="3" fill="{trim}" opacity="0.8"/>')

    # Columns (matching original positions so nothing collides!)
    cols = [220, 445, 670, 895] if rid == 'hall' else [148, 1022]
    for cx in cols:
        b.append(f'<rect x="{cx}" y="88" width="28" height="416" fill="{t["wallBot"]}" stroke="{ink}" stroke-width="1.5"/>')
        b.append(f'<rect x="{cx}" y="88" width="28" height="416" fill="url(#colG)"/>')
        b.append(f'<rect x="{cx-6}" y="76" width="40" height="14" rx="2" fill="{trim}" opacity="0.72" stroke="{ink}" stroke-width="1"/>')
        b.append(f'<rect x="{cx-4}" y="492" width="36" height="18" rx="2" fill="{trim}" opacity="0.65" stroke="{ink}" stroke-width="1"/>')

    # Header Plaque & Footer Frame
    b.append(f'<text x="600" y="34" fill="#f5ebd4" font-size="20" font-weight="600" text-anchor="middle" font-family="Georgia,serif" letter-spacing="3">{html.escape(t["title"])}</text>')
    b.append(f'<text x="600" y="54" fill="{trim}" font-size="10.5" text-anchor="middle" font-family="monospace" letter-spacing="2" opacity="0.9">{html.escape(t["sub"])}</text>')
    b.append(f'<rect y="652" width="1200" height="28" fill="#0d0c0b" opacity="0.82"/>')
    b.append(f'<text x="24" y="670" fill="{trim}" font-size="10.5" font-family="monospace" letter-spacing="1.5" opacity="0.85">HORIZON 2046 // SALLE {t["num"]}</text>')
    b.append(f'<text x="1176" y="670" fill="#d9ceb6" font-size="10.5" text-anchor="end" font-family="monospace" letter-spacing="1.5" opacity="0.75">20e NUIT DE L’INFO</text>')

    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 680" width="1200" height="680">{defs}{"".join(b)}</svg>'

for rid, theme in THEMES.items():
    (OUT / f'{rid}.svg').write_text(render_room(rid, theme), encoding='utf-8')

print('Upgraded all 7 room SVG backgrounds!')
