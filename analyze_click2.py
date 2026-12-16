
import numpy as np
from scipy.io import wavfile

path = r"E:/syowa/anokoro/shorts-01/音声/ambient_minimal_norm.wav"
sr, data = wavfile.read(path)
x = data.astype(np.float64)
if x.ndim>1: x=x.mean(axis=1)

times=[2.01,7.01,17.00,22.01,27.00,31.51]
for t in times:
    seg = x[int((t-0.05)*sr):int((t+0.1)*sr)]
    d = np.diff(seg)
    idx = np.argmax(np.abs(d))
    print(f"{t}s: max_diff={np.max(np.abs(d)):.0f} at {t-0.05+idx/sr:.4f}s  median_diff={np.median(np.abs(d)):.1f}")
