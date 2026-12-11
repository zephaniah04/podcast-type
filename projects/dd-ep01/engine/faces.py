"""median face boxes per segment: build/faces.json {cid: [{'L':[cx,top,chin,h],'R':...}, ...]} (source px)"""
import sys, json, subprocess, os, numpy as np, cv2
sys.path.insert(0, 'D:/dd-reels')
from common import SRC, FF, zone
det = None
def faces(k, s, e):
    global det
    w, h = SRC[k]['w'] // 3, SRC[k]['h'] // 3
    if det is None or det.getInputSize() != (w, h):
        det = cv2.FaceDetectorYN.create('D:/dd-reels/face_detection_yunet_2023mar.onnx', '', (w, h), .6)
    p = subprocess.run([FF, '-v', 'error', '-hwaccel', 'cuda', '-ss', f'{s:.3f}', '-t', f'{max(.4, e - s):.3f}', '-i', SRC[k]['path'], '-vf', f'fps=3,scale={w}:{h}', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], capture_output=True).stdout
    fr = np.frombuffer(p, np.uint8)[:len(p) // (w * h * 3) * w * h * 3].reshape(-1, h, w, 3)
    split = zone(k, s)[3]['split']; acc = {'L': [], 'R': []}
    for f in fr:
        _, d = det.detect(f)
        for x in (d if d is not None else []):
            if x[3] < 18: continue
            cx = (x[0] + x[2] / 2) * 3
            acc['L' if cx < split else 'R'].append([cx, x[1] * 3, (x[1] + x[3]) * 3, x[3] * 3])
    return {kk: [float(q) for q in np.median(np.array(v), 0)] for kk, v in acc.items() if len(v) >= max(1, len(fr) // 4)}
if __name__ == '__main__':
    out = json.load(open('build/faces.json')) if os.path.exists('build/faces.json') else {}
    for cid in sys.argv[1:]:
        d = json.load(open(f'build/{cid}.json')); out[cid] = [faces(g['src'], g['s'], g['e']) for g in d['segs']]
        print(cid, [{k: [round(q) for q in v] for k, v in f.items()} for f in out[cid]][:5], flush=True)
        json.dump(out, open('build/faces.json', 'w'))
