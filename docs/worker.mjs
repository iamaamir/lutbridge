import { applyPixels } from './lut.mjs';

let source, lut;
self.onmessage = ({data: task}) => {
  try {
    if (task.type === 'source') { source = task.pixels; return; }
    if (task.type === 'lut') { lut = task.lut; return; }
    if (task.type !== 'preview' && task.type !== 'export') return;
    const pixels = task.type === 'preview' ? source : task.pixels;
    const table = task.type === 'preview' ? lut : task.lut;
    const output = applyPixels(pixels, table, task.strength);
    self.postMessage({ type: task.type, id: task.id, pixels: output },
      [output.buffer]);
  } catch (error) {
    self.postMessage({ type: 'error', task: task.type, id: task.id,
      message: error.message });
  }
};
