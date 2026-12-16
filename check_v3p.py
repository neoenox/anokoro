
from PIL import Image
import numpy as np
a = np.array(Image.open(r"E:/syowa/anokoro/shorts-01/frame_v3p_3s.png"))
for (x0,x1,y0,y1,name) in [(0,220,0,110,"top-left"),(300,760,100,400,"top-center label area")]:
    r = a[y0:y1,x0:x1]
    nw = np.sum((r[:,:,0]>200)&(r[:,:,1]>200)&(r[:,:,2]>200))
    print(name, "near-white:", nw, "/", r.shape[0]*r.shape[1])
