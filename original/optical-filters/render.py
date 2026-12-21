"""Create optical-filter comparisons on LUTBridge's sRGB photographs."""
from pathlib import Path
import argparse
import json
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from generate import WEIGHTS, NEUTRAL, monochrome, read_cube, sample_cube

root = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--source", type=Path, default=root.parents[1]/"lightroom"/"comparison")
args=parser.parse_args()
src=args.source
files = {"orange-building": src/"reference.jpg", **{
    name: src/"showcases"/f"{name}.jpg" for name in
    ("temple","beach","portrait","night-street","rampur-station","snow-mountain","atrium")}}
selected = {"red":"snow-mountain","green":"orange-building","blue":"portrait"}
luts={name:read_cube(root/name/f"optical-{name}.cube") for name in WEIGHTS}
(root/"validation").mkdir(exist_ok=True)


def font(n, bold=False):
    try:
        return ImageFont.truetype("DejaVuSans"+("-Bold" if bold else "")+".ttf",n)
    except OSError:
        return ImageFont.load_default(size=n)


def image8(rgb):
    return Image.fromarray(np.rint(np.clip(rgb, 0, 1)*255).astype(np.uint8))


def place(canvas, image, x, y, w, h):
    thumb=image.copy()
    thumb.thumbnail((w,h), Image.Resampling.LANCZOS)
    canvas.paste(thumb,(x+(w-thumb.width)//2,y+(h-thumb.height)//2))


review=Image.new("RGB",(1500,8*225+60),"#f5f4f0")
draw=ImageDraw.Draw(review)
draw.text((12,10),"LUTBridge | Optical-filter responses",font=font(28,True),fill="#222")
icc=None
metrics={}
common={}
showcases={}
for j,(key,path) in enumerate(files.items()):
    with Image.open(path) as im:
        icc=im.info["icc_profile"]
        source=im.convert("RGB")
    rgb=np.asarray(source,dtype=np.float64)/255
    modes={"Source":source,"Neutral B&W":image8(monochrome(rgb,NEUTRAL))}
    for name,lut in luts.items():
        output=image8(sample_cube(lut,rgb))
        modes[name.title()+" filter"]=output
        arr=np.asarray(output)
        assert np.max(np.ptp(arr,axis=-1)) == 0
        metrics[f"{key}/{name}"]={
            "mean_8bit_gray":float(arr[...,0].mean()),
            "black_pixels_pct":float(np.mean(arr[...,0]==0)*100),
            "white_pixels_pct":float(np.mean(arr[...,0]==255)*100)}
        if key=="orange-building":
            output.save(root/name/"comparison.jpg",quality=90,subsampling=0,optimize=True,icc_profile=icc)
        if selected[name]==key:
            output.save(root/name/"showcase.jpg",quality=90,subsampling=0,optimize=True,icc_profile=icc)
            showcases[name]=(source,output)
    if key=="orange-building":
        common=modes
    y=55+j*225
    for i,(label,img) in enumerate(modes.items()):
        place(review,img,300*i+5,y,290,195)
        draw.text((300*i+10,y+198),key if i==0 else label,font=font(15),fill="#222")
review.save(root/"validation"/"all-photos.jpg",quality=87,optimize=True,icc_profile=icc)
(root/"validation"/"photo-metrics.json").write_text(json.dumps(metrics,indent=2)+"\n")

# Same-color photograph and neutral baseline above the three optical responses.
sheet=Image.new("RGB",(1800,730),"#f5f4f0");d=ImageDraw.Draw(sheet)
d.text((20,10),"LUTBridge | Red, green and blue optical-filter approximations",font=font(30,True),fill="#222")
for i,(label,img) in enumerate(common.items()):
    x=300+i*600 if i<2 else (i-2)*600
    y=55 if i<2 else 385
    place(sheet,img,x+10,y,580,287)
    d.text((x+10,y+291),label,font=font(21,True),fill="#222")
sheet.save(root/"comparison.jpg",quality=87,subsampling=0,optimize=True,icc_profile=icc)

# Three selected before/after pairs.
sheet=Image.new("RGB",(1740,520),"#f5f4f0");d=ImageDraw.Draw(sheet)
d.text((20,10),"Optical-filter showcases | Source (left) and filtered monochrome (right)",font=font(27,True),fill="#222")
for i,name in enumerate(WEIGHTS):
    pair=showcases[name]
    x=i*580;d.text((x+12,64),name.title()+" filter",font=font(24,True),fill="#222")
    for k,img in enumerate(pair):
        place(sheet,img,x+10+k*282,100,274,390)
sheet.save(root/"showcases.jpg",quality=88,subsampling=0,optimize=True,icc_profile=icc)

swatches = [
    ("Black",(0,0,0)),("Deep gray",(32,32,32)),("Dark gray",(64,64,64)),
    ("Mid gray",(128,128,128)),("Light gray",(192,192,192)),("White",(255,255,255)),
    ("Red",(255,0,0)),("Green",(0,255,0)),("Blue",(0,0,255)),
    ("Cyan",(0,255,255)),("Magenta",(255,0,255)),("Yellow",(255,255,0)),
    ("Light skin-like",(215,166,131)),("Deep skin-like",(96,61,43)),
    ("Foliage",(80,120,50)),("Sky",(85,155,210)),
]
samples=np.array([rgb for _,rgb in swatches])/255
outputs={"neutral":np.rint(monochrome(samples,NEUTRAL)[:,0]*255).astype(int).tolist()}
outputs.update({name:np.rint(sample_cube(lut,samples)[:,0]*255).astype(int).tolist() for name,lut in luts.items()})
rows=[{"sample":label,"input":list(rgb),**{name:values[i] for name,values in outputs.items()}}
      for i,(label,rgb) in enumerate(swatches)]
(root/"validation"/"swatches.json").write_text(json.dumps(rows,indent=2)+"\n")
chart=Image.new("RGB",(1180,900),"#f5f4f0");d=ImageDraw.Draw(chart)
d.text((16,12),"Color response | 8-bit sRGB",font=font(30,True),fill="#222")
cols=["Input","Neutral B&W","Red","Green","Blue"]
xs=[260,440,620,800,980]
for x,title in zip(xs,cols):d.text((x,59),title,font=font(18,True),fill="#222")
for i,row in enumerate(rows):
    y=90+i*49
    d.text((16,y+12),row["sample"],font=font(17),fill="#222")
    colors=[tuple(row["input"])]+[(row[name],)*3 for name in outputs]
    for x,color in zip(xs,colors):
        d.rectangle((x,y,x+90,y+40),fill=color)
        label=",".join(map(str,color)) if x==260 else str(color[0])
        d.text((x+94,y+11),label,font=font(13),fill="#222")
chart.save(root/"color-conversion.png",optimize=True,icc_profile=icc)
