
from PIL import Image
import numpy as np
from scipy import ndimage

im = Image.open(r"E:/syowa/anokoro/shorts-01/frame_v3k_3s.png")
a = np.array(im)
white = (a[:,:,0]>180)&(a[:,:,1]>180)&(a[:,:,2]>180)
labeled, n = ndimage.label(white)
comps=[]
for i in range(1,n+1):
    ys,xs = np.where(labeled==i)
    if len(xs) < 30: continue
    comps.append((len(xs), xs.min(), xs.max(), ys.min(), ys.max()))
# focus on top region y<250
top = [c for c in comps if c[4] < 250]
top.sort(key=lambda c: c[1])
print("Top-region components (y<250):")
for c in top:
    print(f"  size={c[0]:5d}  x={c[1]:4d}-{c[2]:4d}  y={c[3]:4d}-{c[4]:4d}")
