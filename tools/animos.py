#!/usr/bin/env python3
"""Variantes de ánimo de las figuras para MR- Dirección (0.17+): la MISMA figura con otro ánimo (método de mr-reinado-del-terror).
Ánimos del Trono (sin «asustado»): combate, investigacion (siempre con papiro), herido, alegre y poder (solo los malos).
gen  → Codex edita el original (art/masters o art/new, adjunto como referencia) y deja art/animos/<clave>-<ánimo>.png
post → la cuadra con su ficha (art/pristine): misma escala de píxel que el original, pies en la misma línea, eje de las piernas;
       marca en el pie → assets/animos/<clave>-<ánimo>.webp
hoja → hoja de control: ficha y variantes sobre verde.
content.py lee VARIANTES y pone la bandera mr-direccion.moods = {ánimo: ruta} en cada actor, y la lista de ánimos del paquete (MOODS).
Uso: python3 tools/animos.py gen|post|hoja [--only clave,clave] [--jobs 3]"""
import argparse, json, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from PIL import Image

R = Path(__file__).resolve().parent.parent
RAW = R / "art" / "animos"
ESTILO = json.loads((R / "docs" / "arte-v14.json").read_text())["estilo"]

# Lista de ánimos del paquete (global.moods de Dirección): id, etiqueta, icono Font Awesome.
MOODS = [{"id": "combate", "label": "Combate", "icon": "hand-fist"},
         {"id": "investigacion", "label": "Investigar", "icon": "scroll"},
         {"id": "herido", "label": "Herido", "icon": "droplet"},
         {"id": "alegre", "label": "Alegre", "icon": "face-smile"},
         {"id": "poder", "label": "Poder", "icon": "hand-sparkles"}]

INV = "absorbed in investigation: holding an unrolled ancient Egyptian papyrus scroll open in both hands and reading it closely, frowning in concentration"
HER = "wounded: limping, one hand pressed to a bleeding side, torn and bloodied linen, face twisted in pain, still standing"
ALE = "relieved and joyful: a broad warm smile, one arm raised in triumph"


# clave → (fuente de referencia, ficha (ruta en assets y en art/pristine), descripción, {ánimo: pose})
def pj(k, quien, combate):
    return (f"art/masters/{k}.png", f"assets/characters/{k}-token.webp", quien,
            {"combate": combate, "investigacion": INV, "herido": HER, "alegre": ALE})


def pnj(k, quien, poses, src=None, tok=None):
    return (src or f"art/masters/npc-{k}.png", tok or f"assets/npc/{k}-token.webp", quien, poses)


VICTIMA = {"herido": "drained and weak: pale and hollow-cheeked, swaying, one hand on the chest as if something had been torn out",
           "alegre": "freed and grateful: a tearful relieved smile, both hands open over the heart"}
FIGURAS = {
    "zahra": pj("zahra", "Zahra, a young scribe-priestess with a covered lamp and writing kit",
                "on guard, holding her small scribe's knife forward in one hand and the covered lamp raised in the other, determined"),
    "khaem": pj("khaem", "Khaem, a tomb escort guard with spear and hardened leather shield",
                "in a fighting stance, feet apart, shield raised and spear levelled forward, grim and determined"),
    "neset": pj("neset", "Neset, a nimble tomb robber with a lantern",
                "crouched and ready, a short dagger held low and forward, lantern swung back, wary"),
    "seneb": pj("seneb", "Seneb, a funerary singer with a travel harp",
                "singing a powerful protective chant, mouth open, the harp held high and plucked forcefully, faint golden glow on the strings"),
    "iru": pj("iru", "Iru, a scholar of inscriptions and seals",
              "tracing a glowing protective hieroglyph in the air with one hand, ceremonial dagger in the other, intent"),
    "neb-sekhem": pnj("neb-sekhem", "Neb-Sekhem, the nameless vampire prince in crimson cloak, gold and black regalia, crown", {
        "combate": "baring long vampire fangs, clawed hands outstretched to seize his prey, eyes glowing red, cloak flaring",
        "poder": "drinking a stolen name: one hand raised, a swirling stream of glowing golden hieroglyphs flowing into his open palm, eyes glowing",
        "herido": "wounded vampire: cracked dry skin crumbling to dust at one shoulder, snarling, dark blood at the mouth",
        "alegre": "a cold triumphant smile, raising a golden goblet as a host at a banquet"}),
    "khety": pnj("khety", "Khety, a priest in a worn red hood who serves the vampire prince", {
        "poder": "officiating a forbidden rite: arms raised over an empty alabaster jar, dark red light rising from it, eyes half closed",
        "investigacion": INV,
        "herido": "captured and hurt: bruised face, hood torn, clutching his notes to his chest"}),
    "serekh": pnj("serekh", "Serekh, a stern priest-agent of the temple in an immaculate dark robe", {
        "investigacion": INV,
        "combate": "commanding with one arm thrust forward and a sacred seal amulet held up, stern and unyielding"}),
    "merit": pnj("merit", "Merit, a veiled ghostly witness in pale linen", {
        "poder": "a spectral apparition: her veil lifting in an unseen wind, pale blue-white light glowing from her body, fine dust swirling",
        "alegre": "at peace at last: a serene gentle smile, hands open, a soft warm light around her"}),
    "tia": pnj("tia", "Tia, an old embalmer with white hair tied with linen", {"investigacion": INV, "herido": HER, "alegre": ALE}),
    "panehsy": pnj("panehsy", "Panehsy, a temple record keeper with ink-stained fingers", {"investigacion": INV, "herido": HER, "alegre": ALE}),
    "nefru": pnj("nefru", "Nefru, a healer with herb-stained hands", {"investigacion": INV, "herido": HER, "alegre": ALE}),
    "henut": pnj("henut", "Henut, a laundress with red work-worn hands", {"herido": VICTIMA["herido"], "alegre": ALE}),
    **{k: pnj(k, f"{k.capitalize()}, a commoner of Muhar whose name was stolen", VICTIMA) for k in ("hori", "paser", "tamerit", "kasa", "beset", "dedi")},
    "pesador": pnj("pesador", "a Weigher: ceremonial guard in black armour with a jackal mask and a scale", {
        "combate": "attacking with a long spear thrust forward, scale hanging from the belt, menacing",
        "poder": "holding up the bronze scale which glows with a cold golden light, pronouncing judgement"},
        "art/new/pesador.png", "assets/npc/pesador-token.webp"),
    "planidera": pnj("planidera", "a Mourner: a woman with eyelids sewn shut with golden thread, long black hair and tattered robes", {
        "poder": "wailing a supernatural lament, head thrown back, golden threads of light streaming from her sewn eyes and open mouth",
        "combate": "lunging forward with long clawed fingers outstretched, hair whipping"},
        "art/new/plañidera.png", "assets/npc/planidera-token.webp"),
    "borrado": pnj("borrado", "an Erased One: a faceless dead commoner wrapped in pale linen", {
        "combate": "reaching forward with both grasping hands to snatch something, leaning in",
        "poder": "fading away: the body half dissolving into drifting dust and faint hieroglyphs that peel off into the air"},
        "art/new/borrado.png", "assets/npc/borrado-token.webp"),
    "custodio": pnj("custodio", "a Court Custodian: an undead guard with a bronze mask, dark linen strips and worn armour", {
        "combate": "striking with his staff weapon raised high, advancing",
        "poder": "the bronze mask glowing with ghostly green light, one hand raised releasing a cold mist"},
        "art/masters/custodio.png", "assets/objects/custodio.webp"),
    "sombra-chacal": pnj("sombra-chacal", "a Jackal Shadow: a jackal made of living shadow and ragged dark cloth", {
        "combate": "leaping to attack, jaws wide open and fangs bared, shadow tendrils flaring",
        "poder": "melting into a pool of black shadow, only the glowing eyes and ears still solid"},
        "art/masters/sombra-chacal.png", "assets/objects/sombra-chacal.webp"),
    "servidor": pnj("servidor", "a Nameless Servant: a faceless veiled servant in white linen carrying a vessel", {
        "combate": "dropping the vessel and reaching forward with both hands to grab, faceless head tilted"},
        "art/masters/servidor.png", "assets/objects/servidor.webp"),
}
VARIANTES = {k: v[3] for k, v in FIGURAS.items()}
ESCALA = {}   # (clave, ánimo) → factor, si Codex dibujó la variante a otra escala en el lienzo (revisar con «hoja»)


def ruta(clave, animo):
    return f"assets/animos/{clave}-{animo}.webp"


def vacio(im):
    """Fracción del lienzo transparente (Codex a veces pinta el fondo en vez de dejar alfa)."""
    if im.mode != "RGBA": return 0.0
    a = im.getchannel("A").resize((128, 128))
    return sum(1 for v in a.getdata() if v < 16) / (128 * 128)


def uno(clave, modelo):
    src, _tok, quien, animos = FIGURAS[clave]
    ref = R / src
    pendientes = {m: d for m, d in animos.items() if not (RAW / f"{clave}-{m}.png").exists()}
    if not pendientes: return f"--  {clave}"
    ancho, alto = Image.open(ref).size
    t0 = time.time(); r = None
    for _ in range(2):
        lista = "\n".join(f"- art/animos/{clave}-{m}.png: {d}." for m, d in pendientes.items())
        prompt = (f"La imagen adjunta es la figura de un personaje: {quien}.\nUsa tu herramienta de generación/edición de imágenes, tomando la "
                  f"imagen adjunta como referencia, para crear {len(pendientes)} variante(s) de ESTE MISMO PERSONAJE: misma cara, mismo pelo, misma "
                  f"ropa, colores, joyas y objetos que ya lleva, mismo estilo pictórico, misma luz, MISMO TAMAÑO Y ENCUADRE en el lienzo (la cabeza a "
                  f"la misma altura y los pies en la misma línea si está de pie). Solo cambia la postura, la expresión y lo que se pide. "
                  f"{ancho}x{alto}, cuerpo entero, fondo totalmente transparente (canal alfa real), sin suelo ni sombra, sin texto. {ESTILO}\n"
                  f"Copia cada PNG que tu herramienta devuelva EN ESTA SESIÓN (su ruta exacta, nunca el más reciente de la carpeta) a:\n{lista}\n"
                  f"No hagas nada más ni toques otros archivos.")
        r = subprocess.run(["codex", "exec", "-m", modelo, "-c", 'model_reasoning_effort="low"', "--skip-git-repo-check", "-s", "workspace-write",
                            "-i", str(ref), "--", prompt], cwd=R, capture_output=True, text=True, timeout=1800, stdin=subprocess.DEVNULL)
        for m in list(pendientes):
            p = RAW / f"{clave}-{m}.png"
            if p.exists() and vacio(Image.open(p)) < 0.12: p.unlink(); print("sin alfa, se repite", clave, m, flush=True)
        pendientes = {m: d for m, d in pendientes.items() if not (RAW / f"{clave}-{m}.png").exists()}
        if not pendientes: return f"OK  {clave} {time.time() - t0:.0f}s"
    return f"ERR {clave} faltan {list(pendientes)} {(r.stdout + r.stderr)[-200:]}".replace("\n", " ")


def figura(im):
    im = im.convert("RGBA")
    return im.crop(im.getchannel("A").point(lambda v: 255 if v > 30 else 0).getbbox())


def eje_piernas(fig):
    """x del centro de masa del tercio bajo (piernas): así una mano o un arma extendidas no desplazan la figura."""
    baja = fig.getchannel("A").crop((0, int(fig.height * .7), fig.width, fig.height))
    col = [sum(baja.crop((i, 0, i + 1, baja.height)).getdata()) for i in range(baja.width)]
    return sum(i * v for i, v in enumerate(col)) / max(1, sum(col))


def cuadra(clave, im, ajuste=1.0):
    """Coloca la variante como está la ficha: escala de píxel original→ficha, mismos pies, mismo eje de piernas."""
    src, tok, _q, _a = FIGURAS[clave]
    lienzo = Image.open(R / "art" / "pristine" / tok).convert("RGBA")
    bb = lienzo.getchannel("A").point(lambda v: 255 if v > 30 else 0).getbbox()
    base = lienzo.crop(bb)
    s = base.height / figura(Image.open(R / src)).height
    fig = figura(im)
    fig = fig.resize((max(1, round(fig.width * s * ajuste)), max(1, round(fig.height * s * ajuste))), Image.LANCZOS)
    out = Image.new("RGBA", lienzo.size, (0, 0, 0, 0))
    out.alpha_composite(fig, (round(bb[0] + eje_piernas(base) - eje_piernas(fig)), bb[3] - fig.height))
    return out


def post(a):
    sys.path.insert(0, "/Volumes/Datos_Dock/FoundryVTT/Trabajo LOGO/marca"); import marca
    (R / "assets" / "animos").mkdir(parents=True, exist_ok=True)
    for clave, animos in VARIANTES.items():
        if a.only and clave not in a.only: continue
        for m in animos:
            p = RAW / f"{clave}-{m}.png"
            if not p.exists(): continue
            out = marca.pie(cuadra(clave, Image.open(p), ESCALA.get((clave, m), 1.0)))
            out.save(R / ruta(clave, m), "WEBP", quality=88, method=6, alpha_quality=95); print("hecho", clave, m)


def hoja(a, W=180):
    filas = [k for k in VARIANTES if not a.only or k in a.only]
    out = Image.new("RGB", (W * 6, W * len(filas)), (70, 110, 70))
    for y, k in enumerate(filas):
        for x, src in enumerate([FIGURAS[k][1]] + [ruta(k, m) for m in VARIANTES[k]]):
            p = R / src
            if p.exists(): im = Image.open(p).convert("RGBA"); im.thumbnail((W, W)); out.paste(im, (x * W, y * W), im)
    out.save(a.salida, quality=82); print(a.salida)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("accion", choices=["gen", "post", "hoja"]); ap.add_argument("--only", type=lambda s: s.split(","))
    ap.add_argument("--jobs", type=int, default=3); ap.add_argument("--modelo", default="gpt-6.1-sol"); ap.add_argument("--salida", default="/tmp/animos.jpg")
    a = ap.parse_args()
    if a.accion == "gen":
        RAW.mkdir(parents=True, exist_ok=True)
        todo = [k for k in VARIANTES if not a.only or k in a.only]
        with ThreadPoolExecutor(a.jobs) as ex:
            for res in ex.map(lambda k: uno(k, a.modelo), todo): print(res, flush=True)
    elif a.accion == "post": post(a)
    else: hoja(a)
