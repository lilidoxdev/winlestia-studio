"""Montage Winlestia 2.0. python montage.py <prises> <sortie>
Lit montage.json : chaque version est une liste de plans {src, de, a, zoom, texte}.
zoom = [[t, echelle, cx, cy], ...], t en secondes depuis le debut du plan.
Les prises gardent leur vitesse. Export 60 i/s : les images sources (30 i/s) sont doublees, seuls les recadrages sont en 60."""
import json, subprocess, sys, os
from retouche import nettoie
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H, FPS = 1920, 1080, 60
P, O = sys.argv[1], sys.argv[2]
os.makedirs(O, exist_ok=True)
def police(t, gras=False):
    for f in (['/usr/share/fonts/opentype/inter/Inter-SemiBold.otf', '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 'C:/Windows/Fonts/segoeuib.ttf'] if gras
              else ['/usr/share/fonts/opentype/inter/Inter-Medium.otf', '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 'C:/Windows/Fonts/segoeui.ttf']):
        if os.path.exists(f): return ImageFont.truetype(f, t)
def lisse(x): x = max(0, min(1, x)); return x * x * (3 - 2 * x)
def cadre(z, t):
    if t <= z[0][0]: return z[0][1:]
    for a, b in zip(z, z[1:]):
        if t < b[0]:
            k = lisse((t - a[0]) / (b[0] - a[0])); return [u + (v - u) * k for u, v in zip(a[1:], b[1:])]
    return z[-1][1:]
def recadre(im, e, cx, cy):
    if e <= 1.001: return im
    w, h = W / e, H / e; x = min(max(cx - w / 2, 0), W - w); y = min(max(cy - h / 2, 0), H - h)
    return im.resize((W, H), Image.BICUBIC, box=(x, y, x + w, y + h))
def etiquette(txt):
    f = police(46, True); l = f.getlength(txt); im = Image.new('RGBA', (int(l) + 72, 96))
    d = ImageDraw.Draw(im); d.rounded_rectangle((0, 0, im.width - 1, 95), 26, fill=(12, 18, 24, 232))
    d.text((36, 48), txt, font=f, fill='white', anchor='lm'); return im
def pose(im, et, a, coin):
    if a <= 0: return im
    if a < 1: et = et.copy(); et.putalpha(et.getchannel('A').point(lambda v: int(v * a)))
    x, y = {'bas': (56, H - 96 - 56), 'haut': (56, 56), 'centre': ((W - et.width) // 2, 56)}[coin]
    im.paste(et, (x, y), et); return im
def images(src, de, a):
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', f'{P}/{src}', '-ss', str(de), '-t', str(a - de), '-vf', 'fps=30', '-pix_fmt', 'rgb24', '-f', 'rawvideo', '-'], stdout=subprocess.PIPE)
    while len(b := p.stdout.read(W * H * 3)) == W * H * 3: yield nettoie(Image.frombytes('RGB', (W, H), b))
def fin(fond, lignes, t):
    a = lisse(t / .5); base = Image.blend(fond, Image.blend(fond.filter(ImageFilter.GaussianBlur(24)), Image.new('RGB', (W, H), (8, 14, 20)), .72), a)
    c = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(c); y = H / 2 - 70 * (len(lignes) - 1) / 2 - 20
    for i, l in enumerate(lignes):
        k = int(255 * lisse((t - .35 - i * .18) / .45)); d.text((W / 2, y), l, font=police(104 if i == 0 else 46, i == 0), fill=(255, 255, 255, k), anchor='mm'); y += 110 if i == 0 else 76
    base.paste(c, (0, 0), c); return base
for nom, v in json.load(open('montage.json', encoding='utf-8')).items():
    sortie = f'{O}/{nom}.mp4'
    e = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-an', '-c:v', 'libx264', '-preset', 'slow', '-crf', '17', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-vf', 'scale=out_color_matrix=bt709:out_range=tv', '-movflags', '+faststart', sortie], stdin=subprocess.PIPE)
    dern, n = None, 0
    for s in v['plans']:
        z = s.get('zoom') or [[0, 1, 960, 540]]; et = etiquette(s['texte']) if s.get('texte') else None; d = s['a'] - s['de']; prec = dern
        t0, t1 = s.get('quand', [0.25, d - .15])
        for i, im in enumerate(images(s['src'], s['de'], s['a'])):
            for j in (0, 1):
                t = (i * 2 + j) / FPS; r = recadre(im, *cadre(z, t)); r = r.copy() if r is im else r
                nu = r
                if prec is not None and t < .2: r = Image.blend(prec, r, lisse(t / .2))   # fondu court entre deux plans
                if et: nu = r.copy(); r = pose(r, et, min(lisse((t - t0) / .25), lisse((t1 - t) / .25)), s.get('coin', 'bas'))
                e.stdin.write(r.tobytes()); n += 1
        dern = nu
    for i in range(int(v.get('duree_fin', 0) * FPS)): e.stdin.write(fin(dern, v['fin'], i / FPS).tobytes()); n += 1
    e.stdin.close(); print(nom, 'code', e.wait(), round(n / FPS, 2), 's', flush=True)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', sortie, '-vf', 'fps=1,scale=480:-1,tile=5x12', '-frames:v', '1', f'{O}/{nom}-planche.jpg'])
