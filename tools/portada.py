"""Portada del mundo (fondo de la pantalla de unirse): la escalinata de Neb-Sekhem con el título en Cinzel. Lleva ya la marca MR
de esquina porque sale de la escena marcada. Uso: python3 tools/portada.py"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R = Path(__file__).resolve().parents[1]
im = Image.open(R / 'assets/scenes/neb-sekhem.webp').convert('RGB').resize((1920, 1080))
W, H = im.size
sombra = Image.new('L', (W, H), 0); d = ImageDraw.Draw(sombra)
for y in range(H // 2):   # degradado arriba para que el título se lea
    d.line((0, y, W, y), fill=int(190 * (1 - y / (H / 2)) ** 1.5))
im = Image.composite(Image.new('RGB', (W, H), (12, 10, 18)), im, sombra)
F = R / 'editorial/fonts/cinzel'
t1 = ImageFont.truetype(str(F / 'CinzelDecorative-Bold.ttf'), 118); t2 = ImageFont.truetype(str(R / 'editorial/fonts/EBGaramond-Italic.ttf'), 46)
capa = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(capa)
for txt, f, y, c in (('El Trono de la Sed', t1, 70, (233, 205, 140)), ('Una campaña para Legend in the Mist', t2, 220, (244, 233, 210))):
    w = d.textlength(txt, font=f); d.text(((W - w) / 2, y), txt, font=f, fill=c + (255,))
halo = capa.getchannel('A').filter(ImageFilter.GaussianBlur(9)).point(lambda v: min(255, v * 2))
im.paste((0, 0, 0), mask=halo); im.paste(capa, mask=capa)
im.save(R / 'assets/portada-mundo.webp', 'WEBP', quality=86)
print('portada ok')
