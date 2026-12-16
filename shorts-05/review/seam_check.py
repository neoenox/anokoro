from PIL import Image
from pathlib import Path
d=Path(r"E:\syowa\anokoro\shorts-05\review")
for fn in ["sheet_28_37_33.000s.png","sheet_28_37_35.000s.png","sheet_00_15_0.000s.png"]:
    im=Image.open(d/fn).convert("L")
    w,h=im.size
    y=int(h*0.86)
    vals=[sum(im.getpixel((x,yy)) for yy in range(y-3,y+4))/7 for x in range(w)]
    # largest adjacent jumps near centre
    jumps=sorted(((abs(vals[x+1]-vals[x]),x,round(vals[x],1),round(vals[x+1],1)) for x in range(w-1)), reverse=True)[:8]
    print(fn, "w",w,"y",y,"top jumps",jumps)
