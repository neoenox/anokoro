
from PIL import Image
import numpy as np
im = Image.open(r"E:/syowa/anokoro/shorts-01/frame_5s.png")
a = np.array(im)
h,w = a.shape[:2]
# top center band where year label should be
band = a[0:int(h*0.25), int(w*0.25):int(w*0.75)]
near_white = np.sum((band[:,:,0]>200)&(band[:,:,1]>200)&(band[:,:,2]>200))
total = band.shape[0]*band.shape[1]
print("frame size", w, h)
print("near-white pixels in top-center band:", near_white, "/", total, "=", round(100*near_white/total,2), "%")
# also check top-left region (original label area)
tl = a[0:120, 0:220]
nw2 = np.sum((tl[:,:,0]>200)&(tl[:,:,1]>200)&(tl[:,:,2]>200))
print("near-white in top-left (orig label area):", nw2, "/", tl.shape[0]*tl.shape[1])
