
import numpy as np, hashlib, os
from scipy.io import wavfile
from scipy import signal

files = [
 "ambient_minimal.wav",
 "ambient_minimal_norm.wav",
 "ambient_minimal_norm2.wav",
 "soundtrack.wav",
 "soundtrack_v2.wav",
 "soundtrack_nobgm.wav",
]
base = "E:/syowa/anokoro/shorts-01/音声/"
for fn in files:
    p = base + fn
    if not os.path.exists(p): 
        print(fn, "MISSING"); continue
    sr, data = wavfile.read(p)
    x = data.astype(np.float64)
    if x.ndim>1: x=x.mean(axis=1)
    x=x/(np.max(np.abs(x))+1e-12)
    # hash
    h = hashlib.md5(open(p,'rb').read()).hexdigest()
    # onset flux
    f, tt, Z = signal.stft(x, fs=sr, nperseg=2048, noverlap=1536)
    mag=np.abs(Z)
    flux=np.sum(np.diff(mag,axis=1,prepend=mag[:,0:1])**2,axis=0)
    fluxz=(flux-np.median(flux))/(np.std(flux)+1e-12)
    from scipy.signal import find_peaks
    peaks,_=find_peaks(fluxz, height=5.0, distance=int(0.25*sr/512))
    times=[round(float(tt[p]),2) for p in peaks]
    print(f"{fn}: md5={h[:8]} sr={sr} dur={len(x)/sr:.1f} strong_onsets={times}")
