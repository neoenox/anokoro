
import numpy as np
from scipy.io import wavfile
from scipy import signal

path = r"E:/syowa/anokoro/shorts-01/音声/ambient_minimal_norm.wav"
sr, data = wavfile.read(path)
x = data.astype(np.float64)
if x.ndim>1: x=x.mean(axis=1)
x=x/(np.max(np.abs(x))+1e-12)

for t0 in [1.67, 1.99]:
    seg = x[int((t0-0.1)*sr):int((t0+0.4)*sr)]
    freqs = np.fft.rfftfreq(len(seg), 1/sr)
    mag = np.abs(np.fft.rfft(seg*np.hanning(len(seg))))
    top = np.argsort(mag)[::-1][:6]
    print(f"onset ~{t0}s top freqs:", [(round(float(freqs[i]),1), round(float(mag[i]),1)) for i in top])
    print("   rms", round(float(np.sqrt(np.mean(seg**2))),4), "centroid", round(float(np.sum(freqs*mag)/np.sum(mag)),1))
