// Encoded SDR sRGB. CUBE red index varies fastest (B, G, R storage).
export function parseCube(text) {
  let size = 0, title = '', values = null, count = 0;
  let domainMin = false, domainMax = false;
  for (const raw of text.split(/\r?\n/)) {
    const line = raw.split('#', 1)[0].trim();
    if (!line) continue;
    const parts = line.split(/\s+/);
    if (parts[0] === 'TITLE') {
      title = line.slice(5).trim().replace(/^"|"$/g, '');
      continue;
    }
    if (parts[0] === 'LUT_3D_SIZE') {
      if (size || parts.length !== 2) throw new Error('Invalid LUT size.');
      size = Number(parts[1]);
      if (!Number.isInteger(size) || size < 2 || size > 65) {
        throw new Error('Only 2–65 point 3D CUBE tables are supported.');
      }
      values = new Float64Array(size ** 3 * 3);
      continue;
    }
    if (parts[0] === 'DOMAIN_MIN' || parts[0] === 'DOMAIN_MAX') {
      const min = parts[0] === 'DOMAIN_MIN';
      if ((min ? domainMin : domainMax) || parts.length !== 4 ||
          parts.slice(1).some(v => Number(v) !== (min ? 0 : 1))) {
        throw new Error('Only the [0,1] SDR sRGB domain is supported.');
      }
      if (min) domainMin = true;
      else domainMax = true;
      continue;
    }
    if (!values || parts.length !== 3 || count + 3 > values.length) {
      throw new Error('Invalid 3D CUBE row.');
    }
    for (const part of parts) {
      if (!/^[+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:e[+-]?\d+)?$/i.test(part)) {
        throw new Error('Invalid CUBE value.');
      }
      const value = Number(part);
      if (!Number.isFinite(value) || value < 0 || value > 1) {
        throw new Error('CUBE values must be finite and in [0,1].');
      }
      values[count++] = value;
    }
  }
  if (!values || count !== values.length) throw new Error('Incomplete CUBE table.');
  return { size, title, values };
}

// The eight weights and accumulation order match Python sample_cube.
// RGB input and output are encoded, not linear-light. No gamma conversion.
export function sampleRgb(lut, r, g, b, out, offset = 0) {
  const n = lut.size, v = lut.values;
  const pr = r * (n - 1), pg = g * (n - 1), pb = b * (n - 1);
  const ir = Math.min(Math.floor(pr), n - 2);
  const ig = Math.min(Math.floor(pg), n - 2);
  const ib = Math.min(Math.floor(pb), n - 2);
  const fr = pr - ir, fg = pg - ig, fb = pb - ib;
  const rs = 3, gs = n * 3, bs = n * n * 3;
  const i = ((ib * n + ig) * n + ir) * 3;
  const w000 = (1-fr)*(1-fg)*(1-fb), w001 = (1-fr)*(1-fg)*fb;
  const w010 = (1-fr)*fg*(1-fb), w011 = (1-fr)*fg*fb;
  const w100 = fr*(1-fg)*(1-fb), w101 = fr*(1-fg)*fb;
  const w110 = fr*fg*(1-fb), w111 = fr*fg*fb;
  for (let c = 0; c < 3; c++) {
    const j = i + c;
    out[offset + c] = w000*v[j] + w001*v[j+bs] +
      w010*v[j+gs] + w011*v[j+gs+bs] +
      w100*v[j+rs] + w101*v[j+rs+bs] +
      w110*v[j+rs+gs] + w111*v[j+rs+gs+bs];
  }
}

// NumPy rint uses round-to-nearest, ties-to-even.
export function roundByte(value) {
  const bounded = Math.max(0, Math.min(255, value));
  const lower = Math.floor(bounded);
  const fraction = bounded - lower;
  return fraction === 0.5 ? lower + (lower % 2) : Math.round(bounded);
}

export function applyPixels(pixels, lut, strength = 1) {
  if (!Number.isFinite(strength) || strength < 0 || strength > 1 ||
      pixels.length % 4 !== 0) throw new Error('Invalid render input.');
  const result = new Uint8ClampedArray(pixels.length);
  if (strength === 0) { result.set(pixels); return result; }
  const sample = new Float64Array(3);
  for (let i = 0; i < pixels.length; i += 4) {
    sampleRgb(lut, pixels[i]/255, pixels[i+1]/255, pixels[i+2]/255, sample);
    for (let c = 0; c < 3; c++) {
      const color = strength === 1 ? sample[c] * 255 :
        pixels[i+c]*(1-strength) + sample[c]*255*strength;
      result[i+c] = roundByte(color);
    }
    result[i+3] = pixels[i+3];
  }
  return result;
}
