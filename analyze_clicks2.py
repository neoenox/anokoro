
import numpy as np
from scipy.io import wavfile

path = r"E:/syowa/anokoro/shorts-01/音声/ambient_minimal_norm.wav"
sr, data = wavfile.read(path)
x = data.astype(np.float64)
if x.ndim>1: x=x.mean(axis=1)
d = np.diff(x)
for thr in [8000, 9000, 10000]:
    idx = np.where(np.abs(d) > thr)[0]
    print(f"thr={thr}: {len(idx)} clicks")
    # cluster consecutive
    clusters=[]
    if len(idx):
        cur=[idx[0]]
        for i in idx[1:]:
            if i-cur[-1]<=3:
                cur.append(i)
            else:
                clusters.append(cur); cur=[i]
        clusters.append(cur)
    print("  clusters:", len(clusters))
    for c in clusters[:20]:
        print(f"    t={c[0]/sr:.4f}s  n={len(c)}  maxdiff={np.max(np.abs(d[c])):.0f}")
