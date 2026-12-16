
from PIL import Image
import numpy as np
from scipy import ndimage

im = Image.open(r"E:/syowa/anokoro/shorts-01/frame_v3f_3s.png")
a = np.array(im).astype(float)
gray = a[:,:,0]*0.299 + a[:,:,1]*0.587 + a[:,:,2]*0.114
gx = np.abs(np.diff(gray, axis=1))
gy = np.abs(np.diff(gray, axis=0))
# top-left 300x150
edges = ((gx[:149,:299] + gy[:149,:299]) > 15)
labeled, n = ndimage.label(edges)
print("edge components in top-left 300x150:", n)
comps=[]
for i in range(1,n+1):
    ys,xs = np.where(labeled==i)
    if len(xs) >= 15:
        comps.append((len(xs), xs.min(), xs.max(), ys.min(), ys.max()))
comps.sort(key=lambda c: c[1])
for c in comps[:25]:
    print(f"  size={c[0]:4d}  x={c[1]:4d}-{c[2]:4d}  y={c[3]:4d}-{c[4]:4d}")
