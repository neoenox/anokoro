
import numpy as np
from scipy.io import wavfile
base="E:/syowa/anokoro/shorts-01/音声/"
for fn in ["ambient_minimal_norm.wav","ambient_minimal_clean_duck.wav"]:
    sr,data=wavfile.read(base+fn)
    x=data.astype(np.float64)
    if x.ndim>1: x=x.mean(axis=1)
    seg=x[int(1.95*sr):int(2.4*sr)]
    print(fn, "seg_rms", round(float(np.sqrt(np.mean(seg**2))),4), "peak", round(float(np.max(np.abs(seg))),1))
