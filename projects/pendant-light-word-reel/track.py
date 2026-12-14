"""Track the glowing pendant tube's x position per frame (column with max brightness in a mid band)."""
import subprocess, numpy as np, sys, json
def track(path, ss=0, t=None, band=(600, 1350)):
    cmd = ['ffmpeg','-v','error','-ss',str(ss),'-i',path] + (['-t',str(t)] if t else []) + ['-vf','format=gray','-f','rawvideo','-']
    raw = subprocess.run(cmd, capture_output=True).stdout
    fr = np.frombuffer(raw, np.uint8).reshape(-1, 1920, 1080)
    xs = []
    for f in fr:
        prof = f[band[0]:band[1]].astype(float).mean(0)
        prof = np.convolve(prof, np.ones(15)/15, 'same')
        xs.append(float(np.argmax(prof)))
    return xs
if __name__ == '__main__':
    xs = track(sys.argv[1]); print(len(xs), [round(x) for x in xs[::3]])
