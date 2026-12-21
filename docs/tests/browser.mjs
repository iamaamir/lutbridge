import { parseCube } from '../lut.mjs';

const run = document.getElementById('run'), status = document.getElementById('status');
const results = document.getElementById('results');
function check(test,message){if(!test)throw new Error(message);}
async function json(url){const r=await fetch(url);check(r.ok,'Could not load '+url);return r.json();}
function request(worker,task){
  return new Promise((resolve,reject)=>{
    const timer=setTimeout(()=>{cleanup();reject(new Error('Worker timed out'));},15_000);
    const cleanup=()=>{clearTimeout(timer);worker.removeEventListener('message',listener);worker.removeEventListener('error',failed);};
    const listener=({data})=>{
      if(data.id!==task.id)return;
      cleanup();if(data.type==='error')reject(new Error(data.message));else resolve(data.pixels);
    };
    const failed=()=>{cleanup();reject(new Error('Worker failed'));};
    worker.addEventListener('message',listener);worker.addEventListener('error',failed);
    worker.postMessage(task);
  });
}
run.addEventListener('click',async()=>{
  run.disabled=true;results.textContent='';let worker;
  try {
    const [catalog,fixture]=await Promise.all([json('../catalog.json'),json('./browser-fixtures.json')]);
    const input=new Uint8ClampedArray(fixture.rgba);
    const canvas=document.createElement('canvas');canvas.width=input.length/4;canvas.height=1;
    const ctx=canvas.getContext('2d',{colorSpace:'srgb',willReadFrequently:true});
    check(ctx,'sRGB canvas unavailable');
    worker=new Worker('../worker.mjs',{type:'module'});
    worker.postMessage({type:'source',pixels:input});
    let count=0,id=0,max=0;
    for(const item of catalog.luts){
      status.textContent='Checking '+item.name+' ('+(count+1)+'/'+catalog.luts.length+')';
      const r=await fetch('https://raw.githubusercontent.com/iamaamir/lutbridge/'+catalog.revision+'/'+item.path,
        {credentials:'omit',referrerPolicy:'no-referrer'});
      check(r.ok,item.name+' failed to load');
      const bytes=await r.arrayBuffer();
      const digest=Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256',bytes)),
        b=>b.toString(16).padStart(2,'0')).join('');
      check(digest===item.sha256,item.name+' checksum mismatch');
      const lut=parseCube(new TextDecoder().decode(bytes));
      worker.postMessage({type:'lut',lut});
      for(const strength of [0,.37,1]){
        const expected=fixture.expected[item.id][String(strength)];
        for(const type of ['preview','export']){
          const actual=await request(worker,{type,id:++id,strength,pixels:input,lut});
          check(actual.length===expected.length,'Wrong pixel count');
          for(let i=0;i<actual.length;i++){
            const error=Math.abs(actual[i]-expected[i]);
            max=Math.max(max,error);
            check(error<=(i%4===3?0:1),item.name+' worker pixel '+i+' differs by '+error);
          }
          ctx.putImageData(new ImageData(actual,canvas.width,1,{colorSpace:'srgb'}),0,0);
          const roundtrip=ctx.getImageData(0,0,canvas.width,1,{colorSpace:'srgb'}).data;
          for(let i=0;i<actual.length;i+=4){
            if(actual[i+3]!==255)continue; // Premultiplied transparency is browser-dependent.
            for(let c=0;c<4;c++)check(roundtrip[i+c]===actual[i+c],item.name+' opaque canvas pixel mismatch');
          }
        }
      }
      count++;results.textContent+=item.name+': PASS\n';
    }
    status.textContent='PASS · '+count+' LUTs · maximum byte difference '+max;
  }catch(error){status.textContent='FAIL · '+error.message;}
  finally{worker?.terminate();run.disabled=false;}
});
