
from PIL import Image
import numpy as np
from scipy import ndimage

for tag in ["v3k_3s"]:
    im = Image.open(f"E:/syowa/anokoro/shorts-01/frame_{tag}.png")
    a = np.array(im)
    white = (a[:,:,0]>200)&(a[:,:,1]>200)&(a[:,:,2]>200)
    labeled, n = ndimage.label(white)
    comps=[]
    for i in range(1,n+1):
        ys,xs = np.where(labeled==i)
        if 30 <= len(xs) <= 5000:
            comps.append((len(xs), xs.min(), xs.max(), ys.min(), ys.max()))
    comps.sort(key=lambda c: c[1])
    print(f"=== {tag}: {len(comps)} text-sized components ===")
    for sz,xmin,xmax,ymin,ymax in comps[:20]:
        print(f"  size={sz:4d}  x={xmin:4d}-{xmax:4d}  y={ymin:4d}-{ymax:4d}")
