"""Teal & Orange Enhanced. Encoded SDR sRGB input and output."""
from pathlib import Path
import sys
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parent.parent))
import generate as g
S=g.smoothstep
def transform(srgb):
    """Apply the approved Ember design as a global RGB transform."""
    shape=np.shape(srgb)
    rgb=np.asarray(srgb,dtype=np.float64).reshape(-1,3)
    assert np.all(np.isfinite(rgb)) and 0<=rgb.min()<=rgb.max()<=1
    r,gc,b=rgb.T
    # Bounded encoded-RGB blue-to-teal crossfeed. The shift is continuous
    # even for saturated blue; it does not disappear at the red=0 boundary.
    # Both modified channels are convex combinations of B and G.
    blue_excess=(b-gc)*S(0,.24,b-gc)
    blue_color=S(0,.50,b-r)
    mixed=rgb.copy()
    mixed[:,1]+=.49*blue_color*blue_excess
    mixed[:,2]-=.21*blue_color*blue_excess
    lo=mixed.min(axis=1);hi=mixed.max(axis=1)
    linear=g.decode_srgb(mixed)
    blue=S(.05,.22,mixed[:,2]-np.maximum(mixed[:,0],mixed[:,1]))
    premix=(.10*blue*(1-S(.015,.15,lo)))[:,None]
    y=(linear@np.array([.2126,.7152,.0722]))[:,None]
    lab=g.to_oklab(linear*(1-premix)+y*premix)
    l=np.clip(lab[:,0],0,1);v=lab[:,1:].copy()
    v[lo==hi]=0
    c=np.linalg.norm(v,axis=1);h=np.arctan2(v[:,1],v[:,0])
    def hue(center,width):
        return np.exp((np.cos(g.hue_distance(h,center))-1)/np.deg2rad(width)**2)
    cool=hue(220,60);warm=hue(58,40);green=hue(145,34)
    skin=hue(47,26)*S(.015,.065,c)*(1-S(.15,.25,c))
    confidence=S(.009,.045,c)
    edge=S(0,.22,lo)*S(0,.24,1-hi)
    mid=S(.22,.47,l)*(1-S(.80,.99,l))
    warm_light=S(.30,.56,l)*(1-S(.81,.99,l))
    delta=g.tone(l,.86,.018)-l
    delta-=.030*cool*confidence*mid
    original_l=g.to_oklab(g.decode_srgb(rgb))[:,0]
    delta-=.43*(l-original_l)*S(.03,.22,b-gc)*blue_color
    delta+=.035*warm*confidence*warm_light*(1-.70*skin)
    delta-=.10*l*(1-l)*S(.62,.97,l)
    room=np.where(delta>=0,1-hi,lo)
    lab[:,0]=l+delta*S(0,.24,room)
    # Slightly mute greens, keep warm/skin-like hues distinct. Crossfeed
    # establishes the blue palette; do not hue-rotate a saturated blue cusp.
    chroma=.98-.07*cool*confidence-.15*green*confidence*edge
    chroma+=(.08*warm*confidence*edge*(1-.80*skin))
    col=v*chroma[:,None]
    shade=S(.09,.25,l)*(1-S(.43,.73,l))
    tint=shade*edge*(1-.90*S(.025,.15,c))*(1-.90*skin)
    col+=tint[:,None]*.026*np.array([-.96,-.28])
    amber=warm_light*edge*warm*confidence*(1-.85*skin)*(1-S(.13,.24,c))
    col+=amber[:,None]*np.array([.019,.026])
    lab[:,1:]=col
    out=g.encode_srgb(g.gamut_map(lab))
    out[np.all(rgb==0,axis=1)]=0
    out[np.all(rgb==1,axis=1)]=1
    return out.reshape(shape)
def cube(path):
    values=transform(g.grid())
    with Path(path).open('w',encoding='ascii',newline='\n') as f:
        f.write('# LUTBridge original creative SDR sRGB transform\n# Author: Aamir Khan (@iamaamir) - LUTBridge\n# Project: https://github.com/iamaamir/lutbridge\nTITLE "LUTBridge Teal & Orange Enhanced"\nLUT_3D_SIZE 33\nDOMAIN_MIN 0.0 0.0 0.0\nDOMAIN_MAX 1.0 1.0 1.0\n')
        np.savetxt(f,values.reshape(-1,3),fmt='%.8f')
    return values

if __name__ == "__main__":
    cube(Path(__file__).resolve().parent / "teal-orange-enhanced.cube")
