
import numpy as np
from PIL import Image
from scipy import ndimage

for t in [3,8,13,18,23,28]:
    im = Image.open(f"E:/syowa/anokoro/shorts-01/frame_{t}s.png")
    a = np.array(im)
    # near-white mask
    white = (a[:,:,0]>180)&(a[:,:,1]>180)&(a[:,:,2]>180)
    labeled, n = ndimage.label(white)
    print(f"=== t={t}s: {n} white clusters ===")
    sizes = []
    for i in range(1, n+1):
        ys, xs = np.where(labeled==i)
        if len(xs) < 20: continue
        sizes.append((len(xs), xs.min(), xs.max(), ys.min(), ys.max()))
    sizes.sort(reverse=True)
    for sz,xmin,xmax,ymin,ymax in sizes[:8]:
        print(f"  size={sz:5d}  x={xmin:4d}-{xmax:4d}  y={ymin:4d}-{ymax:4d}")
