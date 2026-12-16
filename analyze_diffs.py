
import numpy as np
from scipy.io import wavfile

for fn in ["soundtrack.wav","soundtrack_v2.wav","soundtrack_nobgm.wav"]:
    path = "E:/syowa/anokoro/shorts-01/音声/"+fn
    sr,data = wavfile.read(path)
    x = data.astype(np.float64)
    if x.ndim>1: x=x.mean(axis=1)
    d = np.diff(x)
    # find top 5 largest abs diffs
    idx = np.argsort(np.abs(d))[::-1][:5]
    print(fn, "top_diffs:", [(round(i/sr,3), int(d[i])) for i in idx])
