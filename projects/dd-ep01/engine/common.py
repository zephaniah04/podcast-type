"""Shared: sources, transcripts, phrase anchors, caption fixes."""
import json, re
ROOT = 'D:/dd-reels'
FF = ROOT + '/bin/ffmpeg.exe'
TX = 'I:/podcast-type/.claude/worktrees/video-reel-topics-77058e/projects/dd-ep01/tx'
SRC = {'A': dict(path='D:/dd/IMG_0484.MOV', w=3840, h=2160, wav=ROOT + '/build/full_0484.wav', tx=TX + '/IMG_0484.json'),
       'B': dict(path='D:/dd/IMG_0485.MOV', w=2160, h=3840, wav=ROOT + '/build/full_0485.wav', tx=TX + '/IMG_0485.json')}


def load_words(k):
    out = []
    for s in json.load(open(SRC[k]['tx'], encoding='utf-8')):
        for w in s['w']:
            if w[2].strip():
                out.append([w[0], w[1], w[2].strip()])
    out.sort(key=lambda w: w[0])
    return out


W = {k: load_words(k) for k in SRC}


def norm(x):
    return re.sub(r"[^a-z0-9]", "", x.lower())


N = {k: [norm(w[2]) for w in W[k]] for k in W}


def tsec(h):
    if isinstance(h, (int, float)):
        return float(h)
    p = [float(x) for x in h.split(':')]
    return p[0] * 60 + p[1] if len(p) == 2 else p[0] * 3600 + p[1] * 60 + p[2]


def find(k, phrase, after, before=None):
    toks = [norm(t) for t in phrase.split() if norm(t)]
    n = N[k]
    for i in range(len(n) - len(toks) + 1):
        if W[k][i][0] < after:
            continue
        if before is not None and W[k][i][0] > before:
            break
        if n[i:i + len(toks)] == toks:
            return i, i + len(toks) - 1
    raise ValueError(f'not found {k} "{phrase}" after {after}')


def span(k, hint, a, b):
    """word index range from phrase a (start) to phrase b (end), a searched from hint-6 s."""
    t = tsec(hint)
    i0, _ = find(k, a, t - 6, t + 40)
    _, i1 = find(k, b, W[k][i0][0], W[k][i0][0] + 90)
    return i0, i1


# caption spelling fixes (normalized source word -> shown word); applied after per-part overrides
FIXW = {'hirox': 'HYROX', 'hyrox': 'HYROX', 'hydrox': 'HYROX', 'hyrog': 'HYROX', 'irox': 'HYROX', 'gastronomious': 'gastrocnemius',
        'cabs': 'Calves.', 'ironman': 'Ironman', 'treadmill': 'treadmill'}
FIXP = [('high rocks', 'HYROX'), ('high-rocks', 'HYROX'), ('hard rocks', 'HYROX'), ('higher rocks', 'HYROX'), ('iron man', 'Ironman'), ('set of rocks', 'HYROX'),
        ('gunswam', 'swim'), ('calvary', 'Calgary')]

# picture zones per source: (t0, t1, name, preset)  preset: cx, cy (source y placed at out y 900), s, split (x between L/R faces), cside (side C is on)
ZONES = {
 'A': [(0, 1050, 'seat', dict(cx=1920, cy=900, s=.86, split=1920, cside='R')),
       (1050, 1290, 'stand', dict(cx=2100, cy=600, s=.9, split=1700, cside='R')),
       (1290, 1400, 'bedsit', dict(cx=2440, cy=500, s=.8, split=2440, cside='L')),
       (1400, 1890, 'bed', dict(cx=2050, cy=700, s=.9, split=9999, cside='L')),
       (1890, 2010, 'end', dict(cx=2000, cy=800, s=.9, split=9999, cside='L'))],
 'B': [(0, 125, 'run', dict(cx=1150, cy=1500, s=.62, split=9999, cside='L')),
       (125, 400, 'tread', dict(cx=780, cy=1450, s=.6, split=760, cside='L')),
       (400, 660, 'empty', dict(cx=1080, cy=1500, s=.5, split=9999, cside='L')),
       (660, 980, 'bed', dict(cx=820, cy=1900, s=.6, split=9999, cside='L')),
       (980, 1300, 'sit', dict(cx=900, cy=1750, s=.75, split=9999, cside='L'))]}


def zone(k, t):
    for z in ZONES[k]:
        if z[0] <= t < z[1]:
            return z
    return ZONES[k][-1]
