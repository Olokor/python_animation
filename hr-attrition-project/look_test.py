"""look_test.py - test pictures of the cast: DEV_O's character and the robot in class."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import engine as E
from engine import *
from toolkit import *
from lesson import *
import json, props as PR
N = json.load(open(os.path.join(HERE, 'nb.json')))['cm_fair']
class S:                       # stands in for the real timeline: DEV_O is talking
    acted = False
    def talk(self, who, t): return .55 if who == 'TEACHER' else 0
    def speaking(self, who, t): return who == 'TEACHER'
LS = Lesson(S()); LS.points.append((0, 9, (935, 505)))
def board(c, tg):
    chalk(c, 'After balancing', 700, 185, 58, 1, YEL)
    chalk(c, 'alarm quiet', 640, 262, 38, 1, CH); chalk(c, 'alarm rings', 935, 262, 38, 1, CH)
    chalk(c, 'stayed', 340, 370, 42, 1, CH); chalk(c, 'left', 340, 530, 42, 1, CH)
    for k, (v, w, col) in enumerate(((N[0], 'quiet and right', CH), (N[1], 'false alarm', RIPE), (N[2], 'missed', RED), (N[3], 'caught', CYAN))):
        x, y = 500 + k % 2 * 295, 285 + k // 2 * 160
        rr(c, x, y, 280, 145, 12); c.set_source_rgba(*col, 1); c.set_line_width(5); c.stroke()
        chalk(c, str(v), x + 140, y + 80, 74, 1, col); chalk(c, w, x + 140, y + 124, 34, 1, col)
    chalk(c, 'caught %d of %d leavers' % (N[3], N[2] + N[3]), 700, 658, 44, 1, CYAN)
os.makedirs(os.path.join(HERE, 'look'), exist_ok=True)
for name, cam_ in (('class', [W / 2, H / 2, 1, 0, 0]), ('close', [1395, 790, 1.9, 0, 0])):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s); E.TNOW = 1.3; E.CAM[:] = cam_
    classroom2(c, 1.3, board, LS.people(1.3, dict(mood='shocked'), {}), theme='day'); s.write_to_png(os.path.join(HERE, 'look', name + '.png'))
