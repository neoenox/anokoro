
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

# hp80 + duck
b,a = signal.butter(4, 80/(sr/2), btype='high')
y = signal.filtfilt(b,a,x)
# duck envelope
gain=np.ones(len(y))
for t in [2.01,7.01,17.00,22.01,27.00,31.51]:
    s=int((t-0.05)*sr); e=int((t+0.65)*sr)
    att=int(0.1*sr); rel=int(0.15*sr)
    for i in range(s,min(s+att,len(gain))): gain[i]*=(1-(i-s)/att*0.9)
    for i in range(s+att,min(e-rel,len(gain))): gain[i]*=0.1
    for i in range(e-rel,min(e,len(gain))): gain[i]*=0.1+0.9*(i-(e-rel))/rel
bb,aa=signal.butter(2,5/(sr/2),btype='low')
gain=signal.filtfilt(bb,aa,gain)
gain=np.clip(gain,0.05,1.0)
y2=y*gain
y2=y2*(np.max(np.abs(x))/(np.max(np.abs(y2))+1e-12))
wavfile.write(r"E:/syowa/anokoro/shorts-01/音声/ambient_minimal_clean_hp80_duck.wav", sr, np.clip(y2,-32768,32767).astype(np.int16))
print("hp80+duck onsets:", onsets(y2,sr))

# hp100 alone
b,a=signal.butter(4,100/(sr/2),btype='high')
y3=signal.filtfilt(b,a,x)
y3=y3*(np.max(np.abs(x))/(np.max(np.abs(y3))+1e-12))
wavfile.write(r"E:/syowa/anokoro/shorts-01/音声/ambient_minimal_clean_hp100.wav", sr, np.clip(y3,-32768,32767).astype(np.int16))
print("hp100 onsets:", onsets(y3,sr))
