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
def ocr():
    p = os.path.expandvars(r'%LOCALAPPDATA%\Panneaux\preferences-glass.json')
    S.run('taskkill /f /im Winlestia.exe & taskkill /f /im pythonw.exe', shell=True, capture_output=True); sleep(3)
    o = json.load(open(p, encoding='utf-8-sig')); o['DockAutoHide'] = True; json.dump(o, open(p, 'w', encoding='utf-8'))
    exe = ROOT + r'\Glass-v5\Winlestia.exe'
    S.Popen([exe, '--qt-shell', '--show'], cwd=os.path.dirname(exe)); sleep(45)
    S.Popen('notepad.exe'); sleep(3); place('Notepad', 1000, 200, 480, 420)
    files(LC, 40, 200, 940, 700); shot('ocr-0'); click(400, 505); sleep(1); key('alt+p', 3); shot('ocr-1')
    cli('panel', 'palette'); sleep(2); key('esc', 1)
def ocr2():
    with Take('t6-ocr', 30):
        sleep(.5); key('ctrl+f3'); sleep(4); shot('ocr-2'); drag(700, 480, 960, 620, 1.6); sleep(3); shot('ocr-3')
        key('esc'); sleep(1.5)
    shot('ocr-4'); cli('ocr'); sleep(4); shot('ocr-5'); key('esc', 1)
click(1105, 633); sleep(2)
for n in (sys.argv[1:] or ['fond', 'dock', 'recherche', 'dossiers', 'reglages', 'fonds', 'ocr', 'ocr2']): etape(n, globals()[n])
