"""Efectos y ambientes del Trono: grabaciones de Freesound con licencia CC0 (dominio público), nunca síntesis.
Descarga la vista previa HQ (caché en art/freesound, no se versiona), recorta, funde, normaliza y codifica Ogg Opus;
los ambientes se cierran en bucle sin costura (fundido circular). Actualiza content/audio.json y AUDIO-CREDITS.md.
Uso: python3 tools/efectos.py"""
import hashlib, json, subprocess, urllib.request
from pathlib import Path
root = Path(__file__).resolve().parents[1]
CACHE = root / 'art/freesound'; CACHE.mkdir(parents=True, exist_ok=True)
# slug: (id, autor, título, url de la vista previa, inicio s, duración s, bucle)
FS = {
 'viento':    (825860, 'Vrymaa', 'Desert sand - Dune atmosphere', 'https://cdn.freesound.org/previews/825/825860_13973196-hq.mp3', 4, 90, True),
 'antorchas': (483692, 'LordStirling', 'torch ambience loop', 'https://cdn.freesound.org/previews/483/483692_7662631-hq.mp3', 20, 90, True),
 'agua':      (553080, 'Nox_Sound', 'Ambiance_Atmosphere_Cave_Loop_Stereo.ogg', 'https://cdn.freesound.org/previews/553/553080_9250976-hq.mp3', 0, 57, True),
 'piedra':    (578491, 'PostProdDog', 'Heavy stone door opens 2', 'https://cdn.freesound.org/previews/578/578491_6911631-hq.mp3', 0, 14, False),
 'campana':   (329324, 'aoristos', 'funeral bell-cloche funèbre.wav', 'https://cdn.freesound.org/previews/329/329324_2060528-hq.mp3', 0, 20, False),
 'vasija':    (770042, 'Vrymaa', 'Amphora - Hitting jar & wooden lid', 'https://cdn.freesound.org/previews/770/770042_13973196-hq.mp3', 0, 7, False),
 'corazon':   (249716, 'daandraait', 'SLOW HEARTBEAT', 'https://cdn.freesound.org/previews/249/249716_1432235-hq.mp3', 0, 14.6, False),
 'sello':     (884959, 'jsabcyan', 'STONE BREAKING', 'https://cdn.freesound.org/previews/884/884959_17657175-hq.mp3', 0, 8, False),
 'pluma':     (879797, 'Qvantor', 'Shine Chime', 'https://cdn.freesound.org/previews/879/879797_19512113-hq.mp3', 0, 2.4, False),
 'planidera': (884111, 'ParadiseCheeseburger', 'Ghost Woman 1', 'https://cdn.freesound.org/previews/884/884111_19698404-hq.mp3', 0, 5.6, False),
 'cincel':    (718918, 'black_trillium', 'Stone or Brick Chisel Writing', 'https://cdn.freesound.org/previews/718/718918_4889106-hq.mp3', 2, 10, False),
 'cerrojo':   (615287, 'nickrandomsounds', 'Unlocking - Locking Door and Keys Rattling.wav', 'https://cdn.freesound.org/previews/615/615287_13646332-hq.mp3', 0, 6, False),
 'lampara':   (656818, 'JacobEmanuelMadrid', 'Candle blow.wav', 'https://cdn.freesound.org/previews/656/656818_14438211-hq.mp3', 0, 3.5, False),
 'libacion':  (482857, 'craigsmith', 'R23-22-Water Poured from Bottle.wav', 'https://cdn.freesound.org/previews/482/482857_2524442-hq.mp3', 0, 9, False),
 'sistro':    (699, 'memexikon', 'sistrum.wav', 'https://cdn.freesound.org/previews/0/699_551-hq.mp3', 0, 0.6, False),
 'corte':     (757318, 'brunoboselli', 'Generic Interior Walla', 'https://cdn.freesound.org/previews/757/757318_300738-hq.mp3', 3, 9, False),
 'sombra':    (856169, 'brktkrgll', 'Spectral Ghost Whisper Breeze Whoosh', 'https://cdn.freesound.org/previews/856/856169_18901108-hq.mp3', 0, 3, False),
 'pasos':     (757207, 'HenKonen', 'Footsteps stone floor', 'https://cdn.freesound.org/previews/757/757207_10938187-hq.mp3', 0, 4.2, False),
}
def run(*a): subprocess.run(a, check=True, capture_output=True)
def secs(p): return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(p)], capture_output=True, text=True).stdout)
records = json.loads((root / 'content/audio.json').read_text())
by = {r['slug']: r for r in records if r['kind'] == 'sfx'}
for slug, (fid, autor, titulo, url, ini, dur, bucle) in FS.items():
    src = CACHE / f'{fid}.mp3'
    if not src.exists():
        urllib.request.urlretrieve(url, src)
    dst = root / f'assets/audio/sfx/{slug}.ogg'
    dur = min(dur, secs(src) - ini)
    if bucle:   # fundido circular de 3 s: el final entra sobre el principio, sin hueco al repetir
        x = 3
        f = (f"[0:a]atrim={ini}:{ini + dur},asetpts=PTS-STARTPTS,asplit[a][b];[a]atrim={x}:{dur},asetpts=PTS-STARTPTS[m];"
             f"[b]atrim=0:{x},asetpts=PTS-STARTPTS[h];[m][h]acrossfade=d={x}:c1=tri:c2=tri,loudnorm=I=-24:TP=-2:LRA=11[o]")
    else:
        fo = min(.4, dur / 4)
        f = f"[0:a]atrim={ini}:{ini + dur},asetpts=PTS-STARTPTS,afade=t=in:d=0.01,afade=t=out:st={max(0, dur - fo)}:d={fo},loudnorm=I=-18:TP=-1.5:LRA=11[o]"
    run('ffmpeg', '-y', '-v', 'error', '-i', str(src), '-filter_complex', f, '-map', '[o]', '-ar', '48000', '-ac', '2', '-c:a', 'libopus', '-b:a', '128k', str(dst))
    r = by[slug]; data = dst.read_bytes()
    r.update({'seconds': round(secs(dst), 4), 'bytes': len(data), 'sha256': hashlib.sha256(data).hexdigest(), 'repeat': bucle, 'title': titulo, 'author': autor,
              'source': f'https://freesound.org/s/{fid}/', 'license': 'CC0 1.0', 'licenseUrl': 'https://creativecommons.org/publicdomain/zero/1.0/',
              'changes': 'Recorte, fundidos, normalización y codificación Ogg Opus' + ('; bucle con fundido circular de 3 s.' if bucle else '.')})
    r.pop('method', None)
(root / 'content/audio.json').write_text(json.dumps(records, ensure_ascii=False, indent=2))
cred = root / 'AUDIO-CREDITS.md'; t = cred.read_text()
head = t.split('Los efectos son síntesis')[0].split('\n## Efectos y ambientes')[0].rstrip()
lines = [f"- **{by[s]['name']}**: «{v[2]}» — {v[1]} ([freesound.org/s/{v[0]}](https://freesound.org/s/{v[0]}/)), CC0 1.0." for s, v in FS.items()]
cred.write_text(head + '\n\n## Efectos y ambientes\n\nGrabaciones de [Freesound](https://freesound.org) con licencia [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/) (dominio público). Recortadas, con fundidos, normalizadas y codificadas en Ogg Opus; los ambientes, en bucle sin costura.\n\n' + '\n'.join(lines) + '\n')
print('efectos ok:', len(FS))
