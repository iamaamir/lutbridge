// Test-only adapter for exercising the production worker with Node's native
// worker threads. The application itself uses the browser Web Worker API.
import { parentPort } from 'node:worker_threads';
globalThis.self = {
  onmessage: null,
  postMessage(data,transfer) { parentPort.postMessage(data,transfer); }
};
await import('../worker.mjs');
parentPort.on('message',data=>self.onmessage({data}));
