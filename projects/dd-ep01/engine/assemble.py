"""EDL -> build/<cid>.json: segments (src, s, e, n frames, t clip), caption words in clip time."""
import sys, json, os, wave, re
import numpy as np
sys.path.insert(0, 'D:/dd-reels')
from common import W, N, SRC, span, find, norm, FIXW, FIXP
from edl import C

SR = 48000
AUD, ENV = {}, {}


def env(k):
    if k not in ENV:
        w = wave.open(SRC[k]['wav'])
        a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
        AUD[k] = a
        H = SR // 100; n = len(a) // H
        ENV[k] = np.sqrt((a[:n * H].reshape(n, H) ** 2).mean(1))
    return ENV[k]


def quiet(k, lo, hi):
    E = env(k)
    if hi <= lo:
        return (lo + hi) / 2
    ts = np.arange(lo, hi + .005, .01)
    v = [E[max(0, int(t * 100) - 1):int(t * 100) + 2].mean() for t in ts]
    return float(ts[int(np.argmin(v))])


GAP = .30


def part_words(p):
    (k, hint, a, b, sp), o = p
    i0, i1 = span(k, hint, a, b)
    idx = list(range(i0, i1 + 1))
    for d in o.get('drop', []):
        toks = [norm(t) for t in d.split() if norm(t)]
        j = 0
        while j <= len(idx) - len(toks):
            if [N[k][x] for x in idx[j:j + len(toks)]] == toks:
                del idx[j:j + len(toks)]
            else:
                j += 1
    idx = [i for i in idx if N[k][i] not in ('um', 'uh', 'umm')]
    return k, sp, idx


def pieces(cid):
    res = []
    for pi, p in enumerate(C[cid]['parts']):
        k, sp, idx = part_words(p)
        runs, cur = [], []
        for i in idx:
            if cur and (i != cur[-1] + 1 or W[k][i][0] - W[k][cur[-1]][1] > GAP):
                runs.append(cur); cur = []
            cur.append(i)
        runs.append(cur)
        for ix in runs:
            a, b = ix[0], ix[-1]
            pe = W[k][a - 1][1] if a else 0; ns = W[k][b + 1][0] if b + 1 < len(W[k]) else W[k][b][1] + 1
            s0, e0 = W[k][a][0], W[k][b][1]
            s = quiet(k, max(pe - .04, s0 - .16), s0 + .02) if s0 - pe < .25 else s0 - .10
            e = quiet(k, e0 - .03, min(ns + .04, e0 + .18)) if ns - e0 < .25 else e0 + .14
            res.append(dict(part=pi, src=k, sp=sp, w=ix, s=round(s, 3), e=round(e, 3)))
    return res


TH = {'A': .0030, 'B': .0024}
MINS, KEEP = .24, .10


def compact(p):
    E = env(p['src'])
    a, b = p['s'], p['e']; q = E[int(a * 100):int(b * 100)] < TH[p['src']]; segs = []; cur = a; k = 0
    while k < len(q):
        if q[k]:
            j = k
            while j < len(q) and q[j]: j += 1
            if (j - k) / 100 >= MINS:
                x0, x1 = a + k / 100, a + j / 100
                if k == 0: cur = x1 - .05
                elif j >= len(q): segs.append((cur, min(b, x0 + .08))); cur = None; break
                else: segs.append((cur, x0 + KEEP / 2)); cur = x1 - KEEP / 2
            k = j
        else: k += 1
    if cur is not None: segs.append((cur, b))
    return [s for s in segs if s[1] - s[0] > .12]


def apply_rep(ws, reps):
    """ws: [[t0,t1,text]]; reps: (phrase, shown) matched on normalized tokens"""
    for ph, new in reps:
        toks = [norm(t) for t in ph.split() if norm(t)]
        j = 0
        while j <= len(ws) - len(toks):
            if [norm(w[2]) for w in ws[j:j + len(toks)]] == toks:
                t0, t1 = ws[j][0], ws[j + len(toks) - 1][1]
                nw = new.split(); L = [max(1, len(x)) for x in nw]; tot = sum(L); c = 0; out = []
                for x, l in zip(nw, L):
                    out.append([t0 + (t1 - t0) * c / tot, t0 + (t1 - t0) * (c + l) / tot, x]); c += l
                # keep trailing punctuation of the replaced phrase
                tail = re.findall(r'[.,?!]+$', ws[j + len(toks) - 1][2])
                if tail and not re.search(r'[.,?!]$', out[-1][2]): out[-1][2] += tail[0]
                ws[j:j + len(toks)] = out; j += len(nw)
            else:
                j += 1
    return ws


def build(cid):
    P = pieces(cid)
    segs, t = [], 0.0
    words = []
    for p in P:
        k = p['src']
        cs = compact(p)
        for s, e in cs:
            n = max(3, round((e - s) * 30))
            segs.append(dict(part=p['part'], src=k, sp=p['sp'], s=round(s, 4), e=round(s + n / 30, 4), n=n, t=round(t, 5)))
            t += n / 30
    # map source word times -> clip times
    def to_clip(k, x, part):
        best = None
        for g in segs:
            if g['src'] != k or g['part'] != part: continue
            if g['s'] - .02 <= x <= g['e'] + .02:
                return g['t'] + min(max(x, g['s']), g['e']) - g['s']
            d = min(abs(g['s'] - x), abs(g['e'] - x))
            if best is None or d < best[0]: best = (d, g['t'] + (0 if x < g['s'] else g['n'] / 30))
        return best[1]
    byp = {}
    for p in P:
        byp.setdefault(p['part'], []).extend(p['w'])
    for pi, part in enumerate(C[cid]['parts']):
        (k, *_), o = part
        sp = part[0][4]
        ws = [[to_clip(k, W[k][i][0], pi), to_clip(k, W[k][i][1], pi), W[k][i][2]] for i in byp.get(pi, [])]
        m = []
        for w in ws:
            if m and re.match(r'^[-%]', w[2]): m[-1] = [m[-1][0], w[1], m[-1][2] + w[2]]
            else: m.append(w)
        ws = apply_rep(m, o.get('rep', []) + FIXP)
        for w in ws:
            nn = norm(w[2])
            if nn in FIXW: w[2] = FIXW[nn] + ('' if FIXW[nn][-1] in '.,' else re.sub(r'^[^.,?!]*', '', w[2]))
        if ws: ws[0][2] = ws[0][2][:1].upper() + ws[0][2][1:]
        for w in ws:
            words.append([round(w[0], 3), round(max(w[1], w[0] + .06), 3), w[2], pi, sp])
    words.sort(key=lambda w: w[0])
    d = dict(id=cid, segs=segs, dur=round(t, 4), words=words)
    os.makedirs('D:/dd-reels/build', exist_ok=True)
    json.dump(d, open(f'D:/dd-reels/build/{cid}.json', 'w'))
    # audio
    x = []
    for g in segs:
        A = AUD[g['src']]; i = int(g['s'] * SR); n = round(g['n'] / 30 * SR)
        y = A[i:i + n].copy(); f = int(.008 * SR); y[:f] *= np.linspace(0, 1, f); y[-f:] *= np.linspace(1, 0, f); x.append(y)
    x = np.concatenate(x)
    w = wave.open(f'D:/dd-reels/build/{cid}.v0.wav', 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()
    return d


if __name__ == '__main__':
    for cid in (sys.argv[1:] or C):
        try:
            d = build(cid)
        except Exception as e:
            print(cid, 'ERROR', e); continue
        print(f"\n### {cid} {C[cid]['title']}  {d['dur']:.1f}s  {len(d['segs'])} segs")
        cur = None; line = ''
        for w in d['words']:
            if w[3] != cur:
                if line: print(line)
                cur = w[3]; line = f"  [{w[3]}{w[4]} {w[0]:5.1f}] "
            line += w[2] + ' '
        print(line)
