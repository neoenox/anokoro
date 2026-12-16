
import numpy as np
from scipy.io import wavfile
from scipy import signal

path = r"E:/syowa/anokoro/shorts-01/音声/ambient_minimal_norm.wav"
sr, data = wavfile.read(path)
x = data.astype(np.float64)
if x.ndim>1: x=x.mean(axis=1)
x=x/(np.max(np.abs(x))+1e-12)

def onsets(sig, sr):
    f, tt, Z = signal.stft(sig, fs=sr, nperseg=2048, noverlap=1536)
    mag=np.abs(Z)
    flux=np.sum(np.diff(mag,axis=1,prepend=mag[:,0:1])**2,axis=0)
    fluxz=(flux-np.median(flux))/(np.std(flux)+1e-12)
    from scipy.signal import find_peaks
    peaks,_=find_peaks(fluxz, height=5.0, distance=int(0.25*sr/512))
    return [round(float(tt[p]),2) for p in peaks]

print("original strong onsets:", onsets(x,sr))

# High-pass tests
for cutoff in [60,80,100,120]:
    b,a = signal.butter(4, cutoff/(sr/2), btype='high')
    y = signal.filtfilt(b,a,x)
    print(f"highpass {cutoff}Hz:", onsets(y,sr))

# Mute windows (0.4s around each onset)
onset_times=[2.01,7.01,17.00,22.01,27.00,31.51]
y2 = x.copy()
for t in onset_times:
    s=int((t-0.1)*sr); e=int((t+0.3)*sr)
    y2[s:e]=0
    # fade 0.05s
print("muted windows:", onsets(y2,sr))
