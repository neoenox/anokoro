
from PIL import Image
import numpy as np
from scipy import ndimage

a = np.array(Image.open(r"E:/syowa/anokoro/shorts-01/frame_v3f_3s.png"))
b = np.array(Image.open(r"E:/syowa/anokoro/shorts-01/frame_v3k_3s.png"))
diff = np.abs(a.astype(int)-b.astype(int)).mean(axis=2)
mask = diff > 15
labeled, n = ndimage.label(mask)
print(f"num changed components: {n}")
comps=[]
for i in range(1,n+1):
    ys,xs = np.where(labeled==i)
    if len(xs) < 50: continue
    comps.append((len(xs), xs.min(), xs.max(), ys.min(), ys.max()))
comps.sort(key=lambda c: c[3])
for c in comps[:20]:
    print(f"  size={c[0]:5d}  x={c[1]:4d}-{c[2]:4d}  y={c[3]:4d}-{c[4]:4d}")
