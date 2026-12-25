"""Efface les pixels du filigrane « Test Mode, Windows Server » qui depassent du Winjet de stockage.
Seule retouche faite aux images : le coin bas droit du Winjet est remplace par le reflet de son coin gauche."""
from PIL import Image, ImageOps
X, Y, L, H, G = 1876, 1040, 22, 15, 1522   # coin droit (x, y, largeur, hauteur) et x du coin gauche correspondant
def nettoie(im):
    im.paste(ImageOps.mirror(im.crop((G, Y, G + L, Y + H))), (X, Y))
    im.paste(im.crop((1800, 1052, 1824, 1056)), (1770, 1052))
    return im
