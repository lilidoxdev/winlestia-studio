from stage import *
for f in windows(): log(f)
cli('status'); park(); shot('01-bureau')
for src in ('ddagrab', 'gdigrab'):
    with Take('fond-' + src, src=src):
        cli('wallpaper', r'C:\Demo\teal-dunes.png', '--display', '1'); sleep(5)
        cli('wallpaper', r'C:\Demo\coral-dunes.png', '--display', '1'); sleep(5)
cli('wallpaper', r'C:\Demo\teal-dunes.png', '--display', '1'); sleep(8); shot('02-teal')
move(960, 1040); sleep(1); shot('03-dock'); move(820, 1040); sleep(.8); shot('03-dock2'); park()
key('ctrl+f1'); sleep(4); shot('04-dashboard'); key('esc'); sleep(1.5)
key('win'); sleep(2); shot('05-win'); write('notpad'); sleep(2.5); shot('05-notpad'); key('esc'); key('esc'); sleep(1)
write_ok = None
S.Popen([FILES, r'C:\Demo\Lantern Cafe']); sleep(9); shot('06-files')
for f in windows(): log(f)
key('alt+p'); sleep(2); shot('06-apercu'); key('f6'); sleep(2); shot('06-double')
key('alt+f4'); sleep(1)
key('ctrl+f3'); sleep(3); shot('07-capture'); key('esc'); sleep(1)
key('win+alt+s'); sleep(4); shot('08-reglages'); key('esc')
cli('wallpaper', r'C:\Demo\coral-dunes.png', '--display', '1'); sleep(8); shot('09-coral')
