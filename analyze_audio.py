
import numpy as np
from scipy.io import wavfile
from scipy import signal

path = r"E:/syowa/anokoro/shorts-01/音声/ambient_minimal_norm.wav"
sr, data = wavfile.read(path)
print("sample_rate", sr, "shape", data.shape, "dtype", data.dtype, "duration", data.shape[0]/sr)
x = data.astype(np.float64)
if x.ndim > 1:
    x = x.mean(axis=1)
x = x / (np.max(np.abs(x)) + 1e-12)
print("peak", np.max(np.abs(data)), "rms", np.sqrt(np.mean(x**2)), "dc", np.mean(x))
print("clip_count", np.sum(np.abs(data) >= 32760) if data.dtype==np.int16 else "n/a")

# RMS envelope
frame = 2048
hop = 512
n_frames = 1 + (len(x)-frame)//hop
rms = np.array([np.sqrt(np.mean(x[i:i+frame]**2)) for i in range(0, len(x)-frame, hop)])
t_rms = np.arange(len(rms))*hop/sr
# top peaks
order = np.argsort(rms)[::-1][:15]
print("\nTop RMS frames (time, rms):")
for i in order:
    print(f"  {t_rms[i]:7.2f}s  rms={rms[i]:.4f}")

# Spectral flux onset detection
f, tt, Z = signal.stft(x, fs=sr, nperseg=2048, noverlap=1536)
mag = np.abs(Z)
flux = np.sum(np.diff(mag, axis=1, prepend=mag[:,0:1])**2, axis=0)
flux = (flux - np.median(flux)) / (np.std(flux)+1e-12)
# peak pick
from scipy.signal import find_peaks
peaks, props = find_peaks(flux, height=2.0, distance=int(0.3*sr/512))
print("\nOnset peaks (time, flux_z):")
for p in peaks:
    print(f"  {tt[p]:7.2f}s  z={flux[p]:.2f}")
print("num onsets", len(peaks))
# Save envelope arrays
np.save("E:/syowa/anokoro/shorts-01/音声/rms.npy", rms)
np.save("E:/syowa/anokoro/shorts-01/音声/t_rms.npy", t_rms)
np.save("E:/syowa/anokoro/shorts-01/音声/flux.npy", flux)
np.save("E:/syowa/anokoro/shorts-01/音声/t_flux.npy", tt)
