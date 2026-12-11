"""Edit plans -> build/<cid>.plan.json"""
import json, sys, copy
sys.path.insert(0, 'D:/dd-reels')
from edl import C
from common import zone, norm
from plans_lib import *
from plans_reels2 import PL



def build(cid):
    d = json.load(open(f'D:/dd-reels/build/{cid}.json'))
    T = anchor(d)
    pl = PL[cid](T)
    dur = d['dur']
    # default shots: per speaker run; seat zone alternates z1/z2, other zones m/w
    shots = []
    for g in d['segs']:
        zn = zone(g['src'], g['s'])[2]
        if shots and shots[-1]['sp'] == g['sp'] and shots[-1]['zn'] == zn and (g['t'] - shots[-1]['t0'] < 2.6 or g['t'] + 1.0 > dur):
            shots[-1]['t1'] = g['t'] + g['n'] / 30; continue
        if zn == 'seat':
            alt = ('z1', 'z2')
        elif zn == 'empty':
            alt = ('br', 'br')
        else:
            alt = ('m', 'w')
        z = alt[0] if (not shots or shots[-1]['sp'] != g['sp'] or shots[-1]['layout'] not in alt) else (alt[1] if shots[-1]['layout'] == alt[0] else alt[0])
        sh = dict(t0=g['t'], t1=g['t'] + g['n'] / 30, layout=z, sp=g['sp'], zn=zn)
        if z == 'br':
            sh.update(RUN[len(shots) % len(RUN)])
        shots.append(sh)

    def spk(t):
        s = 'C'
        for g in d['segs']:
            if t >= g['t'] - 1e-6: s = g['sp']
        return s
    def znat(t):
        z = None
        for g in d['segs']:
            if t >= g['t'] - 1e-6: z = zone(g['src'], g['s'])[2]
        return z
    for (a, b, s) in sorted(pl.get('ov', []), key=lambda x: x[0]):
        b = min(b, dur)
        for g in d['segs']:
            if abs(a - g['t']) < .17 and a > 0: a = g['t']
            if abs(b - g['t']) < .17: b = g['t']
        new = []
        for q in shots:
            if q['t1'] <= a or q['t0'] >= b:
                new.append(q); continue
            if q['t0'] < a - .05: new.append({**q, 't1': a})
            elif q['t0'] < a and new: new[-1]['t1'] = a
            if q['t1'] > b + .35: new.append({k: v for k, v in {**q, 't0': b}.items() if k not in ('move', 'shake')})
            elif q['t1'] > b: b = q['t1']
        s = dict(s, t0=a, t1=b)
        s.setdefault('sp', spk((a + b) / 2))
        s.setdefault('zn', znat((a + b) / 2))
        new.append(s)
        shots = sorted(new, key=lambda x: x['t0'])
    # keep faces clear of graphics: under any card (or any top text outside the seated zone) use the low framing
    CARD = ('muscle', 'ring', 'rows', 'toggle', 'meter')
    for q in shots:
        if q['layout'] not in ('z0', 'z1', 'z2', 'm', 'w', 'c'):
            continue
        L0 = max(q['t1'] - q['t0'], .01)
        cov = sum(max(0, min(q['t1'], f['t1']) - max(q['t0'], f['t0'])) for f in pl['fx'] if f['k'] in CARD or (f['k'] == 'big' and q.get('zn') != 'seat'))
        if cov / L0 > .3:
            q['layout'] = 'low'; q.pop('push', None)
    shots[0]['t0'] = 0
    shots[-1]['t1'] = dur + 1
    capY = []
    for q in shots:
        y = {'low': 1545, 'low2': 1570, 'br': 1420, 'two': 1400, 'w': 1440, 'm': 1440, 'c': 1500, 'blank': 1560}.get(q['layout'], 1335)
        capY.append([q['t0'], q['t1'], q.get('capy', y)])
    for f in pl['fx']:
        if f['k'] == 'big':
            for l in f['p']['lines']:
                if l['y'] >= 1000:
                    capY.insert(0, [max(f['t0'], l['at']), min(f['t1'], l.get('until', f['t1'])), 1620])
    for f in pl['fx']:
        if f['k'] in ('muscle', 'ring') and f['p'].get('full'):
            capY.insert(0, [f['t0'], f['t1'], 1600])
    for f in pl['fx']:
        if f['t0'] == 0 and f['k'] == 'big':
            for l in f['p']['lines']:
                if l['at'] <= .06 and not l.get('count'): l['at'] = -.16
    FX = [dict(t0=f['t0'], t1=min(f['t1'], dur), k=f['k'], z=f['z'], p=shift(copy.deepcopy(f['p']), f['t0'])) for f in pl['fx']]
    plan = dict(id=cid, slug=C[cid]['slug'], title=C[cid]['title'], dur=dur, shots=shots, fx=FX, words=d['words'], capFrom=pl.get('cap', 0), capOff=pl.get('capOff', []),
                capY=capY, accentCap={'red': '#FF5566', 'blue': '#6FB0FF'}[pl.get('accent', 'red')], sfx=pl.get('sfx', []),
                out=f"D:/dd-reels/out/{cid}_{C[cid]['slug']}.mp4")
    json.dump(plan, open(f'D:/dd-reels/build/{cid}.plan.json', 'w'))
    return plan


if __name__ == '__main__':
    for cid in (sys.argv[1:] or PL):
        p = build(cid)
        print(cid, round(p['dur'], 1), [(round(s['t0'], 1), s['layout'] + s.get('sp', '')) for s in p['shots']])
