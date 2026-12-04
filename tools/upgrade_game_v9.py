"""Upgrade data/game-v7.json with Horizon 2046 V9 story, puzzles, 7th room, animations, walkMesh, and V8 features."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GAME_PATH = ROOT / 'data' / 'game-v7.json'
p = json.loads(GAME_PATH.read_text(encoding='utf-8'))

def upsert(arr, item):
    idx = next((i for i, x in enumerate(arr) if x['id'] == item['id']), None)
    if idx is None:
        arr.append(item)
    else:
        arr[idx] = item

# 1. Assets
new_assets = [
    {'id': 'ai-terminal', 'name': 'Terminal Obscure IA 2026', 'kind': 'image', 'src': 'assets/engine-art/ai-terminal.svg'},
    {'id': 'traveler-walk-1', 'name': 'Voyageur marche 1', 'kind': 'image', 'src': 'assets/engine-art/traveler-walk-1.svg'},
    {'id': 'traveler-walk-2', 'name': 'Voyageur marche 2', 'kind': 'image', 'src': 'assets/engine-art/traveler-walk-2.svg'},
    {'id': 'traveler-walk-3', 'name': 'Voyageur marche 3', 'kind': 'image', 'src': 'assets/engine-art/traveler-walk-3.svg'},
    {'id': 'curator-2', 'name': 'Archiviste clignement', 'kind': 'image', 'src': 'assets/engine-art/curator-2.svg'},
    {'id': 'fragment-icon', 'name': 'Icône fragment de mémoire', 'kind': 'image', 'src': 'assets/engine-art/fragment-icon.svg'},
    {'id': 'item-lens-art', 'name': 'Lentille de prisme', 'kind': 'image', 'src': 'assets/engine-art/item-lens.svg'},
    {'id': 'item-cell-art', 'name': 'Cellule solaire 2046', 'kind': 'image', 'src': 'assets/engine-art/item-cell.svg'},
    {'id': 'item-projector-art', 'name': 'Projecteur d’archives 2046', 'kind': 'image', 'src': 'assets/engine-art/item-projector.svg'},
    {'id': 'atelier-door-ephemere', 'name': 'Atelier — Galerie Éphémère', 'kind': 'image', 'src': 'assets/engine-art/atelier-door-ephemere.svg'},
    {'id': 'ephemere-base', 'name': 'Cabinet Éphémère — fond', 'kind': 'image', 'src': 'assets/engine-art/ephemere.svg'},
    {'id': 'art-ephemere-1', 'name': 'Cabinet Éphémère — Atelier', 'kind': 'image', 'src': 'assets/engine-art/ephemere-1.svg'},
    {'id': 'art-ephemere-2', 'name': 'Cabinet Éphémère — Hasards heureux', 'kind': 'image', 'src': 'assets/engine-art/ephemere-2.svg'},
    {'id': 'art-ephemere-3', 'name': 'Cabinet Éphémère — Concours Lépine', 'kind': 'image', 'src': 'assets/engine-art/ephemere-3.svg'},
    {'id': 'art-ephemere-4', 'name': 'Cabinet Éphémère — 20e Nuit de l’Info', 'kind': 'image', 'src': 'assets/engine-art/ephemere-4.svg'},
    {'id': 'art-ephemere-5', 'name': 'Cabinet Éphémère — Vestibule', 'kind': 'image', 'src': 'assets/engine-art/ephemere-5.svg'},
    {'id': 'art-ephemere-proto-off', 'name': 'Cabinet Éphémère — Prototype scellé', 'kind': 'image', 'src': 'assets/engine-art/ephemere-proto-off.svg'},
    {'id': 'art-ephemere-proto-on', 'name': 'Cabinet Éphémère — Prototype activé', 'kind': 'image', 'src': 'assets/engine-art/ephemere-proto-on.svg'},
]
for a in new_assets:
    upsert(p['assets'], a)

# 2. Actors (animated walk & idle)
for act in p['actors']:
    if act['id'] == 'traveler':
        act['frames'] = ['traveler-walk-1', 'traveler-walk-2', 'traveler-walk-3', 'traveler-walk-2']
        act['fps'] = 8
    elif act['id'] == 'curator':
        act['frames'] = ['curator', 'curator', 'curator', 'curator-2']
        act['fps'] = 3

# 3. Items & Combos
for it in p['items']:
    if it['id'].startswith('fragment-'):
        it['icon'] = 'fragment-icon'

new_items = [
    {'id': 'item-lens', 'name': 'Lentille de prisme', 'description': 'Une lentille optique trouvée dans la salle Comprendre. À combiner avec une source d’énergie.', 'icon': 'item-lens-art', 'stack': False},
    {'id': 'item-cell', 'name': 'Cellule solaire 2046', 'description': 'Une cellule photovoltaïque miniaturisée de 2046 trouvée dans la salle Préserver.', 'icon': 'item-cell-art', 'stack': False},
    {'id': 'item-projector', 'name': 'Projecteur d’archives', 'description': 'Lentille + cellule solaire : prêt à révéler les secrets du Prototype scellé dans le Cabinet Éphémère.', 'icon': 'item-projector-art', 'stack': False},
]
for it in new_items:
    upsert(p['items'], it)

upsert(p['combos'], {
    'id': 'combo-projector',
    'name': 'Assembler le projecteur 2046',
    'a': 'item-lens',
    'b': 'item-cell',
    'event': 'craft-projector',
})

# 4. Variables
upsert(p['variables'], {'id': 'prompt_ia', 'name': 'Prompt saisi dans l’IA', 'value': ''})
upsert(p['variables'], {'id': 'proto_lit', 'name': 'Prototype 2046 activé', 'value': False})

# 5. Scenes enhancements (fadeUntil, walkMesh, collectibles, central door, 7th scene)
fade_map = {
    'read-ips': 'restore-ips',
    'read-higgs': 'restore-higgs',
    'read-paris': 'restore-paris',
    'read-ligo': 'restore-ligo',
    'read-mrna': 'restore-mrna',
    'read-malaria': 'restore-malaria',
    'read-webb': 'restore-webb',
    'read-water': 'restore-water',
    'read-library': 'restore-library',
    'read-microgrid': 'restore-microgrid',
    'read-care': 'restore-care',
    'read-repair': 'restore-repair',
}

base_outer = [{'x': 45, 'y': 524}, {'x': 1155, 'y': 524}, {'x': 1155, 'y': 640}, {'x': 45, 'y': 640}]

for sc in p['scenes']:
    sc['spawnY'] = sc.get('spawnY', sc.get('ground', 585))
    sc['depthScale'] = 0.82
    sc['depthY'] = 515
    for l in sc['layers']:
        if l.get('event') in fade_map:
            l['fadeUntil'] = fade_map[l['event']]
    if sc['id'] == 'hall':
        sc['onEnter'] = ''
        sc['walkMesh'] = {
            'outer': base_outer,
            'holes': [[{'x': 920, 'y': 524}, {'x': 1012, 'y': 524}, {'x': 1012, 'y': 566}, {'x': 920, 'y': 566}]],
            'spacing': 24,
        }
        for l in sc['layers']:
            if l['id'] == 'zone-6':
                l['walkX'] = 885
                l['walkY'] = 585
                l['frames'] = ['curator', 'curator', 'curator', 'curator-2']
                l['fps'] = 3
        if not any(sp['id'] == 'spot-banner-20' for sp in sc['spots']):
            sc['spots'].append({
                'id': 'spot-banner-20',
                'name': 'Fronton 2006–2046',
                'x': 410, 'y': 6, 'w': 380, 'h': 58,
                'event': 'look-banner-20', 'look': 'look-banner-20',
                'conditions': [], 'use': [], 'walk': False, 'walkX': 600,
            })
    elif sc['id'] == 'science':
        sc['walkMesh'] = {'outer': base_outer, 'holes': [], 'spacing': 24}
        upsert(sc['layers'], {
            'id': 'prop-lens', 'name': 'Lentille de prisme',
            'asset': 'item-lens-art', 'actor': '', 'frames': [], 'fps': 6,
            'x': 998, 'y': 440, 'w': 52, 'h': 64, 'z': 4, 'opacity': 1,
            'event': 'pick-lens', 'look': 'look-lens', 'use': [],
            'walk': True, 'walkX': 985, 'walkY': 585, 'conditions': [],
        })
    elif sc['id'] == 'health':
        sc['walkMesh'] = {'outer': base_outer, 'holes': [], 'spacing': 24}
    elif sc['id'] == 'planet':
        sc['walkMesh'] = {'outer': base_outer, 'holes': [], 'spacing': 24}
        upsert(sc['layers'], {
            'id': 'prop-cell', 'name': 'Cellule solaire 2046',
            'asset': 'item-cell-art', 'actor': '', 'frames': [], 'fps': 6,
            'x': 998, 'y': 440, 'w': 52, 'h': 64, 'z': 4, 'opacity': 1,
            'event': 'pick-cell', 'look': 'look-cell', 'use': [],
            'walk': True, 'walkX': 985, 'walkY': 585, 'conditions': [],
        })
    elif sc['id'] == 'people':
        sc['walkMesh'] = {'outer': base_outer, 'holes': [], 'spacing': 24}
    elif sc['id'] == 'atelier':
        sc['walkMesh'] = {
            'outer': base_outer,
            'holes': [
                [{'x': 245, 'y': 524}, {'x': 525, 'y': 524}, {'x': 525, 'y': 556}, {'x': 245, 'y': 556}],
                [{'x': 675, 'y': 524}, {'x': 955, 'y': 524}, {'x': 955, 'y': 556}, {'x': 675, 'y': 556}],
            ],
            'spacing': 24,
        }
        upsert(sc['layers'], {
            'id': 'zone-ephemere', 'name': 'Cabinet Éphémère',
            'asset': 'atelier-door-ephemere', 'actor': '', 'frames': [], 'fps': 6,
            'x': 550, 'y': 198, 'w': 100, 'h': 308, 'z': 2, 'opacity': 1,
            'event': 'go-ephemere', 'look': '', 'use': [],
            'walk': True, 'walkX': 600, 'walkY': 585, 'conditions': [],
        })

ephemere_scene = {
    'id': 'ephemere',
    'name': 'Cabinet des Hasards & Concours Lépine',
    'background': 'ephemere-base',
    'music': '',
    'description': 'Une exposition éphémère dédiée aux inventions insolites, aux hasards heureux et aux Nuitudiants de la 20ème édition.',
    'spawnX': 210,
    'spawnY': 585,
    'ground': 585,
    'depthScale': 0.82,
    'depthY': 515,
    'actorHeight': 245,
    'walkMin': 50,
    'walkMax': 1150,
    'onEnter': '',
    'walkMesh': {
        'outer': base_outer,
        'holes': [[{'x': 900, 'y': 524}, {'x': 1035, 'y': 524}, {'x': 1035, 'y': 558}, {'x': 900, 'y': 558}]],
        'spacing': 24,
    },
    'layers': [
        {
            'id': 'zone-1', 'name': 'Atelier', 'asset': 'art-ephemere-1', 'actor': '', 'frames': [], 'fps': 6,
            'x': 19, 'y': 187, 'w': 123, 'h': 316, 'z': 2, 'opacity': 1,
            'event': 'go-atelier', 'look': '', 'use': [], 'walk': True, 'walkX': 80, 'walkY': 585, 'conditions': [],
        },
        {
            'id': 'zone-2', 'name': 'Les hasards heureux', 'asset': 'art-ephemere-2', 'actor': '', 'frames': [], 'fps': 6,
            'x': 150, 'y': 80, 'w': 238, 'h': 432, 'z': 2, 'opacity': 1,
            'event': 'read-hazards', 'look': 'read-hazards', 'use': [], 'walk': True, 'walkX': 269, 'walkY': 585, 'conditions': [],
        },
        {
            'id': 'zone-3', 'name': 'Esprit Concours Lépine', 'asset': 'art-ephemere-3', 'actor': '', 'frames': [], 'fps': 6,
            'x': 396, 'y': 80, 'w': 238, 'h': 432, 'z': 2, 'opacity': 1,
            'event': 'read-lepine', 'look': 'read-lepine', 'use': [], 'walk': True, 'walkX': 515, 'walkY': 585, 'conditions': [],
        },
        {
            'id': 'zone-4', 'name': '20e Nuit de l’Info', 'asset': 'art-ephemere-4', 'actor': '', 'frames': [], 'fps': 6,
            'x': 642, 'y': 80, 'w': 238, 'h': 432, 'z': 2, 'opacity': 1,
            'event': 'read-ndi20', 'look': 'read-ndi20', 'use': [], 'walk': True, 'walkX': 761, 'walkY': 585, 'conditions': [],
        },
        {
            'id': 'zone-proto-off', 'name': 'Prototype 2046 (scellé)', 'asset': 'art-ephemere-proto-off', 'actor': '', 'frames': [], 'fps': 6,
            'x': 892, 'y': 248, 'w': 150, 'h': 260, 'z': 3, 'opacity': 1,
            'event': 'inspect-proto-off', 'look': 'inspect-proto-off',
            'use': [{'item': 'item-projector', 'event': 'unlock-proto'}],
            'walk': True, 'walkX': 965, 'walkY': 590,
            'conditions': [{'kind': 'var', 'target': 'proto_lit', 'op': 'eq', 'value': False}],
        },
        {
            'id': 'zone-proto-on', 'name': 'Vision 2046 (activée)', 'asset': 'art-ephemere-proto-on', 'actor': '', 'frames': [], 'fps': 6,
            'x': 892, 'y': 248, 'w': 150, 'h': 260, 'z': 3, 'opacity': 1,
            'event': 'inspect-proto-on', 'look': 'inspect-proto-on', 'use': [],
            'walk': True, 'walkX': 965, 'walkY': 590,
            'conditions': [{'kind': 'var', 'target': 'proto_lit', 'op': 'eq', 'value': True}],
        },
        {
            'id': 'zone-5', 'name': 'Vestibule', 'asset': 'art-ephemere-5', 'actor': '', 'frames': [], 'fps': 6,
            'x': 1058, 'y': 187, 'w': 123, 'h': 316, 'z': 2, 'opacity': 1,
            'event': 'go-hall', 'look': '', 'use': [], 'walk': True, 'walkX': 1120, 'walkY': 585, 'conditions': [],
        },
    ],
    'spots': [],
}
upsert(p['scenes'], ephemere_scene)

# 6. Timelines
upsert(p['timelines'], {
    'id': 'intro-fade',
    'name': 'Distorsion temporelle (vestibule)',
    'scene': 'hall',
    'duration': 1500,
    'tracks': [
        {'id': 'fade-1', 'target': 'zone-1', 'property': 'opacity', 'keys': [{'t': 0, 'value': 0, 'ease': 'linear'}, {'t': 1500, 'value': 1, 'ease': 'smooth'}]},
        {'id': 'fade-2', 'target': 'zone-2', 'property': 'opacity', 'keys': [{'t': 0, 'value': 0, 'ease': 'linear'}, {'t': 1500, 'value': 1, 'ease': 'smooth'}]},
        {'id': 'fade-3', 'target': 'zone-3', 'property': 'opacity', 'keys': [{'t': 0, 'value': 0, 'ease': 'linear'}, {'t': 1500, 'value': 1, 'ease': 'smooth'}]},
        {'id': 'fade-4', 'target': 'zone-4', 'property': 'opacity', 'keys': [{'t': 0, 'value': 0, 'ease': 'linear'}, {'t': 1500, 'value': 1, 'ease': 'smooth'}]},
    ],
})

# 7. Scripts (Curator progress script)
upsert(p['scripts'], {
    'id': 'curator-progress',
    'name': 'Progression avec l’archiviste',
    'start': 'check-12',
    'nodes': [
        {
            'id': 'check-12', 'name': '12 fragments ?', 'type': 'branch', 'x': 30, 'y': 120,
            'next': 'all-done', 'otherwise': 'check-0',
            'conditions': [{'kind': 'var', 'target': 'fragments', 'op': 'gte', 'value': 12}], 'steps': [],
        },
        {
            'id': 'check-0', 'name': '0 fragment ?', 'type': 'branch', 'x': 260, 'y': 220,
            'next': 'intro-talk', 'otherwise': 'mid-talk',
            'conditions': [{'kind': 'var', 'target': 'fragments', 'op': 'eq', 'value': 0}], 'steps': [],
        },
        {
            'id': 'all-done', 'name': 'Dialogue final archiviste', 'type': 'action', 'x': 300, 'y': 30,
            'next': '', 'otherwise': '', 'conditions': [],
            'steps': [{'op': 'dialogue', 'target': 'curator-all-done'}],
        },
        {
            'id': 'intro-talk', 'name': 'Dialogue initial archiviste', 'type': 'action', 'x': 520, 'y': 170,
            'next': '', 'otherwise': '', 'conditions': [],
            'steps': [{'op': 'dialogue', 'target': 'curator-talk'}],
        },
        {
            'id': 'mid-talk', 'name': 'Dialogue progression', 'type': 'action', 'x': 520, 'y': 300,
            'next': '', 'otherwise': '', 'conditions': [],
            'steps': [{'op': 'dialogue', 'target': 'curator-mid'}],
        },
    ],
})

# 8. Interfaces (Enable HUD fragments!)
upsert(p['interfaces'], {
    'id': 'hud-fragments',
    'name': 'Compteur des souvenirs restaurés',
    'enabled': False,
    'scene': '',
    'conditions': [],
    'widgets': [
        {
            'id': 'label-fragments', 'name': 'Compteur', 'type': 'text',
            'x': 870, 'y': 14, 'w': 308, 'h': 36,
            'text': 'Souvenirs restaurés : {{fragments}} / 12', 'size': 18,
            'color': '#f5ebd4', 'background': '#201c17', 'align': 'center', 'conditions': [],
        },
        {
            'id': 'bar-fragments', 'name': 'Progression', 'type': 'bar',
            'x': 870, 'y': 52, 'w': 308, 'h': 14,
            'text': '', 'size': 16, 'color': '#f5ebd4', 'background': '#201c17',
            'align': 'left', 'variable': 'fragments', 'max': 12, 'conditions': [],
        },
    ],
})

# 9. Dialogues
new_dialogues = [
    {
        'id': 'curator-mid',
        'name': 'Progression avec l’archiviste',
        'start': 'intro',
        'nodes': [
            {
                'id': 'intro', 'speaker': 'curator',
                'text': 'Vous avez déjà ravivé {{fragments}} souvenir(s) sur 12 ! Les toiles encore pâles attendent que vous les restauriez.\n\nAvez-vous aussi visité le Cabinet Éphémère, au centre de l’Atelier ?',
                'image': '', 'link': '', 'linkLabel': '',
                'choices': [
                    {'text': 'Un conseil pour le Prototype scellé ?', 'next': 'hint', 'event': '', 'conditions': []},
                    {'text': 'Je continue ma visite.', 'next': '', 'event': '', 'conditions': []},
                ],
            },
            {
                'id': 'hint', 'speaker': 'curator',
                'text': 'Observez bien les coins des salles Comprendre et Préserver. Deux petits objets oubliés s’y trouvent : combinez-les dans votre inventaire pour bâtir un projecteur d’archives !',
                'image': '', 'link': '', 'linkLabel': '',
                'choices': [{'text': 'Merci !', 'next': '', 'event': '', 'conditions': []}],
            },
        ],
    },
    {
        'id': 'curator-all-done',
        'name': 'Bilan final avec l’archiviste',
        'start': 'intro',
        'nodes': [
            {
                'id': 'intro', 'speaker': 'curator',
                'text': 'Extraordinaire ! Tous les douze fragments de 2006 à 2046 brillent à nouveau dans les galeries.\n\nSouhaitez-vous clôturer officiellement votre visite et sceller votre témoignage pour les générations de 2026 ?',
                'image': '', 'link': '', 'linkLabel': '',
                'choices': [
                    {'text': 'Clôturer l’exposition et découvrir la fin', 'next': '', 'event': 'end-museum', 'conditions': []},
                    {'text': 'Pas encore, je veux encore explorer ou écrire ma capsule', 'next': '', 'event': '', 'conditions': []},
                ],
            },
        ],
    },
    {
        'id': 'archive-hazards',
        'name': 'Les hasards heureux',
        'start': 'intro',
        'nodes': [
            {
                'id': 'intro', 'speaker': 'narrator',
                'text': '1928–2026 — COLLECTION INSOLITE\n\nPénicilline oubliée dans une boîte de Petri, colle ratée devenue le Post-it, bardane accrochée à un manteau donnant le Velcro, barre chocolatée fondue dans une poche révélant le micro-ondes…\n\nSouvent, le progrès naît d’une erreur observée avec curiosité plutôt que jetée à la poubelle.',
                'image': '', 'link': '', 'linkLabel': '',
                'choices': [{'text': 'Refermer le cartel', 'next': '', 'event': '', 'conditions': []}],
            },
        ],
    },
    {
        'id': 'archive-lepine',
        'name': 'L’esprit Concours Lépine',
        'start': 'intro',
        'nodes': [
            {
                'id': 'intro', 'speaker': 'narrator',
                'text': '1901–2034 — INVENTEURS DU QUOTIDIEN\n\nDu stylo à bille et du fer à repasser vapeur jusqu’aux prototypes frugaux de 2034 : chaussures piézoélectriques de quartier, récupérateurs d’eau de pluie en origami, purificateurs d’air passifs à mousse végétale…\n\nL’ingéniosité appartient à celles et ceux qui osent bricoler des solutions concrètes.',
                'image': '', 'link': '', 'linkLabel': '',
                'choices': [{'text': 'Refermer le cartel', 'next': '', 'event': '', 'conditions': []}],
            },
        ],
    },
    {
        'id': 'archive-ndi20',
        'name': 'La 20ème Nuit de l’Info',
        'start': 'intro',
        'nodes': [
            {
                'id': 'intro', 'speaker': 'narrator',
                'text': '2006–2026–2046 — AVENTURE COLLECTIVE\n\nVingt ans de nuits blanches d’hiver, de pizzas tièdes, de commits à 4h du matin et de fous rires entre équipes étudiantes.\n\nCe soir-là en 2026, des milliers de Nuitudiants ont imaginé le futur que vous venez d’apercevoir — la preuve qu’un collectif passionné peut déplacer des montagnes avant le lever du jour.',
                'image': '', 'link': 'https://www.nuitdelinfo.com', 'linkLabel': 'La Nuit de l’Info',
                'choices': [{'text': 'À nous de jouer !', 'next': '', 'event': '', 'conditions': []}],
            },
        ],
    },
]
for d in new_dialogues:
    upsert(p['dialogues'], d)

# Improve quiz final node with dynamic score & capsule prompt reminder
quiz = next(d for d in p['dialogues'] if d['id'] == 'quiz')
for node in quiz['nodes']:
    if node['id'].startswith('feedback-4-'):
        node['choices'] = [{'text': 'Voir mon résultat', 'next': 'result', 'event': '', 'conditions': []}]
upsert(quiz['nodes'], {
    'id': 'result', 'speaker': 'narrator',
    'text': 'Votre score au Terminal de mémoire : {{score}} / 5 !\n\nQue vous ayez tout juste ou découvert de nouvelles pistes, chaque réponse aide à ancrer l’esprit de 2046 dans le présent.\n\nN’oubliez pas de déposer votre Capsule temporelle juste à droite, et de consulter votre Carnet pour télécharger votre carte postale !',
    'image': '', 'link': '', 'linkLabel': '',
    'choices': [{'text': 'Terminer le quiz', 'next': '', 'event': 'quiz-done-journal', 'conditions': []}],
})

# 10. Events
new_events = [
    {
        'id': 'intro-ai-jump', 'name': 'Intro — Le prompt de l’obscure IA', 'once': True, 'conditions': [],
        'steps': [
            {'op': 'message', 'text': 'Jeudi 3 décembre 2026 — 20e Nuit de l’Info.\n\nDevant vous clignote le terminal d’une obscure IA sans documentation. Curieux, vous décidez de saisir un prompt…'},
            {'op': 'input', 'target': 'prompt_ia', 'text': 'Tapez n’importe quoi dans le prompt de l’obscure IA :'},
            {'op': 'timeline', 'target': 'intro-fade'},
            {'op': 'message', 'text': 'Prompt envoyé : « {{prompt_ia}} ».\n\n⚡ DISTORSION TEMPORELLE !\nProjeté vingt ans plus tard, en 2046, vous découvrez que malgré les épreuves, l’Humanité a su inventer un futur vivant et solidaire.\n\n🎯 VOTRE MISSION :\nVos souvenirs du futur s’effacent déjà. Parcourez les 4 galeries (Comprendre, Soigner, Préserver, Coopérer), examinez les 12 tableaux pâles et cliquez sur « Restaurer le fragment » pour raviver chaque réussite (2006–2046), puis rejoignez l’Atelier !'},
            {'op': 'journal', 'text': 'Prompt saisi dans l’obscure IA : « {{prompt_ia}} » — Retour de 2046.'},
        ],
        'elseSteps': [],
    },
    {
        'id': 'talk-curator', 'name': 'Parler à l’archiviste (dynamique)', 'once': False, 'conditions': [],
        'steps': [{'op': 'script', 'target': 'curator-progress'}], 'elseSteps': [],
    },
    {
        'id': 'look-banner-20', 'name': 'Fronton 2006–2046', 'once': False, 'conditions': [],
        'steps': [{'op': 'message', 'text': '« MUSÉE DES POSSIBLES : 2006 — 2046 »\nQuarante ans d’inventions réelles et futures, pour la 20ème édition de la Nuit de l’Info.'}],
        'elseSteps': [],
    },
    {
        'id': 'go-ephemere', 'name': 'Aller : Cabinet Éphémère', 'once': False, 'conditions': [],
        'steps': [{'op': 'goto', 'target': 'ephemere'}], 'elseSteps': [],
    },
    {
        'id': 'read-hazards', 'name': 'Examiner : Les hasards heureux', 'once': False, 'conditions': [],
        'steps': [{'op': 'dialogue', 'target': 'archive-hazards'}], 'elseSteps': [],
    },
    {
        'id': 'read-lepine', 'name': 'Examiner : Concours Lépine', 'once': False, 'conditions': [],
        'steps': [{'op': 'dialogue', 'target': 'archive-lepine'}], 'elseSteps': [],
    },
    {
        'id': 'read-ndi20', 'name': 'Examiner : 20e Nuit de l’Info', 'once': False, 'conditions': [],
        'steps': [{'op': 'dialogue', 'target': 'archive-ndi20'}], 'elseSteps': [],
    },
    {
        'id': 'pick-lens', 'name': 'Ramasser la lentille de prisme', 'once': True, 'conditions': [],
        'steps': [
            {'op': 'give', 'target': 'item-lens', 'amount': 1},
            {'op': 'hide', 'target': 'prop-lens'},
            {'op': 'journal', 'text': 'Trouvé une Lentille de prisme dans la salle Comprendre.'},
            {'op': 'message', 'text': 'Vous ramassez une Lentille de prisme ! Peut-être peut-elle se combiner avec une source d’énergie dans votre inventaire.'},
        ],
        'elseSteps': [],
    },
    {
        'id': 'look-lens', 'name': 'Examiner la lentille', 'once': False, 'conditions': [],
        'steps': [{'op': 'message', 'text': 'Une lentille optique de précision posée au pied du télescope.'}],
        'elseSteps': [],
    },
    {
        'id': 'pick-cell', 'name': 'Ramasser la cellule solaire 2046', 'once': True, 'conditions': [],
        'steps': [
            {'op': 'give', 'target': 'item-cell', 'amount': 1},
            {'op': 'hide', 'target': 'prop-cell'},
            {'op': 'journal', 'text': 'Trouvé une Cellule solaire 2046 dans la salle Préserver.'},
            {'op': 'message', 'text': 'Vous ramassez une Cellule solaire 2046 ! Cliquez sur deux objets dans votre inventaire pour les combiner.'},
        ],
        'elseSteps': [],
    },
    {
        'id': 'look-cell', 'name': 'Examiner la cellule solaire', 'once': False, 'conditions': [],
        'steps': [{'op': 'message', 'text': 'Une micro-cellule photovoltaïque souple marquée « 2046 ».'}],
        'elseSteps': [],
    },
    {
        'id': 'craft-projector', 'name': 'Assembler le Projecteur d’archives', 'once': True, 'conditions': [],
        'steps': [
            {'op': 'take', 'target': 'item-lens', 'amount': 1},
            {'op': 'take', 'target': 'item-cell', 'amount': 1},
            {'op': 'give', 'target': 'item-projector', 'amount': 1},
            {'op': 'journal', 'text': 'Assemblé le Projecteur d’archives 2046 (Lentille + Cellule solaire).'},
            {'op': 'message', 'text': 'Vous assemblez la lentille et la cellule solaire en un Projecteur d’archives 2046 !\n\nUtilisez-le sur le Prototype scellé dans le Cabinet Éphémère (accessible depuis le centre de l’Atelier).'},
        ],
        'elseSteps': [],
    },
    {
        'id': 'inspect-proto-off', 'name': 'Examiner le Prototype scellé', 'once': False, 'conditions': [],
        'steps': [{'op': 'message', 'text': 'Une vitrine optique scellée porte l’inscription : « PROTOTYPE 2046 — SOURCE LUMINEUSE REQUISE ».\n\nIndice : cherchez une lentille (Comprendre) et une cellule solaire (Préserver), puis combinez-les !'}],
        'elseSteps': [],
    },
    {
        'id': 'unlock-proto', 'name': 'Activer le Prototype 2046', 'once': True, 'conditions': [],
        'steps': [
            {'op': 'take', 'target': 'item-projector', 'amount': 1},
            {'op': 'set', 'target': 'proto_lit', 'value': True},
            {'op': 'journal', 'text': 'Prototype 2046 activé dans le Cabinet Éphémère !'},
            {'op': 'message', 'text': 'Le Projecteur d’archives illumine le prisme !\n\nUne maquette holographique de ville-jardin autonome de 2046 apparaît : toits solaires partagés, ateliers de réparation ouverts à tous et réseaux d’eau circulaire.\n\n« L’avenir n’est pas écrit à l’avance : il se bricole ensemble. »'},
        ],
        'elseSteps': [],
    },
    {
        'id': 'inspect-proto-on', 'name': 'Admirer la Vision 2046', 'once': False, 'conditions': [],
        'steps': [{'op': 'message', 'text': 'Le prisme projette la maquette vivante de 2046 : énergie en commun, soin accessible et droit de faire durer.'}],
        'elseSteps': [],
    },
    {
        'id': 'quiz-done-journal', 'name': 'Enregistrer résultat quiz', 'once': False, 'conditions': [],
        'steps': [{'op': 'journal', 'text': 'Terminal de mémoire complété — score : {{score}} / 5.'}],
        'elseSteps': [],
    },
    {
        'id': 'end-museum', 'name': 'Clôturer l’exposition Horizon 2046', 'once': False, 'conditions': [],
        'steps': [
            {'op': 'end', 'text': 'FÉLICITATIONS, VOYAGEUR·SE DE 2046 !\n\n• Prompt initial : « {{prompt_ia}} »\n• Souvenirs restaurés : {{fragments}} / 12\n• Terminal de mémoire : {{score}} / 5\n• Capsule temporelle : « {{capsule}} »\n\nVos souvenirs sont désormais préservés pour guider la 20e Nuit de l’Info et inspirer les inventeurs de demain. Vous pouvez rouvrir votre Carnet ou passer en mode Studio pour inventer votre propre salle !'},
        ],
        'elseSteps': [],
    },
]
for ev in new_events:
    upsert(p['events'], ev)

GAME_PATH.write_text(json.dumps(p, ensure_ascii=False, indent=2), encoding='utf-8')
print('Successfully upgraded data/game-v7.json!')
