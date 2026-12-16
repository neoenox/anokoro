
from PIL import Image
import numpy as np
im = Image.open(r"E:/syowa/anokoro/shorts-01/frame_v3k_3s.png")
a = np.array(im)
white = (a[:,:,0]>200)&(a[:,:,1]>200)&(a[:,:,2]>200)
# find bounding box of white pixels
ys, xs = np.where(white)
if len(xs)==0:
    print("NO white pixels at all")
else:
    print("white bbox: x", xs.min(), xs.max(), "y", ys.min(), ys.max(), "count", len(xs))
    # top-left 200x100 region
    tl = white[:100,:220]
    print("white in top-left 220x100:", np.sum(tl))
