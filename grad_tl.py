
from PIL import Image
import numpy as np
from scipy import ndimage

im = Image.open(r"E:/syowa/anokoro/shorts-01/frame_v3f_3s.png")
a = np.array(im).astype(float)
gray = a[:,:,0]*0.299 + a[:,:,1]*0.587 + a[:,:,2]*0.114
gx = np.abs(np.diff(gray, axis=1))  # (H, W-1)
gy = np.abs(np.diff(gray, axis=0))  # (H-1, W)
# top-left region 0-260 x 0-120
g_tl = (gx[:119,:259] + gy[:119,:259]).mean()
# top-center label area (approx where large label is)
g_tc = (gx[100:160,400:680] + gy[99:159,400:680]).mean()
# wall region
g_wall = (gx[300:400,200:400] + gy[299:399,200:400]).mean()
print(f"grad top-left (0-260,0-120): {g_tl:.2f}")
print(f"grad top-center label area: {g_tc:.2f}")
print(f"grad wall (200-400,300-400): {g_wall:.2f}")
# edge components in top-left 260x120
edges = ((gx[:,:-1] + gy[:-1,:]) > 20)
labeled,n = ndimage.label(edges[:119,:259])
print("edge components in top-left 260x120:", n)
sizes=[]
for i in range(1,n+1):
    ys,xs = np.where(labeled==i)
    if len(xs)>=20:
        sizes.append((len(xs), xs.min(), xs.max(), ys.min(), ys.max()))
sizes.sort(reverse=True)
for s in sizes[:12]:
    print("  ", s)
