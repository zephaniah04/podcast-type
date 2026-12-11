"""Clip audio: 48k cuts from the original mic track + cleanup + -14 LUFS + light SFX -> build/<cid>.mix.wav"""
import sys, json, os, subprocess, wave
import numpy as np
FF = 'D:/dd-reels/bin/ffmpeg.exe'
SR = 48000
os.chdir('D:/dd-reels')


def rd(f):
    w = wave.open(f)
    a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    return a.reshape(-1, w.getnchannels()).mean(1) if w.getnchannels() > 1 else a


def wr(f, x):
    w = wave.open(f, 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()


def dec(f):
    p = subprocess.run([FF, '-v', 'error', '-i', f, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout
    return np.frombuffer(p, np.float32).copy()


def norm(x, pk): return x / (np.abs(x).max() + 1e-9) * pk


rng = np.random.default_rng(3)


def lp(x, k):
    return np.convolve(x, np.ones(k) / k, 'same')


def synth():
    t = np.arange(int(.55 * SR)) / SR
    f = 46 + 90 * np.exp(-t * 26)
    boom = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 7.5) + .35 * lp(rng.standard_normal(len(t)), 5) * np.exp(-t * 55)
    t2 = np.arange(int(.28 * SR)) / SR
    f2 = 80 + 150 * np.exp(-t2 * 40)
    hit = np.sin(2 * np.pi * np.cumsum(f2) / SR) * np.exp(-t2 * 16) + .45 * lp(rng.standard_normal(len(t2)), 3) * np.exp(-t2 * 80)
    gl = np.zeros(int(.4 * SR))
    for k in range(9):
        a = int(rng.random() * .36 * SR); n = int((.012 + rng.random() * .025) * SR)
        fr = 300 + rng.random() * 2600
        s = np.sign(np.sin(2 * np.pi * fr * np.arange(n) / SR)) * .5 + rng.standard_normal(n) * .3
        gl[a:a + n] += s[:len(gl) - a][:n]
    gl = lp(gl, 4)
    return boom, hit, gl


boom, hit, gl = synth()
A = 'assets/sfx/'
LIB = {'boom': norm(boom, .42), 'hit': norm(hit, .30), 'glitch': norm(gl, .13), 'whoosh': norm(dec(A + 'whoosh_fast.mp3'), .22), 'pop': norm(dec(A + 'pop.mp3'), .16), 'ding': norm(dec(A + 'ding.mp3'), .12), 'click': norm(dec(A + 'click.wav'), .2)}
for k in ('whoosh', 'pop', 'ding', 'click'):  # trim leading silence
    x = LIB[k]; i = int(np.argmax(np.abs(x) > .02)); LIB[k] = x[max(0, i - 200):][:int(1.1 * SR)]
tick = norm(np.sin(2 * np.pi * 1900 * np.arange(int(.018 * SR)) / SR) * np.exp(-np.arange(int(.018 * SR)) / SR * 260), .07)


NO_SFX = True  # voice only; Nizam adds music himself


def main(cid):
    pl = json.load(open(f'build/{cid}.plan.json'))
    v = rd(f'build/{cid}.v0.wav')
    ch = 'highpass=f=85,afftdn=nr=10:nf=-42,equalizer=f=220:t=q:w=1.1:g=-2,equalizer=f=3400:t=q:w=1.0:g=2.5,acompressor=threshold=-22dB:ratio=3:attack=6:release=120:makeup=3'
    p = subprocess.run([FF, '-hide_banner', '-i', f'build/{cid}.v0.wav', '-af', ch + ',loudnorm=I=-14.5:TP=-1.5:LRA=8:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
    j = json.loads(p[p.rindex('{'):p.rindex('}') + 1])
    ln = f"loudnorm=I=-14.5:TP=-1.5:LRA=8:linear=true:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}"
    subprocess.run([FF, '-y', '-v', 'error', '-i', f'build/{cid}.v0.wav', '-af', ch + ',' + ln, '-ar', str(SR), '-ac', '1', '-c:a', 'pcm_s16le', f'build/{cid}.v1.wav'], check=True)
    m = rd(f'build/{cid}.v1.wav'); m = np.pad(m, (0, max(0, len(v) - len(m))))[:len(v)]
    fx = np.zeros_like(m)
    for s in ([] if NO_SFX else pl['sfx']):
        if s[0] == 'count':
            t = s[1]
            while t < s[1] + s[2]:
                i = int(t * SR); e = min(len(fx), i + len(tick)); fx[i:e] += tick[:e - i]; t += .055
            continue
        x = LIB[s[0]]; i = int(max(0, s[1]) * SR); e = min(len(fx), i + len(x)); fx[i:e] += x[:e - i]
    y = m + fx; pk = np.abs(y).max()
    y = np.tanh(y / .97 * 1.0) * .97 if pk > .97 else y
    wr(f'build/{cid}.mix.wav', np.clip(y, -.92, .92)); print(cid, 'audio', round(len(y) / SR, 2), 's in LUFS', j['input_i'])


for c in sys.argv[1:]:
    main(c)
