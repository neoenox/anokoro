
import numpy as np
from scipy.io import wavfile
from scipy import signal

path = r"E:/syowa/anokoro/shorts-01/音声/ambient_minimal_norm.wav"
sr, data = wavfile.read(path)
x = data.astype(np.float64)
if x.ndim>1: x=x.mean(axis=1)
# high-pass 80 Hz
b,a = signal.butter(4, 80/(sr/2), btype='high')
y = signal.filtfilt(b,a,x)
# normalize to original peak
y = y * (np.max(np.abs(x))/(np.max(np.abs(y))+1e-12))
out = np.clip(y, -32768, 32767).astype(np.int16)
wavfile.write(r"E:/syowa/anokoro/shorts-01/音声/ambient_minimal_clean_hp80.wav", sr, out.reshape(-1,1) if data.ndim>1 else out)
print("written hp80")

# mute windows version with 50ms fade
y2 = x.copy()
onsets=[2.01,7.01,17.00,22.01,27.00,31.51]
fade=0.05
for t in onsets:
    s=int((t-0.1)*sr); e=int((t+0.3)*sr)
    # fade in/out
    L=int(fade*sr)
    y2[s:s+L] *= np.linspace(0,1,L)
    y2[e-L:e] *= np.linspace(1,0,L)
    y2[s+L:e-L]=0
y2 = y2 * (np.max(np.abs(x))/(np.max(np.abs(y2))+1e-12))
out2 = np.clip(y2, -32768, 32767).astype(np.int16)
wavfile.write(r"E:/syowa/anokoro/shorts-01/音声/ambient_minimal_clean_mute.wav", sr, out2.reshape(-1,1) if data.ndim>1 else out2)
print("written mute")
