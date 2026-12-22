import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { join } from 'node:path';
import { Worker } from 'node:worker_threads';
import { parseCube, sampleRgb, applyPixels, roundByte } from '../lut.mjs';

const directory=process.argv[2];
if(!directory)throw new Error('Run verify.py to prepare the Python reference.');
const load=name=>readFileSync(join(directory,name));
const floats=name=>{
  const buf=load(name);
  return new Float64Array(buf.buffer.slice(buf.byteOffset,buf.byteOffset+buf.byteLength));
};
const paths=JSON.parse(load('paths.json'));
const colors=floats('samples.bin'),rgba=load('rgba.bin');
const actual=new Float64Array(3);
let worst=0, compared=0, byteDifferences=0;
for(const [id,path] of Object.entries(paths)) {
  const lut=parseCube(readFileSync(path,'utf8')), expected=floats(id+'.bin');
  for(let i=0;i<colors.length;i+=3){
    sampleRgb(lut,colors[i],colors[i+1],colors[i+2],actual);
    for(let c=0;c<3;c++)worst=Math.max(worst,Math.abs(actual[c]-expected[i+c]));
    compared++;
  }
  for(const strength of [0,.37,1]){
    const rendered=applyPixels(rgba,lut,strength);
    const expectedBytes=load(id+'-'+strength+'.rgba');
    for(let i=0;i<rendered.length;i++){
      const delta=Math.abs(rendered[i]-expectedBytes[i]);
      assert(delta<=1, id+' mismatch '+i+' ('+delta+')');
      if(delta)byteDifferences++;
    }
    // Alpha must always be byte-identical, and strength 0 is identity.
    for(let i=3;i<rendered.length;i+=4)assert.equal(rendered[i],rgba[i]);
    if(strength===0)assert.deepEqual(Buffer.from(rendered),rgba);
  }
}
assert(worst<=1e-12, 'float interpolation error '+worst);
assert.equal(roundByte(10.5),10);assert.equal(roundByte(11.5),12);
for(const invalid of ['LUT_3D_SIZE 33\n0 0 0','LUT_1D_SIZE 33','DOMAIN_MAX 2 1 1',
  'LUT_3D_SIZE 2\nNaN 0 0','LUT_3D_SIZE 2\n1.01 0 0','LUT_3D_SIZE 1000']){
  assert.throws(()=>parseCube(invalid));
}
const worker=new Worker(new URL('./node-worker.mjs',import.meta.url));
let workerRequests=0, originalRequests=0;
function request(task){
  return new Promise((resolve,reject)=>{
    const cleanup=()=>{clearTimeout(timer);worker.off('message',message);worker.off('error',failed);};
    const timer=setTimeout(()=>{cleanup();reject(new Error('Worker timed out'));},15000);
    const message=data=>{
      if(data.id!==task.id)return;
      cleanup();if(data.type==='error')reject(new Error(data.message));else resolve(data.pixels);
    };
    const failed=error=>{cleanup();reject(error);};
    worker.on('message',message);worker.on('error',failed);
    worker.postMessage(task);
  });
}
try{
  const pixels=new Uint8ClampedArray(rgba);
  worker.postMessage({type:'source',pixels});
  for(const [id,path] of Object.entries(paths)){
    const lut=parseCube(readFileSync(path,'utf8'));
    worker.postMessage({type:'lut',lut});
    for(const strength of [0,.37,1]){
      for(const type of ['preview','export']){
        const result=await request({type,id:++workerRequests,lut,pixels,strength});
        assert.deepEqual(Buffer.from(result),load(id+'-'+strength+'.rgba'),id+' '+type+' '+strength);
      }
    }
  }
  // The viewer's Original look does not fetch or invent a CUBE.
  worker.postMessage({type:'lut',lut:null});
  for(const type of ['preview','export']){
    const result=await request({type,id:++originalRequests+workerRequests,lut:null,pixels,strength:0});
    assert.deepEqual(Buffer.from(result),rgba,'Original '+type);
  }
}finally{await worker.terminate();}
console.log(JSON.stringify({luts:Object.keys(paths).length,floatSamples:compared,
  maxAbsoluteNormalizedError:worst,pixelTestsPerLut:rgba.length/4*3,
  byteDifferencesWithinOneCodeValue:byteDifferences,workerRequests,originalRequests,result:'pass'},null,2));
