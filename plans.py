"""Ecrit montage.json. Les instants viennent de temps.py ; decalages mesures sur chaque prise."""
import json
def p(src, de, a, texte=None, zoom=None, **k):
    d = dict(src=src + '.mp4', de=de, a=a, **k)
    if texte: d['texte'] = texte
    if zoom: d['zoom'] = zoom
    return d
LIEN = 'github.com/lilidoxdev/winlestia'
FIN = ['Winlestia 2.0', 'Free and open source for Windows 11']
fond = p('t1-fond', 3.1, 8.5, 'Same desktop. New wallpaper.')
dock = p('t2-dock', 9.2, 13.8, 'Ctrl+F1 opens the dashboard.', [[0, 1, 960, 540], [1.2, 1, 960, 540], [2.2, 1.3, 960, 300]])
cherche = p('t3-recherche', 2.4, 9.6, 'I still misspell app names.', [[.4, 1, 960, 540], [1.4, 1.45, 960, 260], [4.4, 1.45, 960, 260], [5.2, 1, 960, 540]])
apercu = p('t4-files', 2.6, 7.6, 'Preview it.', [[1, 1, 960, 540], [2.2, 1.25, 1000, 500]])
double = p('t4-files', 7.6, 15.6, 'Open both folders.', [[0, 1.25, 1000, 500]])
ocr1 = p('t6-ocr', 4.4, 9.6, 'Copy text from a screenshot.', [[.8, 1, 960, 540], [2, 1.4, 1000, 620]])
ocr2 = p('t6-ocr', 11.8, 20.2, 'Then paste it in a note.', [[0, 1.4, 1000, 620], [1.4, 1.2, 1000, 500], [4, 1.2, 1000, 500], [5.2, 1.4, 1230, 420]])
renomme = p('t8-renommer', 3.2, 11.6, 'Rename a batch. Check the names first.', [[.2, 1, 960, 540], [1.4, 1.3, 960, 500], [5, 1.3, 960, 500], [6.4, 1, 960, 540]])
large = p('t1-fond', 14.0, 17.6)
json.dump({
    'winlestia-2-demo': dict(plans=[fond, dock, cherche, apercu, double, ocr1, ocr2, renomme, large], fin=FIN + [LIEN], duree_fin=4),
    'winlestia-2-demo-sans-lien': dict(plans=[fond, dock, cherche, apercu, double, ocr1, ocr2, renomme, large], fin=FIN, duree_fin=4),
    'winlestia-2-courte': dict(plans=[p('t1-fond', 3.5, 7.1, 'Same desktop. New wallpaper.'), dict(cherche, de=3.2, a=9.0, zoom=[[0, 1.45, 960, 260], [3.4, 1.45, 960, 260], [4.2, 1, 960, 540]]), dict(double, de=7.0, a=13.8)], fin=FIN, duree_fin=2.6),
    'boucle-fond': dict(plans=[p('t1-fond', 2.6, 12.1)]),
    'boucle-recherche': dict(plans=[p('t3-recherche', 2.4, 9.8, None, [[0, 1.3, 960, 300], [4.6, 1.3, 960, 300], [5.4, 1, 960, 540]])]),
}, open('montage.json', 'w', encoding='utf-8'), indent=1)
