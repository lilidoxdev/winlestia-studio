"""python images.py <prises> <03-visuels> : originaux intacts, exports retouches, couverture, galerie."""
import os, shutil, sys
from PIL import Image
from retouche import nettoie
P, V = sys.argv[1:3]
for d in ('originaux', 'exports', 'galerie'): os.makedirs(f'{V}/{d}', exist_ok=True)
L = [('01-bureau-bleu', 'dash-teal'), ('02-bureau-corail', 'dash-coral'), ('03-dock-apercu', 'dock-apercu'), ('04-recherche-faute', 'recherche-faute'),
     ('05-files-apercu', 'files-apercu'), ('06-files-deux-dossiers', 'files-double'), ('07-renommage', 'renommer-saisie'), ('08-texte-colle', 'ocr-5'),
     ('09-reglage-du-verre', 'reglages-verre'), ('10-raccourcis', 'reglages-raccourcis'), ('11-selection-du-texte', 'ocr-3')]
I = {}
for n, s in L:
    shutil.copy(f'{P}/{s}.png', f'{V}/originaux/{n}.png')
    im = nettoie(Image.open(f'{P}/{s}.png').convert('RGB')) if s != 'ocr-3' else Image.open(f'{P}/{s}.png').convert('RGB')
    if s == 'ocr-3': nettoie(im)
    im.save(f'{V}/exports/{n}.png', optimize=True); I[n] = im
# Couverture : le meme bureau, les deux fonds, separes par une diagonale.
a, b = I['01-bureau-bleu'], I['02-bureau-corail']; m = Image.new('L', a.size); px = Image.new('L', (3840, 2160))
from PIL import ImageDraw
ImageDraw.Draw(px).polygon([(2120, 0), (3840, 0), (3840, 2160), (1720, 2160)], fill=255); m = px.resize(a.size, Image.LANCZOS)
c = Image.composite(b, a, m); d = Image.new('RGBA', (3840, 2160)); ImageDraw.Draw(d).line([(2120, 0), (1720, 2160)], fill='white', width=8)
d = d.resize(a.size, Image.LANCZOS); c.paste(d, (0, 0), d); c.save(f'{V}/exports/00-couverture.png', optimize=True)
# Details recadres au 16:9 pour rester lisibles sur telephone.
R = {'01-couverture': (c, None), '02-recherche': (I['04-recherche-faute'], (480, 0, 1440, 540)), '03-dock': (I['03-dock-apercu'], (560, 540, 1520, 1080)),
     '04-files': (I['05-files-apercu'], (320, 110, 1520, 785)), '05-renommage': (I['07-renommage'], (400, 110, 1536, 749)), '06-texte-colle': (I['08-texte-colle'], (500, 165, 1580, 772))}
for n, (im, r) in R.items(): (im.crop(r) if r else im).resize((1920, 1080), Image.LANCZOS).save(f'{V}/galerie/{n}.png', optimize=True)
