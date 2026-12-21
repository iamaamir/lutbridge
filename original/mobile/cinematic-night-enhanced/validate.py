from pathlib import Path
import json
import numpy as np
from generate_enhanced import g, transform

def validate(lut):
 r=np.random.default_rng(20261222)
 held=r.random((100000,3));dark=r.random((10000,3))*.06;bright=1-r.random((10000,3))*.06
 faces=r.random((12000,3));faces[np.arange(len(faces)),r.integers(0,3,len(faces))]=r.integers(0,2,len(faces))
 gray=np.repeat(np.linspace(0,1,4097)[:,None],3,axis=1)
 samples=np.vstack((held,dark,bright,faces,gray))
 direct=transform(samples);pred=g.sample_cube(lut,samples)
 assert np.all(np.isfinite(lut)) and np.min(lut)>=0 and np.max(lut)<=1
 assert np.all(lut[0,0,0]==0) and np.all(lut[-1,-1,-1]==1)
 assert np.max(np.abs(lut-transform(g.grid())))<=5.1e-9
 ramp=g.to_oklab(g.decode_srgb(pred[-len(gray):]))[:,0]
 rgb=np.abs(pred-direct)*255
 de=np.linalg.norm(g.to_oklab(g.decode_srgb(pred))-g.to_oklab(g.decode_srgb(direct)),axis=-1)
 m=dict(grid_size=33,held_out_random=len(held),stress_samples=len(samples)-len(held),mean_absolute_rgb_error_8bit_held_out=float(rgb[:len(held)].mean()),p95_absolute_rgb_error_8bit_held_out=float(np.percentile(rgb[:len(held)],95)),max_absolute_rgb_error_8bit_all=float(rgb.max()),p95_delta_ok_held_out=float(np.percentile(de[:len(held)],95)),max_delta_ok_all=float(de.max()),min_gray_lightness_step=float(np.diff(ramp).min()),all_grid_values_in_gamut=True,exact_black_and_white=True)
 m['gates_passed']=bool(m['p95_absolute_rgb_error_8bit_held_out']<.5 and m['max_absolute_rgb_error_8bit_all']<5 and m['p95_delta_ok_held_out']<.001 and m['max_delta_ok_all']<.01 and m['min_gray_lightness_step']>=-1e-9)
 return m

if __name__ == "__main__":
    path = Path(__file__).resolve().parent / "cinematic-night-enhanced.cube"
    metrics = validate(g.read_cube(path))
    print(json.dumps(metrics, indent=2))
    assert metrics["gates_passed"]
