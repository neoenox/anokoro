
import numpy as np
from scipy.io import wavfile
from scipy import signal

path = r"E:/syowa/anokoro/shorts-01/音声/ambient_minimal_norm.wav"
sr, data = wavfile.read(path)
x = data.astype(np.float64)
if x.ndim>1: x=x.mean(axis=1)
x=x/(np.max(np.abs(x))+1e-12)

for t0 in [2.01, 7.01, 27.00]:
    seg = x[int((t0-0.2)*sr):int((t0+0.6)*sr)]
    # envelope
    env = np.abs(signal.hilbert(seg))
    # smooth
    b,a = signal.butter(4, 20/(sr/2), btype='low')
    envf = signal.filtfilt(b,a,env)
    # find peak and decay to 10%
    peak_idx = np.argmax(envf)
    peak_t = t0-0.2 + peak_idx/sr
    thr = envf[peak_idx]*0.1
    # duration above 10% after peak
    tail = np.where(envf[peak_idx:] < thr)[0]
    dur = (tail[0]/sr) if len(tail) else (len(seg)-peak_idx)/sr
    print(f"onset {t0}s: peak at {peak_t:.3f}s, peak_env={envf[peak_idx]:.4f}, decay_to_10%={dur:.3f}s, seg_rms={np.sqrt(np.mean(seg**2)):.4f}")
    # FFT
    freqs = np.fft.rfftfreq(len(seg), 1/sr)
    mag = np.abs(np.fft.rfft(seg*np.hanning(len(seg))))
    top = np.argsort(mag)[::-1][:6]
    print("   top freqs:", [(round(float(freqs[i]),1), round(float(mag[i]),1)) for i in top])
    # spectral centroid
    print("   spectral centroid:", round(float(np.sum(freqs*mag)/np.sum(mag)),1), "Hz")
