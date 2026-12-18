#!/usr/bin/env python3
"""Revisión visual del suelo de cada escena (content/stage.json): horizonte, suelo pisable (walk), planos elevados (planes)
y siluetas de 1,75 m con la altura que les dará MR- Dirección: (pies − horizonte) × k × alto.

  python3 tools/suelo.py coronacion [más escenas]   → docs/previews/suelo/<escena>.jpg
  python3 tools/suelo.py --rejilla coronacion        → la misma imagen con rejilla de décimas para leer coordenadas
"""
import json, sys
from pathlib import Path
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'docs/previews/suelo'


def inside(q, x, y):
    c = False
    for i in range(len(q)):
        (xi, yi), (xj, yj) = q[i], q[i - 1]
        if (yi > y) != (yj > y) and x < (xj - xi) * (y - yi) / (yj - yi) + xi:
            c = not c
    return c


def height(st, x, y):
    """Como rawHeight de MR- Dirección: un plano con h fija la altura; con k, (pies − horizonte) × k."""
    for p in st.get('planes', []):
        if inside(p['quad'], x, y):
            return p['h'] if p.get('h') else max(0, (y - st['eye']) * p['k'])
    return max(0, (y - st['eye']) * st.get('k', 1))


def walkable(st, x, y):
    polys = st.get('walk', []) + [p['quad'] for p in st.get('planes', [])]
    return not st.get('walk') or any(inside(q, x, y) for q in polys)


def render(slug, grid=False):
    st = json.loads((ROOT / 'content/stage.json').read_text())[slug]
    im = Image.open(ROOT / f'assets/scenes/{slug}.webp').convert('RGB')
    W, H = 1280, round(1280 * im.height / im.width)
    im = im.resize((W, H))
    ov = Image.new('RGBA', im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    P = lambda q: [(x * W, y * H) for x, y in q]
    for q in st.get('walk', []):
        d.polygon(P(q), fill=(90, 220, 90, 55), outline=(90, 255, 90, 220))
    for i, p in enumerate(st.get('planes', [])):
        d.polygon(P(p['quad']), fill=(80, 200, 255, 60), outline=(80, 200, 255, 255))
        cx = sum(x for x, _ in p['quad']) / len(p['quad']) * W
        cy = sum(y for _, y in p['quad']) / len(p['quad']) * H
        d.text((cx - 20, cy - 6), f"P{i + 1} " + (f"h={p['h']}" if p.get('h') else f"k={p.get('k')}"), fill=(255, 255, 255, 255))
    eye = st['eye']
    d.line([(0, eye * H), (W, eye * H)], fill=(0, 255, 255, 200), width=1)
    if grid:
        for t in range(1, 20):
            c = (255, 255, 255, 110 if t % 2 == 0 else 45)
            d.line([(t * W / 20, 0), (t * W / 20, H)], fill=c)
            d.line([(0, t * H / 20), (W, t * H / 20)], fill=c)
            if t % 2 == 0:
                d.text((t * W / 20 + 2, 2), f'.{t // 2}', fill=(255, 255, 0, 255))
                d.text((2, t * H / 20 + 2), f'.{t // 2}', fill=(255, 255, 0, 255))
    # Siluetas de prueba: en cada punto de colocación y en el centro de cada plano, una persona con la altura que le dará Dirección.
    pts = [tuple(a) for a in st.get('anchors', [])] + [(sum(x for x, _ in p['quad']) / len(p['quad']), sum(y for _, y in p['quad']) / len(p['quad'])) for p in st.get('planes', [])]
    for gx, gy in sorted(pts, key=lambda t: t[1]):
        h = height(st, gx, gy) * H
        if h < 4:
            continue
        x, y = gx * W, gy * H
        w = h * .24
        d.rounded_rectangle([x - w / 2, y - h * .85, x + w / 2, y], radius=w / 3, fill=(255, 60, 60, 110), outline=(255, 200, 200, 255), width=2)
        d.ellipse([x - w * .38, y - h, x + w * .38, y - h * .84], fill=(255, 60, 60, 160), outline=(255, 200, 200, 255), width=2)
    for x, y in st.get('anchors', []):
        d.ellipse([x * W - 5, y * H - 5, x * W + 5, y * H + 5], fill=(255, 230, 0, 255), outline=(0, 0, 0, 255))
    out = Image.alpha_composite(im.convert('RGBA'), ov).convert('RGB')
    OUT.mkdir(parents=True, exist_ok=True)
    f = OUT / f'{slug}{"-rejilla" if grid else ""}.jpg'
    out.save(f, quality=82)
    print(f)


if __name__ == '__main__':
    args = sys.argv[1:]
    grid = '--rejilla' in args
    for s in [a for a in args if not a.startswith('--')]:
        render(s, grid)
