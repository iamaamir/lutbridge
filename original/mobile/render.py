from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import argparse
import numpy as np, json, tempfile
import generate as g
root=Path(__file__).resolve().parent
parser=argparse.ArgumentParser(description="Render published CUBE files on LUTBridge's sRGB source photos.")
parser.add_argument("--source", type=Path, default=root.parents[1]/"lightroom"/"comparison")
args=parser.parse_args()
src=args.source
files={'orange-building':src/'reference.jpg', **{x:src/'showcases'/f'{x}.jpg' for x in ['temple','beach','portrait','night-street','rampur-station','snow-mountain','atrium']}}
scratch=tempfile.TemporaryDirectory(); variants=Path(scratch.name)
show={'documentary':'temple','portrait':'portrait','cinematic-night':'night-street','silver-gelatin':'snow-mountain','teal-orange':'night-street','bleach-bypass':'atrium','cross-process':'beach','vintage-fade':'rampur-station','golden-hour':'beach'}
img_metrics={}
for name,path in files.items():
    im=Image.open(path).convert('RGB'); rgb=np.asarray(im)/255
    for look in g.LOOKS:
        values=g.read_cube(root/look/f'{look}.cube')
        out=g.sample_cube(values,rgb)
        rounded=np.rint(np.clip(out,0,1)*255).astype(np.uint8)
        out_img=Image.fromarray(rounded)
        out_img.save(variants/f'{name}-{look}.jpg',quality=88,subsampling=0,optimize=True,icc_profile=Image.open(path).info['icc_profile'])
        img_metrics[f'{name}/{look}']={
            'input_pixels_any_channel_at_endpoint_pct': float(np.mean(np.any((rgb==0)|(rgb==1),axis=-1))*100),
            'output_pixels_any_channel_at_endpoint_pct': float(np.mean(np.any((rounded==0)|(rounded==255),axis=-1))*100),
            'output_pixels_all_black_pct': float(np.mean(np.all(rounded==0,axis=-1))*100),
            'output_pixels_all_white_pct': float(np.mean(np.all(rounded==255,axis=-1))*100),
        }
        if show[look]==name:
            out_img.save(root/look/'showcase.jpg',quality=90,subsampling=0,optimize=True,icc_profile=Image.open(path).info['icc_profile'])
        if name=='orange-building':
            out_img.save(root/look/'comparison.jpg',quality=90,subsampling=0,optimize=True,icc_profile=Image.open(path).info['icc_profile'])
def font(n,b=False):
    try:
        return ImageFont.truetype('DejaVuSans'+('-Bold' if b else '')+'.ttf',n)
    except OSError:
        return ImageFont.load_default(size=n)
def pair_sheet():
    sheet=Image.new('RGB',(1800,1195),'#f5f4f0'); d=ImageDraw.Draw(sheet)
    d.text((24,15),'LUTBridge | Original mobile collection',font=font(32,True),fill='#242424')
    d.text((24,59),'Source (left) / Original LUT at 100% (right)',font=font(21),fill='#525252')
    for i,look in enumerate(g.LOOKS):
        x=(i%3)*600;y=(i//3)*365+100
        d.text((x+20,y),g.NAMES[look],font=font(26,True),fill='#242424')
        for k,path in enumerate([files[show[look]],root/look/'showcase.jpg']):
            im=Image.open(path); im.thumbnail((280,300),Image.Resampling.LANCZOS)
            sheet.paste(im,(x+16+k*289+(280-im.width)//2,y+42+(300-im.height)//2))
    sheet.save(root/'showcases.jpg',quality=86,subsampling=0,optimize=True,icc_profile=Image.open(files['portrait']).info['icc_profile'])
pair_sheet()

def review_sheet(looks, filename):
    sheet=Image.new('RGB',(300*(len(looks)+1),8*220+40),'#f5f4f0');d=ImageDraw.Draw(sheet)
    for j,(name,path) in enumerate(files.items()):
        y=j*220+35
        for i,p in enumerate([path]+[variants/f'{name}-{look}.jpg' for look in looks]):
            im=Image.open(p);im.thumbnail((288,192),Image.Resampling.LANCZOS)
            sheet.paste(im,(i*300+(300-im.width)//2,y+(192-im.height)//2))
            d.text((i*300+8,y+193),name if i==0 else g.NAMES[looks[i-1]],font=font(14),fill='#222')
    sheet.save(root/'validation'/filename,quality=85,optimize=True,icc_profile=Image.open(files['portrait']).info['icc_profile'])

review_sheet(g.LOOKS[:4], 'all-photos.jpg')
review_sheet(g.LOOKS[4:], 'all-classic-photos.jpg')
(root/'validation'/'photo-metrics.json').write_text(json.dumps(img_metrics,indent=2)+'\n')
# Common comparison: original at top, three-by-three outputs below.
sheet=Image.new('RGB',(1800,1370),'#f5f4f0');d=ImageDraw.Draw(sheet)
d.text((20,10),'LUTBridge | Same photograph, nine looks',font=font(32,True),fill='#222')
ims=[('Source',files['orange-building'])]+[(g.NAMES[k],root/k/'comparison.jpg') for k in g.LOOKS]
for i,(label,path) in enumerate(ims):
    if i==0: x,y,w=600,58,600
    else: x,y,w=((i-1)%3)*600,385+((i-1)//3)*320,600
    img=Image.open(path);img.thumbnail((580,288),Image.Resampling.LANCZOS);sheet.paste(img,(x+10,y))
    d.text((x+10,y+290),label,font=font(21,True),fill='#222')
sheet.save(root/'comparison.jpg',quality=85,subsampling=0,optimize=True,icc_profile=Image.open(files['orange-building']).info['icc_profile'])

# Representative colors; skin-like RGB values are not measured skin.
swatches = [
    ('Black',(0,0,0)),('Deep gray',(32,32,32)),('Dark gray',(64,64,64)),
    ('Mid gray',(128,128,128)),('Light gray',(192,192,192)),('White',(255,255,255)),
    ('Red',(255,0,0)),('Green',(0,255,0)),('Blue',(0,0,255)),
    ('Cyan',(0,255,255)),('Magenta',(255,0,255)),('Yellow',(255,255,0)),
    ('Light skin-like',(215,166,131)),('Deep skin-like',(96,61,43)),
    ('Foliage',(80,120,50)),('Sky',(85,155,210)),
]
swatch_input = np.array([rgb for _,rgb in swatches])
sample_report={}
for look in g.LOOKS:
    lut=g.read_cube(root/look/f'{look}.cube')
    output=np.rint(g.sample_cube(lut,swatch_input/255)*255).astype(int)
    canvas=Image.new('RGB',(1120,550),'#f5f4f0');draw=ImageDraw.Draw(canvas)
    draw.text((20,12),g.NAMES[look]+' | 8-bit sRGB',font=font(28,True),fill='#222')
    draw.text((20,48),'Input (left) / Output (right)',font=font(19),fill='#444')
    sample_report[look]=[]
    for i,((name,s),o) in enumerate(zip(swatches,output)):
        x=20+(i%4)*275;y=85+(i//4)*114
        draw.text((x,y),name,font=font(16,True),fill='#222')
        draw.rectangle((x,y+22,x+124,y+69),fill=s)
        draw.rectangle((x+128,y+22,x+252,y+69),fill=tuple(o))
        draw.text((x,y+73),','.join(map(str,s)),font=font(14),fill='#222')
        draw.text((x+128,y+73),','.join(map(str,o)),font=font(14),fill='#222')
        sample_report[look].append({'sample':name,'input':list(s),'output':o.tolist()})
    canvas.save(root/look/'color-conversion.png',optimize=True,icc_profile=Image.open(files['orange-building']).info['icc_profile'])
(root/'validation'/'swatches.json').write_text(json.dumps(sample_report,indent=2)+'\n')
