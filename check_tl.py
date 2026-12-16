
from PIL import Image
import numpy as np
im = Image.open(r"E:/syowa/anokoro/shorts-01/frame_v3l_3s.png")
a = np.array(im)
# top-left region
for (x0,x1,y0,y1) in [(0,260,0,120),(0,120,0,60),(0,80,0,40)]:
    r = a[y0:y1, x0:x1]
    print(f"region x={x0}-{x1} y={y0}-{y1}: mean={r.mean():.1f} std={r.std():.1f} min={r.min()} max={r.max()}")
# find high-contrast edges via gradient magnitude
gray = a[:,:,0]*0.299 + a[:,:,1]*0.587 + a[:,:,2]*0.114
gx = np.abs(np.diff(gray, axis=1))
gy = np.abs(np.diff(gray, axis=0))
# top-left quadrant gradient energy
g = gx[:120,:260] + gy[:119,:260]
print("gradient energy top-left 260x120:", round(float(g.mean()),2))
print("gradient energy center band:", round(float((gx[900:1100,400:680]+gy[899:1099,400:680]).mean()),2))
