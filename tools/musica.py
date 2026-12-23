"""Banda sonora: une las versiones A y B de cada tema en un bucle largo (A → B → A) con fundidos cruzados.
Fuente: art/musica/«NNA - Título.ogg» y «NNB - Título.ogg» (ignorado por git). Salida: assets/audio/music/<slug>.ogg,
content/audio.json y AUDIO-CREDITS.md. Uso: python3 tools/musica.py [slug …]"""
import hashlib, json, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np
root = Path(__file__).resolve().parents[1]
SRC, OUT = root / 'art/musica', root / 'assets/audio/music'
SR, X, LUFS = 48000, 5, -26   # muestreo, segundos de fundido y sonoridad de fondo (por debajo de la voz)
# número: (slug, motivo) — los 21 primeros conservan el slug de la edición anterior: las rutas de los mundos ya importados siguen valiendo.
TEMAS = {0: ('titulo', True), 1: ('muhar', False), 2: ('tumbas', False), 3: ('procesion', False), 4: ('laberinto', False), 5: ('banquete', False),
         6: ('merit', False), 7: ('pesaje', False), 8: ('coronacion', False), 9: ('amanecer', False), 10: ('batalla', True),
         11: ('batalla-oscura', True), 12: ('persecucion', True), 13: ('sigilo', True), 14: ('tension', True), 15: ('horror', True),
         16: ('rey', True), 17: ('amenaza', True), 18: ('misterio', True), 19: ('duelo', True), 20: ('esperanza', True), 21: ('bestia', True),
         22: ('zahra', True), 23: ('khaem', True), 24: ('neset', True), 25: ('seneb', True), 26: ('iru', True), 27: ('acero', True),
         28: ('linea-borrada', True), 29: ('lino-rojo', True), 30: ('palmas', True), 31: ('nombre', True), 32: ('final-polvo', True),
         33: ('final-grieta', True), 34: ('final-vigilia', True), 35: ('final-agua', True), 36: ('final-sombras', True), 37: ('final-horizonte', True)}

# Uso delante del título: «Batalla · Arena en los dientes». Los demás motivos ya lo llevan en el nombre (Zahra · …, F2 · …).
USO = {"titulo": "Tema principal", "batalla": "Batalla", "batalla-oscura": "Combate oscuro", "persecucion": "Persecución", "sigilo": "Sigilo", "tension": "Tensión", "horror": "Horror", "rey": "El rey", "amenaza": "Amenaza", "misterio": "Misterio", "duelo": "Duelo", "esperanza": "Esperanza", "bestia": "Latido", "acero": "Combate al sol", "linea-borrada": "Investigación", "lino-rojo": "Khety", "palmas": "Descanso", "nombre": "Un nombre vuelve"}

def pista(n, v):
    p, = SRC.glob(f'{n:02d}{v} - *.ogg')
    return p

def lee(p):
    """Decodifica, iguala la sonoridad y recorta el silencio inicial y la cola que se apaga (el fundido la sustituye)."""
    r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', str(p), '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr
    lufs = float(r[r.rindex('I:') + 2:].split()[0])
    x = np.frombuffer(subprocess.check_output(['ffmpeg', '-v', 'error', '-i', str(p), '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-']), '<f4').reshape(-1, 2)
    x = x * 10 ** ((LUFS - lufs) / 20)
    h = SR // 10; m = len(x) // h
    db = 20 * np.log10(np.sqrt((x[:m * h].reshape(m, -1) ** 2).mean(1)) + 1e-9)
    ini = int(np.argmax(db > -55)) * h
    media = np.convolve(db, np.ones(10) / 10, 'same')
    fin = (int(np.flatnonzero(media > np.median(media) - 10)[-1]) + 1) * h
    return x[ini:max(fin, len(x) - 20 * SR)]

def bucle(partes):
    """Encadena las partes en círculo; cada final entra sobre el principio de la siguiente (potencia constante)."""
    n = X * SR; t = np.linspace(0, np.pi / 2, n)[:, None]; trozos = []
    for i, a in enumerate(partes):
        b = partes[(i + 1) % len(partes)]
        trozos += [a[n:-n], a[-n:] * np.cos(t) + b[:n] * np.sin(t)]
    return np.concatenate(trozos).astype('<f4')

def hace(n):
    slug, motivo = TEMAS[n]; a, b = pista(n, 'A'), pista(n, 'B'); dst = OUT / f'{slug}.ogg'; nombre = a.stem.split(' - ', 1)[1]
    x = bucle([lee(a), lee(b)]); pico = np.abs(x).max()
    if pico > .89: x *= .89 / pico
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-c:a', 'libopus', '-b:a', '72k', str(dst)], input=x.tobytes(), check=True)
    data = dst.read_bytes()
    r = {'path': f'assets/audio/music/{slug}.ogg', 'seconds': round(len(x) / SR, 4), 'bytes': len(data), 'sha256': hashlib.sha256(data).hexdigest(),
         'slug': slug, 'name': f'{USO[slug]} · {nombre}' if slug in USO else nombre, 'kind': 'music', 'repeat': True, 'instrumental': True}
    if motivo: r['motif'] = True
    return r | {'title': nombre, 'author': 'Manu Romera, con Suno (IA)', 'license': 'Licencia de Suno del autor', 'versions': [a.name, b.name],
                'changes': f'Versiones A y B unidas en un bucle con fundidos cruzados de {X} s, sonoridad igualada a {LUFS} LUFS y codificación Ogg Opus.'}

if __name__ == '__main__':
    todo = [n for n, (s, _) in TEMAS.items() if len(sys.argv) < 2 or s in sys.argv[1:]]
    with ThreadPoolExecutor(4) as e: hechos = {r['slug']: r for r in e.map(hace, todo)}
    viejos = json.loads((root / 'content/audio.json').read_text()); por = {r['slug']: r for r in viejos if r['kind'] == 'music'} | hechos
    musica = [por[s] for s, _ in TEMAS.values()]
    usadas = [v for r in musica for v in r['versions']]
    assert sorted(usadas) == sorted(p.name for p in SRC.glob('*.ogg')), 'hay pistas sin usar'
    (root / 'content/audio.json').write_text(json.dumps(musica + [r for r in viejos if r['kind'] != 'music'], ensure_ascii=False, indent=2))
    cred = root / 'AUDIO-CREDITS.md'; efectos = cred.read_text().split('## Efectos y ambientes', 1)[1]
    cred.write_text('# Créditos de audio\n\n## Banda sonora\n\nTreinta y ocho temas de la banda sonora de *El Trono de la Sed*, generada con inteligencia artificial (Suno) por Manu Romera, con su licencia de Suno. Cada archivo une las dos versiones del tema en un bucle largo.\n\n'
                    + '\n'.join(f"- **{r['title']}** ({int(r['seconds'] // 60)}:{int(r['seconds'] % 60):02d})" for r in musica) + '\n\n## Efectos y ambientes' + efectos)
    print('música ok:', len(hechos), 'temas,', len(usadas), 'pistas,', round(sum(r['bytes'] for r in musica) / 1e6), 'MB')
