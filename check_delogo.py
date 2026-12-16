
from PIL import Image
import numpy as np
a = np.array(Image.open(r"E:/syowa/anokoro/shorts-01/frame_v3f_3s.png"))
b = np.array(Image.open(r"E:/syowa/anokoro/frame_v3f_3s_delogo.png"))
diff = np.abs(a.astype(int)-b.astype(int)).mean(axis=2)
print("max diff:", diff.max(), "mean diff:", round(diff.mean(),3))
print("pixels changed (>5):", np.sum(diff>5))
tl = diff[:100,:220]
print("top-left changed pixels:", np.sum(tl>5), "max diff in TL:", tl.max())
# show where changes are
ys,xs = np.where(diff>5)
if len(xs)>0:
    print("changed bbox: x", xs.min(), xs.max(), "y", ys.min(), ys.max())
