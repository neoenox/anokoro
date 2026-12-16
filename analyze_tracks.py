
import numpy as np, os
from scipy.io import wavfile
from scipy import signal

files = ["ambient_minimal.wav","soundtrack.wav","soundtrack_v2.wav","soundtrack_nobgm.wav"]
base = "E:/syowa/anokoro/shorts-01/音声/"
for fn in files:
    sr,data = wavfile.read(base+fn)
    x = data.astype(np.float64)
    if x.ndim>1: x=x.mean(axis=1)
    x=x/(np.max(np.abs(x))+1e-12)
    # low freq energy ratio (0-80 Hz)
    f,Pxx = signal.welch(x, fs=sr, nperseg=4096)
    low = np.sum(Pxx[f<80]); tot=np.sum(Pxx)
    # spectral centroid
    centroid = np.sum(f*Pxx)/np.sum(Pxx)
    # onset count
    ff,tt,Z = signal.stft(x,fs=sr,nperseg=2048,noverlap=1536)
    mag=np.abs(Z)
    flux=np.sum(np.diff(mag,axis=1,prepend=mag[:,0:1])**2,axis=0)
    fluxz=(flux-np.median(flux))/(np.std(flux)+1e-12)
    from scipy.signal import find_peaks
    peaks,_=find_peaks(fluxz,height=5.0,distance=int(0.25*sr/512))
    print(f"{fn}: lowfreq_ratio={low/tot:.3f} centroid={centroid:.0f}Hz strong_onsets={[round(float(tt[p]),2) for p in peaks]}")
