
import numpy as np
from scipy.io import wavfile
from scipy import signal

path = r"E:/syowa/anokoro/shorts-01/音声/ambient_minimal_norm.wav"
sr, data = wavfile.read(path)
x = data.astype(np.float64)  # (N,2)
mono = x.mean(axis=1)
mono = mono/(np.max(np.abs(mono))+1e-12)

# gain envelope based on mono
gain = np.ones(len(mono))
for t in [2.01,7.01,17.00,22.01,27.00,31.51]:
    s=int((t-0.05)*sr); e=int((t+0.65)*sr)
    att=int(0.1*sr); rel=int(0.15*sr)
    for i in range(s,min(s+att,len(gain))): gain[i]*=(1-(i-s)/att*0.9)
    for i in range(s+att,min(e-rel,len(gain))): gain[i]*=0.1
    for i in range(e-rel,min(e,len(gain))): gain[i]*=0.1+0.9*(i-(e-rel))/rel
bb,aa=signal.butter(2,5/(sr/2),btype='low')
gain=signal.filtfilt(bb,aa,gain)
gain=np.clip(gain,0.05,1.0)

# high-pass 80 on each channel
b,a = signal.butter(4, 80/(sr/2), btype='high')
y = np.zeros_like(x)
for ch in range(x.shape[1]):
    y[:,ch] = signal.filtfilt(b,a,x[:,ch])
# apply gain
y = y * gain[:,None]
# normalize to original peak
y = y * (np.max(np.abs(x))/(np.max(np.abs(y))+1e-12))
out = np.clip(y, -32768, 32767).astype(np.int16)
wavfile.write(r"E:/syowa/anokoro/shorts-01/音声/ambient_minimal_clean_hp80_duck_stereo.wav", sr, out)
print("written stereo")
