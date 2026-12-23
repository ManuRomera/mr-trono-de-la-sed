"""Paquete de MR- Dirección (esquema 1) a partir de los datos del Trono: content/direccion-es.json.
Una sola fuente: direction.json (música, reparto y efectos por escena), stage.json (perspectiva) y _data/aventura.json
(nombres de pistas y miniaturas). Efectos por escena (cues); globales solo los que valen en cualquier momento.
Uso: python3 tools/direccion.py  (lo llama npm run build tras content.py)"""
import json
from pathlib import Path
root = Path(__file__).resolve().parents[1]
MOD = 'mr-trono-de-la-sed'
read = lambda p: json.loads((root / p).read_text())
direction, stage = read('content/direction.json'), read('content/stage.json')
adv = read('_data/aventura.json')[0]
flag = lambda key, value: {'flag': [MOD, key, value]}
sounds = {s['flags'][MOD]['slug']: s['name'] for p in adv['playlists'] for s in p['sounds']}
scenes = {s['flags'][MOD]['slug']: s for s in adv['scenes']}
actor_slug = {a['name']: a['flags'][MOD]['slug'] for a in adv['actors']}
ICON = {'viento': 'wind', 'antorchas': 'fire', 'piedra': 'door-closed', 'campana': 'bell', 'vasija': 'wine-bottle', 'corazon': 'heart-pulse',
        'sello': 'stamp', 'pluma': 'feather', 'planidera': 'face-sad-tear', 'cincel': 'hammer', 'cerrojo': 'lock', 'lampara': 'fire-flame-simple',
        'libacion': 'droplet', 'sistro': 'music', 'corte': 'crown', 'sombra': 'ghost', 'pasos': 'shoe-prints', 'agua': 'water'}
MOTIFS = [('titulo', 'Tema principal', 'ankh'), ('batalla', 'Batalla', 'swords'), ('acero', 'Combate al sol', 'sun'), ('batalla-oscura', 'Combate oscuro', 'skull'),
          ('persecucion', 'Persecución', 'person-running'), ('sigilo', 'Sigilo', 'user-secret'), ('tension', 'Tensión', 'eye'), ('horror', 'Horror', 'ghost'),
          ('amenaza', 'Amenaza', 'cloud-bolt'), ('bestia', 'Latido', 'heart-pulse'), ('rey', 'El rey', 'crown'), ('lino-rojo', 'Khety', 'scroll'),
          ('linea-borrada', 'Investigación', 'eraser'), ('misterio', 'Misterio', 'magnifying-glass'), ('nombre', 'Un nombre vuelve', 'signature'),
          ('palmas', 'Descanso', 'tree'), ('duelo', 'Duelo', 'cross'), ('esperanza', 'Esperanza', 'droplet'),
          ('zahra', 'Zahra', 'user'), ('khaem', 'Khaem', 'user'), ('neset', 'Neset', 'user'), ('seneb', 'Seneb', 'user'), ('iru', 'Iru', 'user')]
# Los finales solo salen en el menú de las escenas donde pueden ocurrir (F1 es la música de «El último amanecer»).
FINALES = [('final-polvo', 'F0 · Polvo en las sandalias', 'shoe-prints'), ('final-grieta', 'F2 · La grieta', 'heart-crack'), ('final-vigilia', 'F3 · La vigilia', 'door-open'),
           ('final-agua', 'F4 · El precio del agua', 'file-signature'), ('final-sombras', 'F5 · Dos sombras', 'chess-king'), ('final-horizonte', 'F6 · Sin horizonte', 'moon')]
CON_FINALES = {'pesaje', 'coronacion', 'amanecer'}
def motivos(slug): return [m for m, _, _ in MOTIFS] + ([m for m, _, _ in FINALES] if slug in CON_FINALES else [])
GLOBAL = ['corazon', 'viento']   # pueden sonar en cualquier escena
# Ayudas que se enseñan en cada escena (diarios «Ayuda · …», flag slug = id de la ayuda).
HANDOUTS = {'funeral': ['advertencia-henut'], 'muhar': ['invitacion'], 'casa-panehsy': ['recibo'], 'taller-tia': ['cuentas-tia', 'pluma-merit'],
            'casa-nefru': ['nota-nefru'], 'pozo': ['relieve-pozo', 'fragmento-cancion'], 'map-pozo': ['relieve-pozo'], 'banquete': ['invitacion'],
            'galeria-rostros': ['inscripcion-merit'], 'inscripcion-merit': ['inscripcion-merit'], 'merit-eco': ['carta-merit'],
            'pesaje': ['notas-khety'], 'lamina-khety': ['notas-khety'], 'lamina-merit': ['carta-merit']}
# Ánimo de escena (Dirección ≥0.17): las figuras que tienen esa variante salen con ella al colocarlas; las demás, normales.
MOOD = {'camino-chacales': 'combate', 'casa-panehsy': 'investigacion', 'galeria-rostros': 'investigacion', 'inscripcion-merit': 'investigacion',
        'sala-vasijas': 'investigacion', 'coronacion': 'poder', 'amanecer': 'alegre'}
import sys; sys.path.insert(0, str(root / 'tools')); from animos import MOODS
titles = {h['id']: h['title'] for h in read('content/narrative.json').get('handouts', [])}
out = []
for i, d in enumerate(direction):
    slug = d['slug']; sc = scenes[slug]; st = stage.get(d.get('aliasOf', slug)) or stage.get(slug) or {}
    out.append({'ref': flag('slug', slug), 'order': i, 'name': sc['name'], 'reading': {'sceneFlag': [MOD, 'direction']},
                'music': flag('slug', d['music']) if d.get('music') else None, 'motifs': motivos(slug),
                'cues': [{'label': sounds[e], 'icon': ICON.get(e, 'wave-square'), 'sound': flag('slug', e)} for e in d.get('effects', []) if e not in GLOBAL],
                'ambient': None, 'figures': [{'ref': flag('slug', actor_slug[a]), 'label': a} for a in d.get('actors', [])],
                'handouts': [{'ref': flag('slug', h), 'label': titles[h]} for h in HANDOUTS.get(slug, [])], 'notes': '',
                'mood': MOOD.get(slug), 'thumb': sc.get('thumb') or '', 'stage': {'method': 'manual', 'mode': 'horizon', 'eye': st.get('eye', .5), 'anchors': st.get('anchors', []),
                          **{k: st[k] for k in ('k', 'walk', 'planes') if k in st}}})
# Los planos (corte, mapas) no están en direction.json: entran sin música ni reparto.
for slug, sc in scenes.items():
    if not any(o['ref']['flag'][2] == slug for o in out):
        out.append({'ref': flag('slug', slug), 'order': len(out), 'name': sc['name'], 'reading': None, 'music': None, 'motifs': motivos(slug), 'cues': [],
                    'ambient': None, 'figures': [], 'handouts': [{'ref': flag('slug', h), 'label': titles[h]} for h in HANDOUTS.get(slug, [])],
                    'notes': '', 'thumb': sc.get('thumb') or '', 'stage': {'method': 'none', 'mode': 'none', 'eye': .5, 'anchors': []}})
version = read('module.json')['version']
pack = {'schema': 1, 'id': MOD, 'title': 'MR · El Trono de la Sed', 'version': version, 'author': 'Manu Romera', 'license': 'CC BY-NC-SA 4.0',
        'settings': {'fade': 3.5, 'moods': MOODS, 'motifs': [{'id': m, 'label': l, 'icon': ic, 'music': flag('slug', m)} for m, l, ic in MOTIFS + FINALES],
                     'effects': [{'id': e, 'label': sounds[e], 'icon': ICON[e], 'sound': flag('slug', e)} for e in GLOBAL],
                     'markers': {'milestones': [], 'clocks': []}}, 'scenes': out}
sin_uso = {a['slug'] for a in read('content/audio.json') if a['kind'] == 'music'} - {d['music'] for d in direction} - {m for m, _, _ in MOTIFS + FINALES}
assert not sin_uso, sin_uso   # toda la banda sonora tiene sitio
missing = [f for s in out for f in s['figures'] if f['ref']['flag'][2] not in actor_slug.values()]
assert not missing, missing
(root / 'content/direccion-es.json').write_text(json.dumps(pack, ensure_ascii=False, indent=1))
print('direccion ok:', len(out), 'escenas,', sum(len(s['cues']) for s in out), 'efectos de escena,', sum(len(s['figures']) for s in out), 'figuras')
