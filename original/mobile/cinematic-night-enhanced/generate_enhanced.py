"""Cinematic Night Enhanced. Encoded SDR sRGB input and output."""
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parent.parent))
import generate as g
S=g.smoothstep
def transform(srgb):
    """Apply the approved Blue Hour design as a global RGB transform."""
    shape=np.shape(srgb)
    rgb=np.asarray(srgb,dtype=np.float64).reshape(-1,3)
    assert np.all(np.isfinite(rgb)) and 0<=rgb.min()<=rgb.max()<=1
    linear=g.decode_srgb(rgb)
    # Smooth blue boundary premix prevents the nonconvex blue-cusp excursion.
    blue=S(.05,.22,rgb[:,2]-np.maximum(rgb[:,0],rgb[:,1]))
    premix=(.10*blue*(1-S(.015,.15,rgb.min(axis=1))))[:,None]
    y=(linear@np.array([.2126,.7152,.0722]))[:,None]
    lab=g.to_oklab(linear*(1-premix)+y*premix)
    l=np.clip(lab[:,0],0,1);ab=lab[:,1:].copy()
    ab[rgb.min(axis=1)==rgb.max(axis=1)]=0
    c=np.linalg.norm(ab,axis=1);h=np.arctan2(ab[:,1],ab[:,0])
    def hue(center,width):
        return np.exp((np.cos(g.hue_distance(h,center))-1)/np.deg2rad(width)**2)
    cool,green,warm,skin=hue(255,49),hue(145,34),hue(65,39),hue(48,25)
    skin*=S(.015,.09,c)*(1-S(.16,.24,c))
    edge=S(0,.22,rgb.min(axis=1))*S(0,.24,1-rgb.max(axis=1))
    # Smooth confidence so hue-dependent lightness/tint vanishes at grey and at high chroma.
    chromatic=S(.007,.045,c)*(1-S(.13,.24,c))
    amber_window=S(.32,.56,l)*(1-S(.79,.98,l))
    ambient_window=S(.29,.55,l)*(1-S(.84,.99,l))
    # Print-like toe/shoulder: denser middle values, soft highlight roll-off.
    delta=g.tone(l,.90,-.035)-l
    delta-=.19*l*(1-l)*S(.65,.96,l)
    delta+=.035*warm*chromatic*amber_window*(1-.4*skin)
    delta-=.075*cool*chromatic*ambient_window
    # More conservative gamut-room guard for saturated blues.
    room=np.where(delta>=0,1-rgb.max(axis=1),rgb.min(axis=1))
    lab[:,0]=l+delta*S(0,.22,room)
    # Steel/indigo palette: do not make the sky yellow. Keep vivid signs, saturated reds and blues.
    green_muting=.20*green*edge*(1-S(.10,.23,c))
    color=ab*(1-.065*(1-skin)-green_muting)[:,None]
    cool_mix=.24*cool*edge*S(.012,.06,c)*(1-S(.085,.21,c))*(1-S(.78,.98,l))
    warm_mix=.17*warm*edge*S(.012,.065,c)*(1-S(.12,.24,c))*(1-.7*skin)*amber_window
    direction=lambda deg:np.array([np.cos(np.deg2rad(deg)),np.sin(np.deg2rad(deg))])
    color=(1-cool_mix-warm_mix)[:,None]*color+c[:,None]*(cool_mix[:,None]*direction(253)+warm_mix[:,None]*direction(63))
    # Low-mid chroma neutral ambient shading; leave shadow floor and bright whites alone.
    tint_window=S(.15,.32,l)*(1-S(.46,.72,l))
    tint=tint_window*edge*(1-.90*S(.025,.13,c))*(1-.90*skin)
    color += tint[:,None]*np.array((-.008,-.033))
    # Only existing warm hues get warm light; avoid a global warmth cast on the sky.
    practical=amber_window*warm*chromatic*edge*(1-.60*skin)
    color+=practical[:,None]*np.array([.012,.020])
    lab[:,1:]=color
    out=g.encode_srgb(g.gamut_map(lab))
    out[np.all(rgb==0,axis=1)]=0
    out[np.all(rgb==1,axis=1)]=1
    return out.reshape(shape)

def cube(path):
    values=transform(g.grid())
    with Path(path).open('w',encoding='ascii',newline='\n') as out:
        out.write('# LUTBridge original creative SDR sRGB transform\n# Author: Aamir Khan (@iamaamir) - LUTBridge\n# Project: https://github.com/iamaamir/lutbridge\nTITLE "LUTBridge Cinematic Night Enhanced"\nLUT_3D_SIZE 33\nDOMAIN_MIN 0.0 0.0 0.0\nDOMAIN_MAX 1.0 1.0 1.0\n')
        np.savetxt(out,values.reshape(-1,3),fmt='%.8f')
    return values

if __name__ == "__main__":
    cube(Path(__file__).resolve().parent / "cinematic-night-enhanced.cube")
