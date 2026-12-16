
from PIL import Image
import numpy as np
a = np.array(Image.open(r"E:/syowa/anokoro/shorts-01/frame_v3f_0s.png")).astype(float)
b = np.array(Image.open(r"E:/syowa/anokoro/shorts-01/frame_v3f_3s.png")).astype(float)
diff = np.abs(a-b).mean(axis=2)
print("max diff:", diff.max(), "pixels >10:", np.sum(diff>10))
ys,xs = np.where(diff>10)
if len(xs)>0:
    print("changed bbox: x", xs.min(), xs.max(), "y", ys.min(), ys.max())
    # print histogram of x
    print("x distribution:", np.histogram(xs, bins=10, range=(0,1080))[0].tolist())
    print("y distribution:", np.histogram(ys, bins=10, range=(0,1920))[0].tolist())
