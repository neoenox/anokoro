
from PIL import Image
import numpy as np
from scipy import ndimage

im = Image.open(r"E:/syowa/anokoro/shorts-01/frame_v3f_3s.png")
a = np.array(im).astype(float)
gray = a[:,:,0]*0.299 + a[:,:,1]*0.587 + a[:,:,2]*0.114
gx = np.abs(np.diff(gray, axis=1))  # (H, W-1)
gy = np.abs(np.diff(gray, axis=0))  # (H-1, W)
# align to (H-1, W-1)
g = gx[:gray.shape[0]-1, :gray.shape[1]-1] + gy[:gray.shape[0]-1, :gray.shape[1]-1]
edges = (g > 12)
labeled,n = ndimage.label(edges[:200,:400])
comps=[]
for i in range(1,n+1):
    ys,xs = np.where(labeled==i)
    if 15 <= len(xs) <= 500:
        comps.append((len(xs), xs.min(), xs.max(), ys.min(), ys.max()))
comps.sort(key=lambda c: (c[3], c[1]))
for c in comps:
    print(f"  size={c[0]:4d}  x={c[1]:4d}-{c[2]:4d}  y={c[3]:4d}-{c[4]:4d}")
