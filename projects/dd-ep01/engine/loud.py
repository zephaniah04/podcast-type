"""Final loudness pass: bring every out/*.mp4 to -14 LUFS (TP <= -1 dB), video stream copied."""
import subprocess, re, glob, os, sys, json
FF = 'D:/dd-reels/bin/ffmpeg.exe'
files = sys.argv[1:] or sorted(glob.glob('D:/dd-reels/out/R*.mp4'))
for f in files:
    if f.endswith('.tmp.mp4'):
        continue
    r = subprocess.run([FF, '-hide_banner', '-i', f, '-af', 'loudnorm=I=-14:TP=-1:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
    m = json.loads(r[r.rindex('{'):r.rindex('}') + 1])
    if abs(float(m['input_i']) + 14) < .4:
        print(os.path.basename(f), 'ok', m['input_i']); continue
    af = (f"loudnorm=I=-14:TP=-1:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}"
          f":measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true,aresample=48000")
    tmp = f[:-4] + '.tmp.mp4'
    subprocess.run([FF, '-v', 'error', '-y', '-i', f, '-c:v', 'copy', '-af', af, '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', tmp], check=True)
    os.replace(tmp, f)
    r = subprocess.run([FF, '-hide_banner', '-i', f, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr
    print(os.path.basename(f), m['input_i'], '->', re.findall(r'I:\s+(-?[\d.]+) LUFS', r)[-1])
