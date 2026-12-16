
import numpy as np
from scipy.io import wavfile

path = r"E:/syowa/anokoro/shorts-01/音声/ambient_minimal_norm.wav"
sr, data = wavfile.read(path)
x = data.astype(np.float64)
if x.ndim>1: x=x.mean(axis=1)
x=x/(np.max(np.abs(x))+1e-12)

times=[2.01,7.01,17.00,22.01,27.00,31.51]
segs=[]
for t in times:
    seg=x[int((t-0.1)*sr):int((t+0.5)*sr)]
    segs.append(seg)
# cross-correlation between first and others
for i in range(1,len(segs)):
    a=segs[0]; b=segs[i]
    n=min(len(a),len(b))
    c=np.corrcoef(a[:n],b[:n])[0,1]
    print(f"corr seg0 vs seg{i} ({times[i]}s): {c:.3f}")
# print min/max of each segment
for t,seg in zip(times,segs):
    print(f"{t}s: min={seg.min():.3f} max={seg.max():.3f} rms={np.sqrt(np.mean(seg**2)):.3f}")
