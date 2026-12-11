"""Picture track (no text): py base.py R01 [t0 t1] -> build/R01.base.mp4
shot layouts: seat zone z1 z2 low two | other zones w m c low | br (b-roll: src, at, cx, cy, s) | blank"""
import sys, json, subprocess, math, os, time
import numpy as np, cv2
sys.path.insert(0, 'D:/dd-reels')
from common import SRC, FF, zone

W, H, FPS = 1080, 1920, 30
NAVY = np.array([38, 18, 10], np.float32)  # BGR navy
ease = lambda x: x * x * x * (x * (6 * x - 15) + 10)
eo = lambda x: 1 - (1 - x) ** 3
cv2.setNumThreads(8)


def reader(k, ss, n):
    w, h = SRC[k]['w'], SRC[k]['h']
    cmd = [FF, '-v', 'error', '-hwaccel', 'cuda', '-ss', f'{max(0, ss):.4f}', '-i', SRC[k]['path'], '-an', '-sn', '-dn', '-vf', 'fps=30',
           '-frames:v', str(n), '-f', 'rawvideo', '-pix_fmt', 'nv12', '-']
    return subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, bufsize=w * h * 3)


class Src:
    def __init__(self, k, ss, n):
        self.k = k; self.w, self.h = SRC[k]['w'], SRC[k]['h']; self.p = reader(k, ss, n); self.Y = self.UV = None

    def next(self):
        nb = self.w * self.h * 3 // 2
        b = self.p.stdout.read(nb)
        if len(b) == nb:
            a = np.frombuffer(b, np.uint8)
            self.Y = a[:self.w * self.h].reshape(self.h, self.w)
            self.UV = a[self.w * self.h:].reshape(self.h // 2, self.w // 2, 2)
        return self.Y is not None

    def kill(self):
        self.p.kill()


_M = np.array([[1.16438, 2.11240, 0, -18.63 - 270.387], [1.16438, -0.21325, -0.53291, -18.63 + 95.508], [1.16438, 0, 1.79274, -18.63 - 229.471]], np.float32)


def ycc2bgr(Y, UV):
    return cv2.transform(cv2.merge([Y, UV[..., 0], UV[..., 1]]), _M)


_x = np.arange(256) / 255.
LUT1 = np.clip((_x + .16 * (_x - .5) * (1 - np.abs(2 * _x - 1))) * 255, 0, 255).astype(np.uint8)
LUT2 = np.clip((_x + .2 * (_x - .5) * (1 - np.abs(2 * _x - 1))) * 255, 0, 255).astype(np.uint8)
NAVY8 = np.empty((H, W, 3), np.uint8); NAVY8[:] = NAVY.astype(np.uint8)
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)

SEAT = {'z0': (.74, 1050), 'z1': (.86, 1080), 'z2': (1.0, 1120), 'low': (.80, 1345), 'low2': (.92, 1365)}
DEF = {'L': [1330, 580, 830, 245], 'R': [3400, 590, 1000, 420]}
MUL = {'w': 1.0, 'm': 1.3, 'c': 1.65, 'low': 1.0}


def clampwin(c, k, vert=True):
    cx, cy, s, ox, oy = c
    sw, sh = SRC[k]['w'], SRC[k]['h']
    x0, x1 = cx - ox / s, cx + (W - ox) / s
    if x1 - x0 <= sw:
        if x0 < 0: cx -= x0
        elif x1 > sw: cx -= x1 - sw
    if vert:
        y0, y1 = cy - oy / s, cy + (H - oy) / s
        if y1 - y0 <= sh:
            if y0 < 0: cy -= y0
            elif y1 > sh: cy -= y1 - sh
    return np.array([cx, cy, s, ox, oy], np.float64)


def cam(sh, k, t, faces):
    """t = source time of this frame"""
    L = sh['layout']; sp = sh.get('sp', 'C')
    z = zone(k, t); pre = z[3]
    if L == 'two':
        l, r = faces.get('L', DEF['L']), faces.get('R', DEF['R'])
        return np.array([(l[0] + r[0]) / 2 + 10, (l[2] + r[2]) / 2, .415, 540, sh.get('chin', 1160)], np.float64)
    if z[2] == 'seat' and L in SEAT:
        side = 'L' if sp == 'N' else 'R'
        f = faces.get(side, DEF[side])
        s, ch = SEAT[L]
        ox = (500 if side == 'L' else 580)
        c = np.array([f[0], f[2], s * sh.get('zoom', 1), ox + sh.get('dx', 0), sh.get('chin', ch)], np.float64)
        return c
    s = (min(1.6, pre['s'] * 1.35) if L == 'low' else min(1.0, pre['s'] * MUL.get(L, 1.0))) * sh.get('zoom', 1)
    cx, cy = pre['cx'], pre['cy']
    if L in ('m', 'c', 'low') and 'cx' not in sh:
        side = pre['cside'] if sp == 'C' else ('R' if pre['cside'] == 'L' else 'L')
        f = faces.get(side) or (faces.get('L') or faces.get('R'))
        if f and sh.get('track', True):
            cx, cy = f[0], f[2]
    cx = sh.get('cx', cx); cy = sh.get('cy', cy)
    oy = 1330 if L == 'low' else sh.get('oy', 900 if L != 'c' else 1000)
    return clampwin(np.array([cx + sh.get('dx', 0), cy, s, 540, oy], np.float64), k, vert=(L != 'low'))


def vmask(ox, chin, s):
    cx, cy = ox, chin + 120
    rx, ry = 520 * max(.75, s), 900
    d = ((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2
    return 1 - np.clip((d - .45) / 1.3, 0, 1) * .62


def topgrad(chin, s):
    end = chin - .62 * 700 * s + 40
    return np.clip(1 - (yy[:, :1]) / max(200, end), 0, 1) ** .85


_vc = {}


CLEAN = True  # no navy vignette / grade, no shake / punch / flash


def grade(img, c, wide=False):
    if CLEAN:
        return img
    key = (round(c[3] / 8), round(c[4] / 8), round(c[2], 2), wide)
    if key not in _vc:
        if len(_vc) > 60: _vc.clear()
        if wide:
            d = ((xx - 540) / 760) ** 2 + ((yy - 960) / 1100) ** 2
            m = 1 - np.clip((d - .55) / 1.0, 0, 1) * .55
            tg = np.clip(1 - yy[:, :1] / 330, 0, 1) ** 1.2 * .55
        else:
            m = vmask(c[3], c[4], c[2])
            tg = topgrad(c[4], c[2]) * .93
        bg = np.clip((yy[:, :1] - (H - 520)) / 520, 0, 1) ** 1.3 * .82
        k = np.ascontiguousarray(np.broadcast_to(m * (1 - tg) * (1 - bg), (H, W)), np.float32)
        _vc[key] = (k, 1 - k)
    k, k1 = _vc[key]
    return cv2.blendLinear(cv2.LUT(img, LUT1), NAVY8, k, k1)


def warp(src, c):
    cx, cy, s, ox, oy = c
    fl, bm = cv2.INTER_LINEAR, cv2.BORDER_REFLECT_101
    Y, UV = src.Y, src.UV
    if s < .56:
        Yh = cv2.resize(Y, (src.w // 2, src.h // 2), interpolation=cv2.INTER_AREA)
        UVh = cv2.resize(UV, (src.w // 4, src.h // 4), interpolation=cv2.INTER_AREA)
        y = cv2.warpAffine(Yh, np.array([[s * 2, 0, ox - cx * s], [0, s * 2, oy - cy * s]]), (W, H), flags=fl, borderMode=bm)
        uv = cv2.warpAffine(UVh, np.array([[s * 4, 0, ox - cx * s], [0, s * 4, oy - cy * s]]), (W, H), flags=fl, borderMode=bm)
    else:
        y = cv2.warpAffine(Y, np.array([[s, 0, ox - cx * s], [0, s, oy - cy * s]]), (W, H), flags=fl, borderMode=bm)
        uv = cv2.warpAffine(UV, np.array([[s * 2, 0, ox - cx * s], [0, s * 2, oy - cy * s]]), (W, H), flags=fl, borderMode=bm)
    return ycc2bgr(y, uv)


def extblur(img, c, src):
    cx, cy, s, ox, oy = c
    top = oy - cy * s; bot = top + src.h * s
    left = ox - cx * s; right = left + src.w * s
    if top < 20 and bot > H - 5 and left < 5 and right > W - 5:
        return img
    sm = cv2.resize(img, (W // 8, H // 8), interpolation=cv2.INTER_AREA)
    sm = cv2.GaussianBlur(sm, (0, 0), 7)
    bl = cv2.resize(sm, (W, H), interpolation=cv2.INTER_LINEAR)
    a = np.zeros((H, W), np.float32)
    if top > -50: a = np.maximum(a, np.clip((top + 50 - yy) / 130, 0, 1))
    if bot < H + 50: a = np.maximum(a, np.clip((yy - (bot - 50)) / 130, 0, 1))
    if left > -50: a = np.maximum(a, np.clip((left + 50 - xx) / 130, 0, 1))
    if right < W + 50: a = np.maximum(a, np.clip((xx - (right - 50)) / 130, 0, 1))
    a = np.ascontiguousarray(a, np.float32)
    return cv2.blendLinear(img, bl, 1 - a, a)


def frame(src, c, prev=None):
    v = 0 if prev is None else max(abs((c[0] - prev[0]) * c[2]), abs(c[4] - prev[4]))
    if v > 14:
        n = 5
        img = (sum(warp(src, c + (prev - c) * .5 * k / n).astype(np.float32) for k in range(n)) / n).astype(np.uint8)
    else:
        img = warp(src, c)
    return extblur(img, c, src)


def fxcam(c, sh, t, lastcam, movefrom):
    u = t - sh['t0']; dur = max(.5, sh['t1'] - sh['t0'])
    c = c.copy()
    c[2] *= 1 + sh.get('push', .045) * min(1, u / dur)
    if movefrom is not None:
        q = min(1, u / sh['move']); c = movefrom + (c - movefrom) * ease(q)
    for pt in ([] if CLEAN else sh.get('punch', [])):
        if t >= pt: c[2] *= 1 + .10 * eo(min(1, (t - pt) / .14))
    for pt in ([] if CLEAN else sh.get('shake', [])):
        dt = t - pt
        if 0 <= dt < .4:
            am = 16 * (1 - dt / .4) ** 2; c[3] += am * math.sin(dt * 70); c[4] += am * math.cos(dt * 83)
    return c


def main(cid, t0=None, t1=None):
    d = json.load(open(f'build/{cid}.json'))
    P = json.load(open(f'build/{cid}.plan.json'))
    F = json.load(open('build/faces.json'))[cid]
    segs, shots = d['segs'], P['shots']
    # outlier faces -> per-zone median
    for k in 'LR':
        for zn in set(zone(g['src'], g['s'])[2] + g['src'] for g in segs):
            vals = [f[k] for f, g in zip(F, segs) if k in f and zone(g['src'], g['s'])[2] + g['src'] == zn]
            if not vals: continue
            med = list(np.median(vals, 0))
            for f, g in zip(F, segs):
                if zone(g['src'], g['s'])[2] + g['src'] != zn: continue
                if k not in f or abs(f[k][0] - med[0]) > 500 or abs(f[k][2] - med[2]) > 260:
                    f[k] = med
    out = f'build/{cid}.base.mp4'
    enc = subprocess.Popen([FF, '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', '30', '-i', '-',
                            '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '14',
                            '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', out], stdin=subprocess.PIPE)
    st = dict(br=None, brk=None)
    fr = 0
    prevc = last_shot = movefrom = lastcam = None
    T0 = time.time()
    for si, g in enumerate(segs):
        ge = g['t'] + g['n'] / 30
        if t1 is not None and g['t'] > t1: break
        need = any(sh['t0'] < ge and sh['t1'] > g['t'] and sh['layout'] not in ('br', 'blank') for sh in shots)
        if t0 is not None and ge < t0: need = False
        src = Src(g['src'], g['s'], g['n']) if need else None
        for kk in range(g['n']):
            t = fr / 30; fr += 1
            if src: src.next()
            if t0 is not None and (t < t0 or t > t1): continue
            sh = next((s for s in shots if s['t0'] - 1e-4 <= t < s['t1'] - 1e-4), shots[-1])
            if sh['layout'] == 'br':
                key = (sh['t0'], sh['src'], sh['at'])
                if st['brk'] != key:
                    if st['br']: st['br'].kill()
                    st['brk'] = key; st['br'] = Src(sh['src'], sh['at'] + max(0, t - sh['t0']) * sh.get('speed', 1), int((sh['t1'] - t) * 30 * sh.get('speed', 1)) + 4)
                    st['skip'] = sh.get('speed', 1)
                b = st['br']
                # speed: read extra frames
                b.next()
                for _ in range(int(sh.get('speed', 1)) - 1): b.next()
                pre = zone(sh['src'], sh['at'])[3]
                c = np.array([sh.get('cx', pre['cx']), sh.get('cy', pre['cy']), sh.get('s', pre['s']), 540, sh.get('oy', 900)], np.float64)
                c = clampwin(c, sh['src'], vert=sh.get('vclamp', True))
                q = (t - sh['t0']) / max(.1, sh['t1'] - sh['t0'])
                c[2] *= 1 + sh.get('push', .07) * q
                img = frame(b, c)
                dk = sh.get('dark', .0)
                kk2 = 1 - np.clip(1 - yy[:, :1] / 620, 0, 1) * (.30 + dk) - np.clip((yy[:, :1] - 1050) / 870, 0, 1) * .62
                if not CLEAN: img = cv2.blendLinear(cv2.LUT(img, LUT2), NAVY8, np.ascontiguousarray(np.broadcast_to(np.clip(kk2, 0, 1) * (1 - dk), (H, W)), np.float32),
                                      np.ascontiguousarray(1 - np.broadcast_to(np.clip(kk2, 0, 1) * (1 - dk), (H, W)), np.float32))
                prevc = None
            elif sh['layout'] == 'blank':
                img = NAVY8.copy()
            else:
                stime = g['s'] + kk / 30
                c = cam(sh, g['src'], stime, F[si])
                if sh is not last_shot:
                    movefrom = lastcam if (sh.get('move') and lastcam is not None) else None
                c = fxcam(c, sh, t, lastcam, movefrom)
                u = t - sh['t0']
                img = frame(src, c, prevc if (movefrom is not None and u < sh['move'] + .05) else None)
                wide = sh['layout'] in ('two', 'w') or zone(g['src'], stime)[2] not in ('seat',) and sh['layout'] != 'low'
                img = grade(img, c, wide)
                prevc = lastcam = c
            last_shot = sh
            if not CLEAN and sh.get('flash') and t - sh['t0'] < .1:
                img = img.astype(np.float32); img = img + (255 - img) * (1 - (t - sh['t0']) / .1) * .55
            enc.stdin.write(np.clip(img, 0, 255).astype(np.uint8).tobytes())
        if src: src.kill()
    if st['br']: st['br'].kill()
    enc.stdin.close(); enc.wait()
    print(cid, 'base', fr, 'frames', round(time.time() - T0), 's', flush=True)


if __name__ == '__main__':
    main(sys.argv[1], *(float(x) for x in sys.argv[2:4]))
