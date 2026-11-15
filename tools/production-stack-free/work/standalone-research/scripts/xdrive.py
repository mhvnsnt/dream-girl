import sys, time
from Xlib import X, display
from Xlib.ext import xtest
from Xlib import XK
d = display.Display(':77')
def sync(): d.sync()
def move(x,y):
    xtest.fake_input(d, X.MotionNotify, x=x, y=y); sync(); time.sleep(0.15)
def click(x,y,button=1):
    move(x,y)
    xtest.fake_input(d, X.ButtonPress, button); sync(); time.sleep(0.6)
    xtest.fake_input(d, X.ButtonRelease, button); sync(); time.sleep(0.3)
def type_text(s):
    for ch in s:
        ks = XK.string_to_keysym(ch)
        if ks == 0: continue
        kc = d.keysym_to_keycode(ks)
        xtest.fake_input(d, X.KeyPress, kc); sync()
        xtest.fake_input(d, X.KeyRelease, kc); sync()
        time.sleep(0.02)
def key(name):
    ks = XK.string_to_keysym(name)
    kc = d.keysym_to_keycode(ks)
    xtest.fake_input(d, X.KeyPress, kc); sync(); time.sleep(0.1)
    xtest.fake_input(d, X.KeyRelease, kc); sync(); time.sleep(0.2)
def ctrl_key(ch):
    ctrl = d.keysym_to_keycode(XK.string_to_keysym('Control_L'))
    kc = d.keysym_to_keycode(XK.string_to_keysym(ch))
    xtest.fake_input(d, X.KeyPress, ctrl); d.sync()
    xtest.fake_input(d, X.KeyPress, kc); d.sync()
    xtest.fake_input(d, X.KeyRelease, kc); d.sync()
    xtest.fake_input(d, X.KeyRelease, ctrl); d.sync()
    time.sleep(0.3)
if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'click': click(int(sys.argv[2]), int(sys.argv[3]))
    elif cmd == 'move': move(int(sys.argv[2]), int(sys.argv[3]))
    elif cmd == 'type': type_text(' '.join(sys.argv[2:]))
    elif cmd == 'key': key(sys.argv[2])
    elif cmd == 'ctrl': ctrl_key(sys.argv[2])
    print("done", cmd)
