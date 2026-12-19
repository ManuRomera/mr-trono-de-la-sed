#!/usr/bin/env python3
"""Objetos de primer plano en diagonal (un sarcófago, una cama vista en escorzo): con una sola base, el extremo lejano tapa a quien
está delante de él. Este paso parte el recorte en tiras verticales y da a cada tira su propia base (la fila opaca más baja de la tira),
así cada tramo del objeto ordena las fichas con la altura de suelo que le toca. La base de cada tira sale del «perfil»: la línea donde
el objeto toca el suelo, en puntos (x, y) de la escena medidos sobre el fondo (con tools/zoom); se interpola en el centro de la tira.
El recorte entero se queda en el json marcado «oculto» (content.py no lo pone) para poder rehacer las tiras.
Uso: python3 tools/rebanar.py   (rehace las tiras de REBANAR a partir del recorte entero, que se conserva; idempotente)"""
import json
from pathlib import Path
from PIL import Image

R = Path(__file__).resolve().parent.parent
# escena → {índice del objeto: (número de tiras, perfil)}. Funeral: el sarcófago; esquina lejana, esquina cercana y extremo derecho.
REBANAR = {"funeral": {0: (14, [(0.578, 0.667), (0.789, 0.845), (0.894, 0.80)])}}

def interp(perfil, x):
    if x <= perfil[0][0]: return perfil[0][1]
    for (x0, y0), (x1, y1) in zip(perfil, perfil[1:]):
        if x <= x1: return y0 + (y1 - y0) * (x - x0) / (x1 - x0)
    return perfil[-1][1]

js = R / "content" / "primer-plano.json"
datos = json.loads(js.read_text())
for esc, objs in REBANAR.items():
    W, H = Image.open(R / "assets" / "scenes" / f"{esc}.webp").size
    enteros = [{k: v for k, v in o.items() if k != "oculto"} for o in datos[esc] if "tira" not in o]
    tiras = []
    for n, (partes, perfil) in objs.items():
        o = enteros[n]; src = R / o["src"].split("mr-trono-de-la-sed/", 1)[1]
        im = Image.open(src).convert("RGBA"); w, h = im.size
        for i in range(partes):
            x0, x1 = w * i // partes, w * (i + 1) // partes
            t = im.crop((x0, 0, x1, h)); bb = t.getchannel("A").point(lambda v: 255 if v > 40 else 0).getbbox()
            if not bb: continue
            t = t.crop((0, bb[1], x1 - x0, bb[3]))
            nombre = src.with_name(f"{src.stem}-t{i}.webp"); t.save(nombre, quality=92, method=6)
            tiras.append({"src": o["src"].rsplit("/", 1)[0] + "/" + nombre.name, "x": o["x"] + x0 / w * o["w"], "y": o["y"] + bb[1] / h * o["h"],
                          "w": (x1 - x0) / w * o["w"], "h": (bb[3] - bb[1]) / h * o["h"], "base": round(interp(perfil, o["x"] + (x0 + x1) / 2 / w * o["w"]), 4), "tira": n})
    datos[esc] = [{**o, "oculto": True} if k in objs else o for k, o in enumerate(enteros)] + tiras
js.write_text(json.dumps(datos, ensure_ascii=False, indent=1))
print({e: [(o.get("tira"), o["base"]) for o in datos[e] if "tira" in o] for e in REBANAR})
