import { parseCube } from './lut.mjs';

const $ = id => document.getElementById(id);
const MAX_PREVIEW_SIDE = 1400;
const MAX_EXPORT_PIXELS = 16_000_000;
const MAX_EXPORT_SIDE = 4096;
const samples = {
  dunes: {src:'./assets/dunes.jpg',name:'Desert dunes',credit:'Joseph Argus · CC0'},
  night: {src:'./assets/night.jpg',name:'Quebec at dusk',credit:'Wilfredo Rodríguez · CC0'},
  building: {src:'./assets/building.jpg',name:'Orange building',credit:'Aamir Khan · used with permission'}
};
const before = $('before'), after = $('after');
const beforeCtx = before.getContext('2d', {colorSpace:'srgb',willReadFrequently:true});
const afterCtx = after.getContext('2d', {colorSpace:'srgb'});
let worker, workerFailed = false;
let catalogue, selected, active, source, imageURL, photoVersion = 0, lutVersion = 0;
let loadingPhoto = false, loadingLut = false, previewReady = false;
let requested = 0, busy = false, exportJob = null, compare = true, filter = 'All';
let abortLut, downloadURL;
const cache = new Map();

const status = message => { $('preview-status').textContent = message; };
const exportStatus = message => { $('export-status').textContent = message; };
const strength = () => Number($('strength').value) / 100;
const rawURL = item => 'https://raw.githubusercontent.com/iamaamir/lutbridge/' +
  catalogue.revision + '/' + item.path;
const exportedSize = () => dimensions(source.image.naturalWidth, source.image.naturalHeight,
  MAX_EXPORT_SIDE, MAX_EXPORT_PIXELS);

function dimensions(width, height, maxSide, maxPixels) {
  const scale = Math.min(1, maxSide / Math.max(width,height),
    Math.sqrt(maxPixels/(width*height)));
  return [Math.max(1,Math.floor(width*scale)),Math.max(1,Math.floor(height*scale))];
}
function controls() {
  $('export').disabled = !source || !active || loadingPhoto || loadingLut ||
    !!exportJob || workerFailed;
}
function sizeFrame() {
  if (!source) return;
  const stage = $('stage'), frame = $('photo-frame'), style = getComputedStyle(stage);
  const w = stage.clientWidth - parseFloat(style.paddingLeft) - parseFloat(style.paddingRight);
  const h = stage.clientHeight - parseFloat(style.paddingTop) - parseFloat(style.paddingBottom);
  const ratio = before.width/before.height;
  const width = Math.min(w,h*ratio);
  frame.style.width = Math.max(1,width)+'px';
  frame.style.height = Math.max(1,width/ratio)+'px';
}
function updateSplit() {
  const enabled = compare && previewReady;
  const value = Number($('split').value);
  before.style.clipPath = enabled ? 'inset(0 '+(100-value)+'% 0 0)' : 'inset(0 100% 0 0)';
  $('seam').style.left = value+'%';
  $('seam').hidden = !enabled || value===0 || value===100;
  $('before-label').hidden = !enabled || value<12;
  $('after-label').hidden = !previewReady || (enabled && value>88);
  $('split').hidden = !enabled;
  $('compare-toggle').setAttribute('aria-pressed', String(compare));
}
function showOriginal() {
  if (source) afterCtx.drawImage(before,0,0);
  previewReady = false;
  updateSplit();
}
function requestPreview() {
  requested++;
  if (source && active && !loadingPhoto && !loadingLut) {
    status('Rendering…');
    launchPreview();
  }
}
function launchPreview() {
  if (busy || !source || !active || loadingPhoto || loadingLut || workerFailed || exportJob) return;
  busy = true;
  worker.postMessage({type:'preview', id:requested, strength:strength()});
}
function renderLooks() {
  const list = $('looks'); list.replaceChildren();
  const items = catalogue.luts.filter(x=>filter==='All'||x.group===filter);
  $('count').textContent = items.length + (items.length===1?' LUT':' LUTs');
  for (const item of items) {
    const button = document.createElement('button');
    button.type='button'; button.className='look'; button.dataset.id=item.id;
    button.setAttribute('aria-pressed',String(item.id===selected?.id));
    button.setAttribute('aria-label',item.name);
    const tile = document.createElement('span');
    tile.className='thumbnail';
    tile.setAttribute('aria-hidden','true');
    tile.style.backgroundPosition = (item.thumbnail%5)*25+'% '+Math.floor(item.thumbnail/5)*20+'%';
    const name=document.createElement('span');name.className='look-label';name.textContent=item.name;
    button.append(tile,name);button.addEventListener('click',()=>selectLut(item));
    list.append(button);
  }
}
function clearDownload() {
  if (downloadURL) URL.revokeObjectURL(downloadURL);
  downloadURL=null;
  $('download-lut').removeAttribute('download');
  $('download-lut').removeAttribute('href');
  $('download-lut').setAttribute('aria-disabled','true');
}
async function fetchLut(item, signal) {
  if (cache.has(item.id)) {
    const entry=cache.get(item.id);cache.delete(item.id);cache.set(item.id,entry);
    return entry;
  }
  const response=await fetch(rawURL(item),{signal,credentials:'omit',referrerPolicy:'no-referrer'});
  if(!response.ok) throw new Error('Could not load CUBE ('+response.status+').');
  const bytes=await response.arrayBuffer();
  if(!globalThis.crypto?.subtle) throw new Error('Use HTTPS or localhost to verify LUT files.');
  const digest=Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256',bytes)),
    b=>b.toString(16).padStart(2,'0')).join('');
  if(digest!==item.sha256) throw new Error('LUT checksum does not match the verified catalogue.');
  const lut=parseCube(new TextDecoder('utf-8',{fatal:true}).decode(bytes));
  if(lut.size!==33) throw new Error('Unexpected catalogue LUT size.');
  const entry={lut,bytes};cache.set(item.id,entry);
  if(cache.size>3) cache.delete(cache.keys().next().value);
  return entry;
}
async function selectLut(item) {
  if (!worker || workerFailed) return;
  const version=++lutVersion;
  abortLut?.abort();abortLut=new AbortController();
  selected=item; active=null; loadingLut=true;requested++;
  clearDownload();showOriginal();controls();
  $('look-family').textContent=item.group;
  $('look-name').textContent=item.name;
  $('look-description').textContent=item.description;
  for(const button of $('looks').querySelectorAll('button')) {
    button.setAttribute('aria-pressed',String(button.dataset.id===item.id));
  }
  status('Loading '+item.name+'…');
  try {
    const entry=await fetchLut(item,abortLut.signal);
    if(version!==lutVersion) return;
    active=entry;loadingLut=false;
    downloadURL=URL.createObjectURL(new Blob([entry.bytes],{type:'application/octet-stream'}));
    $('download-lut').href=downloadURL;
    $('download-lut').removeAttribute('aria-disabled');
    $('download-lut').download=item.path.split('/').at(-1);
    worker.postMessage({type:'lut',lut:entry.lut});
    controls();requestPreview();
  } catch(error) {
    if(version!==lutVersion) return;
    loadingLut=false;controls();
    status(error.message+' Tap the look to retry.');
  }
}
async function loadPhoto(url,name,credit,ownedURL=false) {
  const version=++photoVersion;
  loadingPhoto=true;requested++;
  status('Opening photo…');controls();
  const image=new Image();image.decoding='async';image.src=url;
  try {
    await image.decode();
    if(version!==photoVersion) {if(ownedURL)URL.revokeObjectURL(url);return;}
    if(!image.naturalWidth||!image.naturalHeight)throw new Error('Image has no pixels.');
    const [w,h]=dimensions(image.naturalWidth,image.naturalHeight,MAX_PREVIEW_SIDE,MAX_PREVIEW_SIDE**2);
    before.width=after.width=w;before.height=after.height=h;
    beforeCtx.drawImage(image,0,0,w,h);
    const pixels=beforeCtx.getImageData(0,0,w,h,{colorSpace:'srgb'}).data;
    const previousURL=imageURL;
    imageURL=ownedURL?url:null;source={image,name};loadingPhoto=false;
    if(previousURL)URL.revokeObjectURL(previousURL);
    $('photo-name').textContent=name;
    $('photo-size').textContent=image.naturalWidth+' × '+image.naturalHeight+' · SDR preview';
    $('credit').textContent=credit;
    const [ew,eh]=exportedSize();
    exportStatus('Lossless PNG · '+ew+' × '+eh+(ew!==image.naturalWidth||eh!==image.naturalHeight?' (resized)':''));
    worker.postMessage({type:'source',pixels},[pixels.buffer]);
    sizeFrame();showOriginal();controls();requestPreview();
    if(!active&&!loadingLut) status('Select a look.');
  } catch(error) {
    if(ownedURL)URL.revokeObjectURL(url);
    if(version!==photoVersion)return;
    loadingPhoto=false;controls();status('Could not open photo. Use an SDR JPEG, PNG or WebP.');
  }
}
function openFile(file) {
  if (!file) return;
  if (!['image/jpeg','image/png','image/webp'].includes(file.type) &&
      !(file.type==='' && /\.(jpe?g|png|webp)$/i.test(file.name))) {
    status('Choose an SDR JPEG, PNG or WebP.');return;
  }
  loadPhoto(URL.createObjectURL(file),file.name,'Local photograph · never uploaded',true);
}
function finishExport(message) {
  exportJob=null;exportStatus(message);controls();launchPreview();
}
function handleWorker({data}) {
  if(data.type==='preview') {
    busy=false;
    if(data.id===requested && source && active && !loadingPhoto && !loadingLut) {
      afterCtx.putImageData(new ImageData(data.pixels,after.width,after.height,{colorSpace:'srgb'}),0,0);
      previewReady=true;updateSplit();status('Rendered locally');
    }
    if(data.id!==requested)launchPreview();
  } else if(data.type==='export' && exportJob?.id===data.id) {
    const job=exportJob;
    const canvas=document.createElement('canvas');canvas.width=job.width;canvas.height=job.height;
    const ctx=canvas.getContext('2d',{colorSpace:'srgb'});
    try {
      ctx.putImageData(new ImageData(data.pixels,job.width,job.height,{colorSpace:'srgb'}),0,0);
      canvas.toBlob(blob=>{
        try {
          if(!blob)throw new Error('Could not encode image.');
          const url=URL.createObjectURL(blob),a=document.createElement('a');
          a.href=url;a.download=job.name;document.body.append(a);a.click();a.remove();
          setTimeout(()=>URL.revokeObjectURL(url),60_000);
          finishExport('PNG download started · '+job.width+' × '+job.height);
        } catch(error){finishExport(error.message);}
        finally{canvas.width=canvas.height=1;}
      },'image/png');
    } catch(error){finishExport('Could not save photo: '+error.message);}
  } else if(data.type==='error') {
    if(data.task==='preview'){busy=false;status('Render failed: '+data.message);if(data.id!==requested)launchPreview();}
    if(data.task==='export')finishExport('Export failed: '+data.message);
  }
}
function exportPhoto() {
  if($('export').disabled)return;
  const [w,h]=exportedSize();
  const name=source.name.replace(/\.[^.]+$/,'').replace(/[^\p{L}\p{N}._-]+/gu,'-');
  const canvas=document.createElement('canvas');
  canvas.width=w;canvas.height=h;
  try {
    const ctx=canvas.getContext('2d',{colorSpace:'srgb',willReadFrequently:true});
    ctx.drawImage(source.image,0,0,w,h);
    const pixels=ctx.getImageData(0,0,w,h,{colorSpace:'srgb'}).data;
    const id=Date.now();
    exportJob={id,width:w,height:h,name:name+'-'+selected.id+'.png'};
    controls();exportStatus('Rendering '+w+' × '+h+' PNG…');
    worker.postMessage({type:'export',id,pixels,lut:active.lut,strength:strength()},[pixels.buffer]);
  }catch(error){finishExport('Export failed: '+error.message);}
  finally{canvas.width=canvas.height=1;}
}
async function init() {
  try {
    if(!beforeCtx||!afterCtx)throw new Error('Canvas is unavailable in this browser.');
    worker=new Worker('./worker.mjs',{type:'module'});
    worker.onmessage=handleWorker;
    worker.onerror=()=>{workerFailed=true;busy=false;exportJob=null;controls();status('Render worker unavailable. Reload in a modern browser.');};
    const response=await fetch('./catalog.json');
    if(!response.ok)throw new Error('Could not load the LUT catalogue.');
    catalogue=await response.json();
    if(catalogue.luts.length!==26)throw new Error('Catalogue is incomplete.');
    renderLooks();
    $('open-photo').addEventListener('click',()=>$('photo-file').click());
    $('photo-file').addEventListener('change',event=>{openFile(event.target.files[0]);event.target.value='';});
    $('sample-toggle').addEventListener('click',()=>{
      $('samples').hidden=!$('samples').hidden;
      $('sample-toggle').setAttribute('aria-expanded',String(!$('samples').hidden));
    });
    for(const button of $('samples').querySelectorAll('button'))button.addEventListener('click',()=>{
      const item=samples[button.dataset.sample];loadPhoto(item.src,item.name,item.credit);
      $('samples').hidden=true;$('sample-toggle').setAttribute('aria-expanded','false');
    });
    for(const button of document.querySelectorAll('[data-filter]'))button.addEventListener('click',()=>{
      filter=button.dataset.filter;
      for(const other of document.querySelectorAll('[data-filter]'))other.setAttribute('aria-pressed',String(other===button));
      renderLooks();
    });
    $('strength').addEventListener('input',()=>{
      $('strength-value').value=$('strength').value+'%';requestPreview();
    });
    $('compare-toggle').addEventListener('click',()=>{compare=!compare;updateSplit();});
    $('split').addEventListener('input',updateSplit);
    $('export').addEventListener('click',exportPhoto);
    $('stage').addEventListener('dragover',event=>event.preventDefault());
    $('stage').addEventListener('drop',event=>{event.preventDefault();openFile(event.dataTransfer.files[0]);});
    new ResizeObserver(sizeFrame).observe($('stage'));
    await Promise.all([loadPhoto(samples.dunes.src,samples.dunes.name,samples.dunes.credit),selectLut(catalogue.luts[0])]);
  } catch(error) {status(error.message);controls();}
}
init();
