
from PIL import Image
import numpy as np
a = np.array(Image.open(r"E:/syowa/anokoro/shorts-01/frame_v3f_3s.png")).astype(float)
b = np.array(Image.open(r"E:/syowa/anokoro/shorts-01/frame_v3n_3s.png")).astype(float)
diff = np.abs(a-b).mean(axis=2)
mask = diff > 5
ys,xs = np.where(mask)
print("changed bbox: x", xs.min(), xs.max(), "y", ys.min(), ys.max())
print("total changed:", len(xs))
# find contiguous changed regions
from scipy import ndimage
labeled,n = ndimage.label(mask)
print("num components:", n)
comps=[]
for i in range(1,n+1):
    ys2,xs2=np.where(labeled==i)
    if len(xs2)>=50:
        comps.append((len(xs2), xs2.min(), xs2.max(), ys2.min(), ys2.max()))
comps.sort(key=lambda c: c[3])
for c in comps[:15]:
    print(f"  size={c[0]:5d}  x={c[1]:4d}-{c[2]:4d}  y={c[3]:4d}-{c[4]:4d}")
