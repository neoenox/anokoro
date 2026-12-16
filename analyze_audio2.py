
import numpy as np
from scipy.io import wavfile
from scipy import signal

path = r"E:/syowa/anokoro/shorts-01/音声/ambient_minimal_norm.wav"
sr, data = wavfile.read(path)
x = data.astype(np.float64)
if x.ndim > 1: x = x.mean(axis=1)
x = x / (np.max(np.abs(x))+1e-12)

# all peaks lower threshold
f, tt, Z = signal.stft(x, fs=sr, nperseg=2048, noverlap=1536)
mag = np.abs(Z)
flux = np.sum(np.diff(mag, axis=1, prepend=mag[:,0:1])**2, axis=0)
fluxz = (flux - np.median(flux))/(np.std(flux)+1e-12)
from scipy.signal import find_peaks
peaks, props = find_peaks(fluxz, height=1.5, distance=int(0.25*sr/512))
print("All onset peaks (time, z):")
for p in peaks:
    print(f"  {tt[p]:7.2f}s  z={fluxz[p]:.2f}")

# autocorrelation of RMS envelope
frame=2048; hop=512
rms = np.array([np.sqrt(np.mean(x[i:i+frame]**2)) for i in range(0,len(x)-frame,hop)])
ac = np.correlate(rms - rms.mean(), rms - rms.mean(), mode='full')
ac = ac[len(ac)//2:]
# find first major peak after 0.5s
minlag = int(0.5*sr/hop)
for lag in range(minlag, len(ac)):
    if ac[lag] > 0.3*ac[0] and ac[lag] > ac[lag-1] and ac[lag] > ac[lag+1]:
        print("\nEstimated period (s):", lag*hop/sr, "lag frames", lag)
        break

# FFT top frequencies for segments around onsets
print("\nTop frequencies per onset segment:")
for t0 in [2.0, 7.0, 17.0, 22.0, 27.0, 31.5]:
    seg = x[int((t0-0.1)*sr):int((t0+0.4)*sr)]
    freqs = np.fft.rfftfreq(len(seg), 1/sr)
    magf = np.abs(np.fft.rfft(seg * np.hanning(len(seg))))
    top = np.argsort(magf)[::-1][:8]
    print(f"  onset ~{t0}s:", [(round(freqs[i],1), round(float(magf[i]),3)) for i in top])
