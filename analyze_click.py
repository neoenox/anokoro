
import numpy as np
from scipy.io import wavfile

path = r"E:/syowa/anokoro/shorts-01/音声/ambient_minimal_norm.wav"
sr, data = wavfile.read(path)
x = data.astype(np.float64)
if x.ndim>1: x=x.mean(axis=1)
for t0 in [1.95, 6.95, 26.95]:
    seg = x[int((t0)*sr):int((t0+0.15)*sr)]
    d = np.diff(seg)
    print(f"around {t0}s: max sample={seg.max():.0f} min={seg.min():.0f} max_diff={np.max(np.abs(d)):.0f} (median diff={np.median(np.abs(d)):.1f})")
    # find largest diff index
    idx = np.argmax(np.abs(d))
    print(f"   largest diff at {t0+idx/sr:.4f}s, value {d[idx]:.0f}")
