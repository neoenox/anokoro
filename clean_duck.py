
import numpy as np
from scipy.io import wavfile
from scipy import signal

path = r"E:/syowa/anokoro/shorts-01/音声/ambient_minimal_norm.wav"
sr, data = wavfile.read(path)
x = data.astype(np.float64)
orig_shape = data.shape
if x.ndim>1: x_mono = x.mean(axis=1)
else: x_mono = x.copy()

onsets = [2.01, 7.01, 17.00, 22.01, 27.00, 31.51]
# build gain envelope (per sample) with smooth dips
gain = np.ones(len(x_mono))
for t in onsets:
    start = int((t-0.05)*sr)
    end = int((t+0.65)*sr)
    attack = int(0.1*sr)
    release = int(0.15*sr)
    # fade out
    for i in range(start, min(start+attack, len(gain))):
        gain[i] *= (1 - (i-start)/attack*0.9)  # down to 0.1
    # hold
    for i in range(start+attack, min(end-release, len(gain))):
        gain[i] *= 0.1
    # fade in
    for i in range(end-release, min(end, len(gain))):
        gain[i] *= 0.1 + 0.9*(i-(end-release))/release

# smooth gain to avoid discontinuities
b,a = signal.butter(2, 5/(sr/2), btype='low')
gain = signal.filtfilt(b,a,gain)
gain = np.clip(gain, 0.05, 1.0)

y = x * gain[:,None] if x.ndim>1 else x * gain
# normalize
y = y * (np.max(np.abs(x))/(np.max(np.abs(y))+1e-12))
out = np.clip(y, -32768, 32767).astype(np.int16)
wavfile.write(r"E:/syowa/anokoro/shorts-01/音声/ambient_minimal_clean_duck.wav", sr, out)
print("written duck")

# verify onsets
xm = out.astype(np.float64)
if xm.ndim>1: xm=xm.mean(axis=1)
xm=xm/(np.max(np.abs(xm))+1e-12)
f,tt,Z = signal.stft(xm, fs=sr, nperseg=2048, noverlap=1536)
mag=np.abs(Z)
flux=np.sum(np.diff(mag,axis=1,prepend=mag[:,0:1])**2,axis=0)
fluxz=(flux-np.median(flux))/(np.std(flux)+1e-12)
from scipy.signal import find_peaks
peaks,_=find_peaks(fluxz, height=5.0, distance=int(0.25*sr/512))
print("duck strong onsets:", [round(float(tt[p]),2) for p in peaks])
