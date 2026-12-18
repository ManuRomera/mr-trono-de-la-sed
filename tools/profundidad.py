#!/usr/bin/env python3
"""Primeros planos de las escenas: recorta los objetos que quedan delante de los personajes (mesas, taburetes, camas, vasijas…)
para ponerlos como baldosa por encima de las fichas, de modo que las figuras queden «al otro lado» y tapadas en parte.
2.1: la silueta la da SAM (Segment Anything, facebook/sam-vit-huge) con una o varias cajas por objeto, así el recorte sigue la
forma real del mueble y lo que lleva encima, y deja transparente el suelo y los huecos entre patas: los pies de quien está detrás
se ven bajo la mesa. Un webp por objeto (assets/primer-plano/<escena>-<n>.webp) y content/primer-plano.json:
escena → [{src, x, y, w, h, base}] en fracciones. base = fila más baja del objeto (donde apoya en el suelo).
content.py hace una baldosa por objeto a elevación base×100 y js/primer-plano.mjs da a cada ficha la altura de sus pies ×100:
quien tiene los pies por encima de la base queda detrás (tapado) y quien los tiene por debajo, delante (encima).
recorte [escena,…]  → recortes y json.   prueba <carpeta> [escena,…] → montaje de control con figuras detrás de cada objeto.
Necesita «Trabajo CASTINEIRA/venv-profundidad» (torch, transformers, torchvision, scipy).
Uso: venv/bin/python tools/profundidad.py recorte|prueba …"""
import json, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageFilter

R = Path(__file__).resolve().parent.parent
ESC = R / "assets" / "scenes"
OUT = R / "assets" / "primer-plano"
MOD = "mr-trono-de-la-sed"
STAGE = json.loads((R / "content" / "stage.json").read_text())

# escena -> objetos; cada objeto = cajas (x0, y0, x1, y1) en fracciones cuya unión es el objeto (el mueble y lo que tiene encima).
# Un objeto por mueble: cada uno ordena las fichas con su propia base.
PRIMER_PLANO = {
    "banquete": [[(0.19, 0.68, 0.86, 0.885), (0.28, 0.635, 0.75, 0.71)], [(0.11, 0.54, 0.2, 0.875), (0.19, 0.55, 0.28, 0.8)],
                 [(0.82, 0.55, 0.94, 0.885), (0.86, 0.55, 0.93, 0.85)]],
    "casa-nefru": [[(0.18, 0.66, 0.64, 0.78), (0.21, 0.74, 0.245, 0.96), (0.395, 0.75, 0.42, 1.0), (0.583, 0.73, 0.606, 0.9),
                    (0.21, 0.67, 0.38, 0.995), (0.244, 0.61, 0.33, 0.7), (0.32, 0.55, 0.363, 0.66), (0.345, 0.6, 0.415, 0.69),
                    (0.42, 0.6, 0.486, 0.67), (0.485, 0.63, 0.585, 0.705), (0.545, 0.69, 0.567, 0.775), (0.4, 0.675, 0.47, 0.72),
                    (0.33, 0.655, 0.395, 0.715), (0.455, 0.655, 0.535, 0.705)],
                   [(0.15, 0.78, 0.297, 1.0)], [(0.46, 0.81, 0.64, 1.0)], [{"b": (0.845, 0.81, 1.0, 1.0), "p": [(0.95, 0.93), (0.88, 0.88), (0.93, 0.845), (0.87, 0.96)]}, (0.845, 0.86, 0.93, 1.0)]],
    "casa-panehsy": [[(0.0, 0.5, 0.57, 0.72), (0.06, 0.68, 0.12, 1.0), (0.455, 0.6, 0.5, 0.87), (0.53, 0.6, 0.57, 0.82),
                      (0.07, 0.58, 0.24, 1.0), (0.215, 0.48, 0.465, 0.69), (0.18, 0.47, 0.34, 0.53), (0.36, 0.47, 0.48, 0.56),
                      (0.17, 0.43, 0.24, 0.57), (0.115, 0.37, 0.17, 0.6), (0.145, 0.565, 0.22, 0.61), (0.075, 0.615, 0.12, 0.655),
                      (0.0, 0.48, 0.115, 0.61)],
                     [(0.25, 0.74, 0.5, 1.0)], [(0.51, 0.67, 0.69, 0.97)], [(0.885, 0.42, 0.95, 0.66), (0.935, 0.47, 1.0, 0.76)]],
    "dormitorio-victimas": [[(0.0, 0.5, 0.295, 0.79), (0.0, 0.53, 0.11, 0.62), (0.185, 0.7, 0.225, 0.85), (0.27, 0.64, 0.3, 0.75),
                             (0.02, 0.61, 0.15, 0.86), (0.0, 0.69, 0.22, 0.79)],
                            [(0.13, 0.49, 0.36, 0.63), (0.14, 0.49, 0.21, 0.55), (0.3, 0.54, 0.36, 0.64), (0.315, 0.58, 0.345, 0.69)],
                            [(0.23, 0.47, 0.39, 0.58), (0.355, 0.54, 0.39, 0.6)],
                            [(0.73, 0.55, 1.0, 0.79), (0.9, 0.51, 1.0, 0.61), (0.735, 0.69, 0.76, 0.79), (0.8, 0.69, 0.84, 0.86),
                             (0.85, 0.6, 0.93, 0.81)],
                            [(0.665, 0.5, 0.87, 0.67), (0.79, 0.49, 0.86, 0.56), (0.72, 0.55, 0.785, 0.65), (0.662, 0.58, 0.685, 0.66)],
                            [(0.62, 0.48, 0.77, 0.58), (0.65, 0.5, 0.7, 0.57)]],
    "funeral": [[(0.57, 0.54, 0.95, 0.92), (0.6, 0.62, 0.86, 0.92), (0.65, 0.78, 0.72, 0.84)], [(0.94, 0.7, 1.0, 0.97)], [(0.71, 0.41, 0.84, 0.57)]],
    "inscripcion-merit": [[(0.14, 0.46, 0.8, 1.0), (0.4, 0.4, 0.84, 0.88), (0.42, 0.33, 0.8, 0.86), (0.68, 0.57, 1.0, 1.0)], [(0.86, 0.4, 1.0, 0.62)]],
    "merit-eco": [[(0.72, 0.57, 1.0, 0.86), (0.79, 0.57, 0.94, 0.64)], [(0.6, 0.82, 0.84, 1.0), (0.42, 0.84, 1.0, 1.0)],
                  [(0.43, 0.05, 0.82, 0.72), (0.43, 0.15, 0.56, 0.55), (0.71, 0.18, 0.82, 0.55)]],
    "sala-vasijas": [[(x0, 0.39, x1, 0.88), (x0 + 0.02, 0.39, x1 - 0.02, 0.61)] for x0, x1 in ((0.02, 0.16), (0.16, 0.295), (0.29, 0.43),
                                                                                           (0.43, 0.565), (0.56, 0.695), (0.69, 0.825))]
                    + [[(0.82, 0.58, 0.98, 0.88)]],
    "taller-tia": [[(0.26, 0.56, 0.72, 0.635), (0.505, 0.6, 0.545, 0.9), (0.26, 0.6, 0.3, 0.88), (0.38, 0.67, 0.53, 0.77), (0.55, 0.57, 0.67, 0.8)],
                   [(0.0, 0.72, 0.32, 1.0), (0.02, 0.72, 0.16, 0.83)], [(0.18, 0.63, 0.4, 1.0)], [(0.63, 0.68, 0.74, 0.87), (0.67, 0.69, 0.76, 0.87)],
                   [(0.385, 0.77, 0.455, 0.97)], [(0.82, 0.6, 1.0, 0.665), (0.84, 0.62, 0.875, 0.9), (0.87, 0.69, 0.98, 0.78), (0.9, 0.6, 1.0, 0.95)],
                   [(0.84, 0.84, 0.9, 0.905)]],
}

_sam = None


def sam():
    global _sam
    if _sam is None:
        from transformers import SamModel, SamProcessor
        m = "facebook/sam-vit-huge"
        _sam = SamProcessor.from_pretrained(m), SamModel.from_pretrained(m).eval()
    return _sam


def _pieza(c):
    """Una pieza de objeto: caja (x0, y0, x1, y1) o dict {b: caja, p: [(x, y)…] puntos que SÍ son la pieza, n: puntos que NO}."""
    return (c, [], []) if not isinstance(c, dict) else (c["b"], c.get("p", []), c.get("n", []))


def mascara(img, cajas):
    """Unión de las máscaras de SAM de las piezas de un objeto (el mueble, la tela, cada cosa que lleva encima).
    Cada pieza va en su propia llamada, con su caja y, si hace falta, puntos dentro (sí) y fuera (no); de las tres propuestas
    se queda la de mejor puntuación, recortada a su caja. Luego tapa los agujeros pequeños y deja los grandes (huecos entre patas).
    CPU: en MPS el procesador da float64 y falla."""
    import torch
    from scipy import ndimage
    proc, model = sam()
    W, H = img.size
    m = np.zeros((H, W), bool)
    base = proc(images=img, return_tensors="pt")
    with torch.no_grad():
        emb = model.get_image_embeddings(base["pixel_values"])   # una vez por imagen; cada pieza solo pide su máscara
    for c in cajas:
        (x0, y0, x1, y1), si, no = _pieza(c)
        kw = {"input_boxes": [[[x0 * W, y0 * H, x1 * W, y1 * H]]]}
        if si or no:
            kw["input_points"] = [[[[x * W, y * H] for x, y in si + no]]]
            kw["input_labels"] = [[[1] * len(si) + [0] * len(no)]]
        inp = proc(images=img, return_tensors="pt", **kw)
        inp.pop("pixel_values")
        with torch.no_grad():
            out = model(**inp, image_embeddings=emb, multimask_output=True)
        ms = proc.post_process_masks(out.pred_masks, inp["original_sizes"], inp["reshaped_input_sizes"])[0].numpy()[0]   # 3 × H × W
        sc = out.iou_scores[0, 0].numpy()
        dentro = np.zeros((H, W), bool)
        dentro[max(0, int((y0 - .01) * H)):int((y1 + .01) * H) + 1, max(0, int((x0 - .01) * W)):int((x1 + .01) * W) + 1] = True
        m |= ms[int(sc.argmax())] & dentro
    m = ndimage.binary_closing(m, iterations=3)       # costuras entre piezas (la tablilla sobre la mesa)
    m = ndimage.binary_opening(m, iterations=1)
    lab, n = ndimage.label(m)                         # fuera las islas sueltas
    if n:
        tam = ndimage.sum(m, lab, range(1, n + 1))
        m = np.isin(lab, 1 + np.where(tam > 0.0004 * H * W)[0])
    huecos, n = ndimage.label(ndimage.binary_fill_holes(m) & ~m)
    if n:
        tam = ndimage.sum(huecos > 0, huecos, range(1, n + 1))
        m |= np.isin(huecos, 1 + np.where(tam < 0.03 * m.sum())[0])
    return m


def recorte(solo=None):
    OUT.mkdir(parents=True, exist_ok=True)
    js = R / "content" / "primer-plano.json"
    datos = json.loads(js.read_text()) if js.exists() else {}
    for img, objetos in PRIMER_PLANO.items():
        if solo and img not in solo: continue
        for viejo in OUT.glob(f"{img}-*.webp"): viejo.unlink()
        im = Image.open(ESC / f"{img}.webp").convert("RGB"); W, H = im.size
        datos[img] = []
        for n, cajas in enumerate(objetos):
            m = mascara(im, cajas)
            if not m.any(): print("VACÍO", img, n); continue
            filas = np.where(m.any(1))[0]
            base = min(1.0, (filas.max() + 1) / H)
            a = Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.8))
            pieza = im.convert("RGBA"); pieza.putalpha(a)
            x0, y0, x1, y1 = a.getbbox()
            pieza.crop((x0, y0, x1, y1)).save(OUT / f"{img}-{n + 1}.webp", "WEBP", quality=90, method=6)
            datos[img].append({"src": f"modules/{MOD}/assets/primer-plano/{img}-{n + 1}.webp", "x": x0 / W, "y": y0 / H, "w": (x1 - x0) / W,
                               "h": (y1 - y0) / H, "base": round(base, 4)})
            print("recorte", f"{img}-{n + 1}", f"{m.mean() * 100:.1f} %", f"base {base:.3f}", flush=True)
        json.dump(datos, open(js, "w"), ensure_ascii=False, indent=1)   # tras cada escena: un corte no deja el json desfasado


def prueba(carpeta, solo=None):
    """Fondo + figuras detrás (pies un poco por encima de la base) de cada objeto, ordenadas con los objetos por altura de
    pies / base, como hace el módulo en Foundry. A la derecha, los recortes sobre verde."""
    out = Path(carpeta); out.mkdir(parents=True, exist_ok=True)
    figs = []
    for n in ("zahra", "khaem", "neset", "seneb", "iru"):
        f = Image.open(R / "assets" / "characters" / f"{n}-token.webp").convert("RGBA")
        figs.append(f.crop(f.getchannel("A").point(lambda v: 255 if v > 20 else 0).getbbox()))
    todos = json.loads((R / "content" / "primer-plano.json").read_text())
    for img in PRIMER_PLANO:
        if solo and img not in solo: continue
        bg = Image.open(ESC / f"{img}.webp").convert("RGBA"); W, H = bg.size
        pieza = lambda p: Image.open(R / p["src"].removeprefix(f"modules/{MOD}/")).convert("RGBA")
        puntos = [(p["x"] + p["w"] / 2, p["base"] - 0.04) for p in todos[img] if p["base"] < 0.99]
        capas = [(p["base"], 0, p) for p in todos[img]] + [(y, 1, (x, y, k)) for k, (x, y) in enumerate(sorted(puntos, key=lambda a: a[1]))]
        verde = Image.new("RGBA", (W, H), (90, 140, 90, 255))
        eye = STAGE.get(img, {}).get("eye", 0.3)
        for _e, tipo, v in sorted(capas, key=lambda c: (c[0], c[1])):   # empate: la ficha encima, como en Foundry
            if tipo == 0:
                pos = (round(v["x"] * W), round(v["y"] * H)); bg.alpha_composite(pieza(v), pos); verde.alpha_composite(pieza(v), pos)
            else:
                x, y, k = v; f = figs[k % len(figs)]; h = max(10, round((y - eye) * H * 1.1)); w = round(f.width * h / f.height)
                bg.alpha_composite(f.resize((w, h)), (round(x * W - w / 2), round(y * H - h)))
        hoja = Image.new("RGB", (1920, 540)); hoja.paste(bg.convert("RGB").resize((960, 540)), (0, 0)); hoja.paste(verde.convert("RGB").resize((960, 540)), (960, 0))
        hoja.save(out / f"{img}.jpg", quality=82)


if __name__ == "__main__":
    accion = sys.argv[1]
    if accion == "recorte": recorte(sys.argv[2].split(",") if len(sys.argv) > 2 else None)
    else: prueba(sys.argv[2], sys.argv[3].split(",") if len(sys.argv) > 3 else None)
