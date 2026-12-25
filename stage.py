"""Outils de tournage : souris, clavier, captures et enregistrement. Aucune image n'est retouchée ici."""
import ctypes as C, os, subprocess as S, time
from ctypes import wintypes as T
from PIL import ImageGrab
u = C.windll.user32
u.SetProcessDpiAwarenessContext(C.c_void_p(-4))
ROOT, OUT = os.environ['WL_ROOT'], os.environ['WL_OUT']
CLI = ROOT + r'\Glass-v5\cli\winlestia.exe'
FILES = ROOT + r'\Glass-v5\Winlestia.Files.exe'
VK = dict(win=0x5B, ctrl=0x11, alt=0x12, shift=0x10, esc=0x1B, enter=0x0D, space=0x20, tab=9, up=0x26, down=0x28, left=0x25,
          right=0x27, back=8, home=0x24, end=0x23, delete=0x2E, **{f'f{i}': 0x6F + i for i in range(1, 13)})


class KI(C.Structure):
    _fields_ = [('vk', T.WORD), ('scan', T.WORD), ('flags', T.DWORD), ('time', T.DWORD), ('extra', C.c_size_t)]


class U(C.Union):
    _fields_ = [('ki', KI), ('pad', C.c_byte * 32)]


class IN(C.Structure):
    _fields_ = [('type', T.DWORD), ('u', U)]


def _key(vk=0, scan=0, flags=0):
    i = IN(1, U(ki=KI(vk, scan, flags, 0, 0)))
    u.SendInput(1, C.byref(i), C.sizeof(IN))


def log(*a):
    print(time.strftime('%H:%M:%S'), *a, flush=True)


def sleep(s):
    time.sleep(s)


def key(combo, wait=.4):
    ks = [VK.get(k) or ord(k.upper()) for k in combo.split('+')]
    for k in ks:
        _key(k, u.MapVirtualKeyW(k, 0), 0)
        time.sleep(.03)
    for k in reversed(ks):
        _key(k, u.MapVirtualKeyW(k, 0), 2)
        time.sleep(.02)
    time.sleep(wait)


def write(text, pace=.09):
    for c in text:
        _key(0, ord(c), 4)
        _key(0, ord(c), 6)
        time.sleep(pace)


def move(x, y, dur=.6):
    p = T.POINT()
    u.GetCursorPos(C.byref(p))
    t0 = time.perf_counter()
    while True:
        t = min(1, (time.perf_counter() - t0) / max(dur, .001))
        e = t * t * (3 - 2 * t)
        u.SetCursorPos(round(p.x + (x - p.x) * e), round(p.y + (y - p.y) * e))
        if t >= 1:
            return
        time.sleep(1 / 120)


def click(x=None, y=None, dur=.6, n=1, right=False):
    if x is not None:
        move(x, y, dur)
        time.sleep(.12)
    for _ in range(n):
        u.mouse_event(8 if right else 2, 0, 0, 0, 0)
        time.sleep(.05)
        u.mouse_event(16 if right else 4, 0, 0, 0, 0)
        time.sleep(.08)


def drag(x1, y1, x2, y2, dur=1.0):
    move(x1, y1)
    time.sleep(.2)
    u.mouse_event(2, 0, 0, 0, 0)
    time.sleep(.1)
    move(x2, y2, dur)
    time.sleep(.15)
    u.mouse_event(4, 0, 0, 0, 0)


def park():
    move(960, 420, .3)


def shot(name):
    ImageGrab.grab().save(f'{OUT}/{name}.png')
    log('capture', name)


def cli(*a):
    r = S.run([CLI, *a], capture_output=True, text=True, timeout=30)
    log('cli', a, r.returncode, (r.stdout + r.stderr).strip()[:300])


def windows():
    found = []

    def cb(h, _):
        if u.IsWindowVisible(h):
            t, c = C.create_unicode_buffer(120), C.create_unicode_buffer(80)
            u.GetWindowTextW(h, t, 120)
            u.GetClassNameW(h, c, 80)
            r = T.RECT()
            u.GetWindowRect(h, C.byref(r))
            if t.value and r.right - r.left > 40:
                found.append((h, t.value, c.value, r.left, r.top, r.right - r.left, r.bottom - r.top))
        return True
    u.EnumWindows(C.WINFUNCTYPE(C.c_bool, T.HWND, T.LPARAM)(cb), 0)
    return found


def place(part, x, y, w, h):
    for f in windows():
        if part.lower() in f[1].lower():
            u.ShowWindow(f[0], 9)
            u.SetWindowPos(f[0], 0, x, y, w, h, 0x40)
            u.SetForegroundWindow(f[0])
            return log('place', f)
    log('introuvable', part, [f[1] for f in windows()])


class Take:
    """with Take('nom'): ... enregistre l'écran réel, sans accélération."""

    def __init__(self, name, fps=60, src='gdigrab'):
        self.f, self.fps, self.src = f'{OUT}/{name}.mp4', fps, src

    def __enter__(self):
        if self.src == 'ddagrab':
            i = ['-f', 'lavfi', '-i', f'ddagrab=framerate={self.fps},hwdownload,format=bgra']
        else:
            i = ['-f', 'gdigrab', '-framerate', str(self.fps), '-i', 'desktop']
        self.p = S.Popen(['ffmpeg', '-hide_banner', '-loglevel', 'warning', '-y', *i, '-c:v', 'libx264', '-preset', 'ultrafast',
                          '-crf', '12', '-pix_fmt', 'yuv420p', self.f], stdin=S.PIPE)
        time.sleep(2)
        return self

    def __exit__(self, *_):
        time.sleep(.6)
        try:
            self.p.communicate(b'q', timeout=30)
        except Exception as e:
            log('arret ffmpeg', e)
            self.p.kill()
        d = S.run(['ffmpeg', '-hide_banner', '-i', self.f, '-vf', 'mpdecimate=hi=64:lo=32:frac=0.0005', '-f', 'null', '-'],
                  capture_output=True, text=True).stderr
        n = S.run(['ffprobe', '-v', 'error', '-show_entries', 'stream=nb_frames,duration,avg_frame_rate', '-of', 'csv=p=0', self.f],
                  capture_output=True, text=True).stdout.strip()
        log('prise', self.f, n, 'images distinctes', [x for x in d.split('\n')[-4:] if 'frame=' in x][-1:])
