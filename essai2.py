from stage import *
T1, C1 = r'C:\Demo\teal-dunes.png', r'C:\Demo\coral-dunes.png'
def wall(p): cli('wallpaper', p, '--display', '1')
def seq(n, k=4, d=.7):
    for i in range(k): shot(f'{n}-{i}'); sleep(d)
click(1105, 633); sleep(2)
wall(T1); sleep(10); park(); shot('01-teal')
with Take('v-fond', fps=30):
    sleep(1); wall(C1); sleep(5); wall(T1); sleep(5)
with Take('v-dock', fps=30):
    move(660, 1034, .8); sleep(.6); move(1240, 1034, 2.2); sleep(.5); move(860, 1034, .8); sleep(1.5); park()
move(860, 1034); sleep(1.5); shot('02-dock'); park()
with Take('v-dash', fps=30):
    key('ctrl+f1'); sleep(3); click(1047, 55); sleep(2); shot('03-perf'); key('ctrl+f1'); sleep(1.5)
with Take('v-palette', fps=30):
    key('ctrl+f2'); sleep(1.5); shot('04-palette'); write('notpad', .14); sleep(1.5); shot('04-faute'); key('enter'); sleep(3)
shot('04-ouvert'); log(*windows()[:4]); key('alt+f4'); sleep(1)
S.Popen([FILES, r'C:\Demo\Lantern Cafe']); sleep(7); place('Winlestia Files', 300, 130, 1180, 760); sleep(1); shot('05-files')
click(560, 440); sleep(1); shot('05-clic'); key('alt+p', 1.5); shot('05-apercu'); key('end', 2); shot('05-fin'); key('f6', 2); shot('05-double')
key('f6', 1); key('alt+f4', 1)
key('ctrl+f3', 2); shot('06-zone'); drag(60, 60, 380, 190); sleep(1.5); shot('06-selection'); key('esc', 1); key('esc', 1)
key('win+alt+s', 3); shot('07-reglages'); key('esc', 1)
key('ctrl+shift+4', 1); key('win+alt+w', 3); shot('08-fonds'); key('esc', 1)
key('win+alt+v', 2); shot('09-vues'); key('esc', 1)
wall(C1); sleep(8); shot('10-coral'); key('ctrl+f1', 3); shot('10-coral-dash'); key('ctrl+f1', 1)
S.Popen([FILES, r'C:\Demo\Lantern Cafe']); sleep(5); shot('10-coral-files'); log(*windows())
