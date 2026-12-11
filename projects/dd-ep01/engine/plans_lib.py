"""helpers for plans"""
import json, sys, copy, re
sys.path.insert(0, 'D:/dd-reels')
from edl import C
from common import zone, norm

SEATL = {'z1', 'z2', 'low', 'two', 'z0', 'low2'}


def big(t0, t1, *lines, z=8): return dict(t0=t0, t1=t1, k='big', p=dict(lines=list(lines)), z=z)
def L(t, y, at, fit=960, maxH=330, c='cream', **kw): return dict(t=t, y=y, at=at, fit=fit, maxH=maxH, c=c, **kw)
def fx(k, t0, t1, z=5, **p): return dict(t0=t0, t1=t1, k=k, p=p, z=z)
def br(t0, t1, src, at, **kw): return (t0, t1, dict(layout='br', src=src, at=at, **kw))
def lay(t0, t1, l, sp=None, **kw): return (t0, t1, dict(layout=l, **({'sp': sp} if sp else {}), **kw))
def blank(t0, t1): return (t0, t1, dict(layout='blank'))


ABS = ('at', 'until', 'strike', 'flip', 'centerAt', 'endAt', 'l2at', 'lat')


def shift(o, t0):
    if isinstance(o, dict):
        return {a: ([round(x - t0, 3) for x in b] if a in ('pulse', 'flips') or (a == 'at' and isinstance(b, list)) else
                    [[round(x[0] - t0, 3)] + x[1:] for x in b] if a in ('upto', 'views', 'keys') else
                    round(b - t0, 3) if a in ABS and isinstance(b, (int, float)) else shift(b, t0)) for a, b in o.items()}
    if isinstance(o, list):
        return [shift(x, t0) for x in o]
    return o


def anchor(d):
    ws = d['words']; nn = [norm(w[2]) for w in ws]
    def T(ph, n=1, end=False):
        toks = [norm(t) for t in ph.split() if norm(t)]; k = 0
        for i in range(len(nn) - len(toks) + 1):
            if nn[i:i + len(toks)] == toks:
                k += 1
                if k == n:
                    return round(ws[i + len(toks) - 1][1] if end else ws[i][0], 2)
        raise ValueError(f'{d["id"]}: no "{ph}" #{n}')
    return T


# b-roll sources (source time, crop) for running footage and test footage
RUN = [dict(src='B', at=a, cx=cx, cy=cy, s=s) for a, cx, cy, s in [(28, 1120, 1700, .62), (45, 1150, 1750, .7), (62, 1150, 1650, .62), (80, 1150, 1800, .8), (96, 1150, 1700, .62), (110, 1180, 2300, .9)]]
FEET = [dict(src='B', at=a, cx=1180, cy=2700, s=1.0, oy=900) for a in (50, 75, 100)]
