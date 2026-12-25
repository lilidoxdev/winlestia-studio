from stage import *
import json, os, sys
T1, C1 = r'C:\Demo\teal-dunes.png', r'C:\Demo\coral-dunes.png'
LC = r'C:\Demo\Lantern Cafe'
def wall(p): cli('wallpaper', p, '--display', '1')
def files(p, *xywh):
    S.Popen([FILES, p]); sleep(7); place('Winlestia Files', *(xywh or (330, 130, 1160, 760))); sleep(1.5)
def etape(nom, f):
    try: f(); log('etape ok', nom)
    except Exception as e: log('ETAPE RATEE', nom, repr(e))

def fond():
    wall(T1); sleep(10); park(); shot('fond-teal')
    with Take('t1-fond', 30): sleep(1); wall(C1); sleep(5); wall(T1); sleep(5); wall(C1); sleep(5)
    shot('fond-coral'); key('ctrl+f1', 3); shot('dash-coral'); key('ctrl+f1', 1.5); wall(T1); sleep(8)
def dock():
    with Take('t2-dock', 30):
        for x in (657, 729, 818, 860, 1053, 1237): move(x, 1034, .7); sleep(.45)
        move(960, 700, .6); sleep(.5); key('ctrl+f1'); sleep(3.5)
        shot('dash-teal'); key('ctrl+f1'); sleep(1.5)
    move(860, 1034); sleep(1.2); shot('dock-survol'); park()
def recherche():
    with Take('t3-recherche', 30):
        sleep(.5); key('ctrl+f2'); sleep(1.2); write('notpad', .17); sleep(1.5); shot('recherche-faute'); key('enter'); sleep(4)
    shot('recherche-ouvert'); key('alt+f4', 1.5)
def dossiers():
    files(LC)
    with Take('t4-files', 30):
        sleep(.5); click(690, 515); sleep(1); key('alt+p'); sleep(3); shot('files-apercu')
        key('f6'); sleep(2.5); move(1200, 395); click(1200, 395, n=2); sleep(3); shot('files-double')
    key('f6', 1); shot('files-apres'); key('alt+f4', 1)
    files(LC + r'\Photos'); click(700, 355); key('ctrl+a', 1); key('f2', 2.5); shot('files-renommer'); key('esc', 1); key('alt+f4', 1)
def reglages():
    with Take('t5-reglages', 30):
        sleep(.5); key('win+alt+s'); sleep(3); drag(853, 543, 1060, 543, 2.2); sleep(2.5); shot('reglages-verre'); park(); sleep(1)
    click(730, 207); sleep(2.5); shot('reglages-raccourcis'); key('esc', 1); key('esc', 1)
def fonds():
    key('ctrl+alt+w', 5); shot('fonds'); key('right', 2); shot('fonds-2'); key('esc', 2)
def vu():
    try: affiche(); return True
    except ValueError: return False
def ocr():
    p = os.path.expandvars(r'%LOCALAPPDATA%\Panneaux\preferences-glass.json')
    S.run('taskkill /f /im Winlestia.exe & taskkill /f /im pythonw.exe', shell=True, capture_output=True); sleep(3)
    o = json.load(open(p, encoding='utf-8-sig')); o['DockAutoHide'] = True; json.dump(o, open(p, 'w', encoding='utf-8'))
    exe = ROOT + r'\Glass-v5\Winlestia.exe'
    S.Popen([exe, '--qt-shell', '--show'], cwd=os.path.dirname(exe)); sleep(45)
    S.Popen('notepad.exe'); sleep(3); place('Notepad', 1206, 200, 336, 460)
    files(LC, 40, 200, 1160, 760); shot('ocr-0'); click(400, 505); sleep(1); key('alt+p', 3) if not vu() else 0; shot('ocr-1')
    cli('panel', 'palette'); sleep(2); key('esc', 1)
def affiche():
    from PIL import ImageGrab
    im = ImageGrab.grab().convert('RGB').crop((860, 180, 1240, 960)); w, h = im.size; px = im.load()
    pts = [(x, y) for x in range(0, w, 2) for y in range(0, h, 2) if abs(px[x, y][0] - 139) < 14 and abs(px[x, y][1] - 50) < 14 and abs(px[x, y][2] - 70) < 14]
    b = (min(p[0] for p in pts) + 860, min(p[1] for p in pts) + 180, max(p[0] for p in pts) + 860, max(p[1] for p in pts) + 180)
    log('affiche', b); return b
def ocr2():
    x1, y1, x2, y2 = affiche(); h = y2 - y1
    a, b, c, d = x1 + 8, y1 + int(h * .565), x2 - 8, y1 + int(h * .86)
    with Take('t6-ocr', 30):
        sleep(1); key('ctrl+f3'); sleep(3); drag(a, b, c, d, 1.4); sleep(2); shot('ocr-3')
        click((a + c) // 2 - 19, d + 106, 1); sleep(3.5); shot('ocr-4')
        click(1360, 420, .8); sleep(.5); key('ctrl+v'); sleep(3); shot('ocr-5')
def survol():
    files(LC); move(917, 1034, .6); sleep(3); shot('dock-apercu')
    with Take('t7-dock', 30): move(960, 760, .4); sleep(.5); move(700, 1034, .7); sleep(.6); move(917, 1034, .9); sleep(4)
    park(); key('alt+f4', 1)
def renommer():
    files(LC + r'\Photos'); click(700, 355); key('ctrl+a', 1); key('f2', 2.5)
    with Take('t8-renommer', 30):
        sleep(.5); write('IMG_', .16); sleep(.8); key('tab', .5); write('opening-day-', .12); sleep(2); shot('renommer-saisie')
        click(1318, 838 + 10, .8); sleep(3.5); shot('renommer-fini')
    key('alt+f4', 1)
click(1105, 633); sleep(2)
# La machine ouvre parfois une fenetre Windows sur le fichier d'echange : on la ferme avant de filmer.
for t in ('System Properties', 'Performance Options', 'Virtual Memory'): S.run(['taskkill', '/f', '/fi', 'WINDOWTITLE eq ' + t], capture_output=True)
S.run('taskkill /f /im SystemPropertiesPerformance.exe & taskkill /f /im SystemPropertiesAdvanced.exe', shell=True, capture_output=True)
# Dates distinctes : l'ordre des fichiers reste le meme a chaque tournage.
import time
for i, n in enumerate(('Poster draft.png', 'Print files.zip', 'Brief.txt')): m = time.time() - 900 - 5400 * i; os.utime(LC + '\\' + n, (m, m))
for i, n in enumerate(sorted(os.listdir(LC + r'\Photos'))): m = time.time() - 7200 - 60 * i; os.utime(LC + '\\Photos\\' + n, (m, m))
sleep(1); log('fenetres', windows())
for n in (sys.argv[1:] or ['fond', 'dock', 'recherche', 'dossiers', 'reglages', 'survol', 'renommer', 'ocr', 'ocr2']): etape(n, globals()[n])
