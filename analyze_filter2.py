
import numpy as np
from scipy.io import wavfile
from scipy import signal

path = r"E:/syowa/anokoro/shorts-01/音声/ambient_minimal_norm.wav"
sr, data = wavfile.read(path)
x = data.astype(np.float64)
if x.ndim>1: x=x.mean(axis=1)
x=x/(np.max(np.abs(x))+1e-12)

def onsets(sig, sr, thr=5.0):
    f, tt, Z = signal.stft(sig, fs=sr, nperseg=2048, noverlap=1536)
    mag=np.abs(Z)
    flux=np.sum(np.diff(mag,axis=1,prepend=mag[:,0:1])**2,axis=0)
    fluxz=(flux-np.median(flux))/(np.std(flux)+1e-12)
    from scipy.signal import find_peaks
    peaks,_=find_peaks(fluxz, height=thr, distance=int(0.25*sr/512))
    return [round(float(tt[p]),2) for p in peaks]

# highpass variants
for cutoff in [85,90,95]:
    b,a = signal.butter(4, cutoff/(sr/2), btype='high')
    y = signal.filtfilt(b,a,x)
    print(f"highpass {cutoff}Hz:", onsets(y,sr))

# highpass 80 + notch 48-58
b,a = signal.butter(4, 80/(sr/2), btype='high')
y = signal.filtfilt(b,a,x)
# notch 50-56
b2,a2 = signal.butter(4, [48/(sr/2), 58/(sr/2)], btype='bandstop')
y2 = signal.filtfilt(b2,a2,y)
print("hp80 + notch48-58:", onsets(y2,sr))

# highpass 80 + notch 40-65
b2,a2 = signal.butter(4, [40/(sr/2), 65/(sr/2)], btype='bandstop')
y3 = signal.filtfilt(b2,a2,y)
print("hp80 + notch40-65:", onsets(y3,sr))
