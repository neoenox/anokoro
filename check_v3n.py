
from PIL import Image
import numpy as np
a = np.array(Image.open(r"E:/syowa/anokoro/shorts-01/frame_v3f_3s.png")).astype(float)
b = np.array(Image.open(r"E:/syowa/anokoro/shorts-01/frame_v3n_3s.png")).astype(float)
diff = np.abs(a-b).mean(axis=2)
print("max diff:", round(diff.max(),2), "pixels>5:", np.sum(diff>5))
# top 110px region
tl = diff[:110,:]
print("top 110px changed pixels (>5):", np.sum(tl>5), "max diff:", round(tl.max(),2))
# near-white in top-left 200x100
nw = np.sum((b[:100,:200,0]>200)&(b[:100,:200,1]>200)&(b[:100,:200,2]>200))
print("near-white in top-left 200x100:", nw)
