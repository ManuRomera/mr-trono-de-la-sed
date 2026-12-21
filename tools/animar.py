"""Variantes de ánimo animadas con Google Flow («Animar imagen»), método de mr-reinado-del-terror.
1) python3 tools/animar.py refs      -> art/flow/ref-<clave>-<ánimo>.png (la variante sobre verde liso, 9:16) y art/flow/prompts.json
2) en Flow: Fotogramas, Inicio = Fin = la referencia, el prompt, 9:16, 720p, 4 s; descargar el mp4
3) python3 tools/animar.py webm <clave> <ánimo> <mp4>
   -> quita el verde, lo cuadra con la variante fija (misma escala, pies y centro), marca en el pie, bucle de ida y vuelta
   -> assets/animos/<clave>-<ánimo>.webm (VP9 con alfa); el mp4 se guarda en art/flow/
content.py usa la .webm cuando existe y la .webp si no."""
import json, shutil, subprocess, sys, tempfile
from pathlib import Path
import numpy as np
from PIL import Image

R = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(R / "tools")); sys.path.insert(0, "/Volumes/Datos_Dock/FoundryVTT/Trabajo LOGO/marca")
from animos import VARIANTES, ruta  # noqa: E402
FLOW = R / "art" / "flow"
VERDE = (0, 177, 64)
BASE = ("Locked-off static camera, no zoom, no pan, no cut. The flat solid green background stays perfectly uniform. The character stays in place "
        "with the feet planted, the whole body always in frame, same size. Subtle, slow, natural idle motion: {m}. No new objects, no text. "
        "No smoke, no mist, no dust, no sparks, no particles; any weapon stays still and is never used.")
MOV = {"combate": "on guard and ready, steady breathing, the weapon or hands held still and firm, alert eyes, a slight shift of weight, cloth moving gently",
       "investigacion": "reading the papyrus closely, eyes scanning the text, small head movements, fingers adjusting the scroll, calm breathing",
       "herido": "exhausted and in pain, heavy breathing, swaying slightly, holding the side",
       "alegre": "smiling warmly, a soft laugh, relaxed shoulders, gentle breathing",
       "poder": "the glow pulses softly, robes and hair sway gently as in a faint breeze, focused expression"}
POR = {("sombra-chacal", "combate"): "a shadow jackal ready to pounce, breathing, ragged dark cloth rippling gently, eyes fixed",
       ("sombra-chacal", "poder"): "the black shadow pool ripples slowly, the glowing eyes blink",
       ("borrado", "poder"): "the half-faded body sways gently, the faint hieroglyphs glow and dim softly",
       **{(k, "herido"): "weak and drained, swaying slightly, a hand on the chest, slow breathing" for k in ("hori", "paser", "tamerit", "kasa", "beset", "dedi", "henut")}}


def prompt(clave, animo): return BASE.format(m=POR.get((clave, animo), MOV[animo]))


def ref(clave, animo):
    f = Image.open(R / "art" / "animos" / f"{clave}-{animo}.png").convert("RGBA"); f = f.crop(f.getchannel("A").point(lambda v: 255 if v > 30 else 0).getbbox())
    f = f.resize((round(f.width * 1650 / f.height), 1650), Image.LANCZOS)
    if f.width > 1040: f = f.resize((1040, round(f.height * 1040 / f.width)), Image.LANCZOS)
    c = Image.new("RGBA", (1080, 1920), VERDE + (255,)); c.alpha_composite(f, ((1080 - f.width) // 2, 1920 - 130 - f.height))
    out = FLOW / f"ref-{clave}-{animo}.png"; c.convert("RGB").save(out); return out


def key(a):
    a = a.astype(np.float32); r, g, b = a[..., 0], a[..., 1], a[..., 2]
    al = np.clip(1 - (g - np.maximum(r, b) - 25) / 50, 0, 1)
    a[..., 1] = np.minimum(g, np.maximum(r, b) + 8)  # sin reflejo verde en los bordes
    return Image.fromarray(np.dstack([a, al[..., None] * 255]).clip(0, 255).astype(np.uint8))


def caja(im): return im.getchannel("A").point(lambda v: 255 if v > 8 else 0).getbbox()


def webm(clave, animo, mp4):
    import marca
    with tempfile.TemporaryDirectory() as d:
        subprocess.run(["ffmpeg", "-v", "error", "-i", str(mp4), "-vf", "scale=720:1280:flags=lanczos", f"{d}/%03d.png"], check=True)  # 360p: escalar antes de quitar el verde suaviza el borde
        fs = [key(np.asarray(Image.open(p).convert("RGB"))) for p in sorted(Path(d).glob("*.png"))]
    base = Image.open(R / ruta(clave, animo)); bb, fb = caja(base), caja(fs[0])
    s = (bb[3] - bb[1]) / (fb[3] - fb[1]); dx, dy = round((bb[0] + bb[2]) / 2 - (fb[0] + fb[2]) / 2 * s), round(bb[3] - fb[3] * s)
    def cuadra(f):
        f = f.resize((round(f.width * s), round(f.height * s)), Image.LANCZOS); o = Image.new("RGBA", base.size); o.paste(f, (dx, dy), f); return o
    out = [cuadra(f) for f in fs]; pt = marca.punto_pie(out[0]); out = [marca.discreta(f, *pt, 0.09) for f in out]
    seq = out + out[-2:0:-1]  # ida y vuelta: Flow no acaba exactamente en la postura del principio
    dst = (R / ruta(clave, animo)).with_suffix(".webm")
    with tempfile.TemporaryDirectory() as d:
        for i, f in enumerate(seq): f.save(f"{d}/{i:03d}.png")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", "24", "-i", f"{d}/%03d.png", "-c:v", "libvpx-vp9", "-pix_fmt", "yuva420p",
                        "-crf", "30", "-b:v", "0", "-row-mt", "1", "-an", str(dst)], check=True)
    if mp4.resolve() != (FLOW / f"{clave}-{animo}.mp4").resolve(): shutil.copy(mp4, FLOW / f"{clave}-{animo}.mp4")
    return dst


if __name__ == "__main__":
    orden, *resto = sys.argv[1:]
    FLOW.mkdir(parents=True, exist_ok=True)
    if orden == "refs":
        todos = {f"{k}-{m}": prompt(k, m) for k, ms in VARIANTES.items() for m in ms if (R / "art" / "animos" / f"{k}-{m}.png").exists()}
        for n in todos: ref(*n.rsplit("-", 1))
        (FLOW / "prompts.json").write_text(json.dumps(todos, ensure_ascii=False, indent=1)); print(len(todos), "referencias")
    else:
        clave, animo, mp4 = resto; print(webm(clave, animo, Path(mp4).expanduser()))
