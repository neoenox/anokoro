
import numpy as np
from scipy.io import wavfile

path = r"E:/syowa/anokoro/shorts-01/音声/ambient_minimal_norm.wav"
sr, data = wavfile.read(path)
x = data.astype(np.float64)
if x.ndim>1: x=x.mean(axis=1)
d = np.diff(x)
thr = 5000
idx = np.where(np.abs(d) > thr)[0]
print("num clicks (|diff|>5000):", len(idx))
print("times:", [round(i/sr,4) for i in idx[:50]])
# show context
for i in idx[:10]:
    print(f"  t={i/sr:.4f}s  diff={d[i]:.0f}  samples[{i-1}:{i+2}]={x[i-1:i+2].astype(int)}")
