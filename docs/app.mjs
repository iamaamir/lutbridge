import { parseCube } from './lut.mjs';
import { readShareLink, shareURL, deliverShare } from './links.mjs?v=5';

const $ = id => document.getElementById(id);
const MAX_PREVIEW_SIDE = 1400;
const MAX_EXPORT_PIXELS = 16_000_000;
const MAX_EXPORT_SIDE = 4096;
const asset = path => new URL(path, import.meta.url).href;
const samples = {
  street: {src:asset('./assets/street.jpg'),name:'Night street',credit:'Aamir Khan · used with permission'},
  dunes: {src:asset('./assets/dunes.jpg'),name:'Desert dunes',credit:'Joseph Argus · CC0'},
  night: {src:asset('./assets/night.jpg'),name:'Quebec at dusk',credit:'Wilfredo Rodríguez · CC0'},
  building: {src:asset('./assets/building.jpg'),name:'Orange building',credit:'Aamir Khan · used with permission'}
};
const original = {
  id:'original', name:'Original', group:'', description:'No creative color transform.', thumbnail:26
};
const featured = ['cinematic-night','cinematic-night-enhanced','teal-orange-enhanced','teal-orange'];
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
const strength = () => selected?.id==='original' ? 0 : Number($('strength').value) / 100;
const lookTitle = item => item.group==='Enhanced' ? item.name.replace(/ Enhanced$/,'') : item.name;
const familyTitle = item => ({Film:'Film-inspired',Optical:'Optical filter'}[item.group] ?? item.group);
const lookFullName = item => item.group==='Core' || item.group==='Enhanced' ?
  lookTitle(item)+' · '+item.group : item.name;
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
  const adjustable = !!selected && selected.id!=='original' && !workerFailed;
  $('strength').disabled = !adjustable;
  $('reset-strength').disabled = !adjustable;
  $('compare-toggle').disabled = !adjustable;
  $('strength-value').value = adjustable ? $('strength').value+'%' : '—';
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
  const graded = previewReady && selected?.id!=='original';
  const enabled = compare && graded;
  const value = Number($('split').value);
  before.style.clipPath = enabled ? 'inset(0 '+(100-value)+'% 0 0)' : 'inset(0 100% 0 0)';
  $('seam').style.left = value+'%';
  $('seam').hidden = !enabled || value===0 || value===100;
  $('before-label').hidden = !enabled || value<12;
  $('after-label').hidden = !graded || (enabled && value>88);
  $('split').hidden = !enabled;
  $('compare-toggle').setAttribute('aria-pressed', String(compare));
}
function showOriginal() {
  if (source) { afterCtx.clearRect(0,0,after.width,after.height); afterCtx.drawImage(before,0,0); }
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
function orderedLooks() {
  const first = featured.map(id=>catalogue.luts.find(item=>item.id===id)).filter(Boolean);
  return [original,...first,...catalogue.luts.filter(item=>!featured.includes(item.id))];
}
function matchesFilter(item) {
  if(filter==='All') return true;
  if(filter==='Mobile') return item.group==='Core'||item.group==='Enhanced';
  if(filter==='Mono') return item.group==='Optical'||item.id==='silver-gelatin';
  return item.group===filter;
}
function thumbnail(item) {
  const tile=document.createElement('span');
  tile.className='thumbnail';
  tile.setAttribute('aria-hidden','true');
  tile.style.backgroundPosition=(item.thumbnail%5)*25+'% '+Math.floor(item.thumbnail/5)*20+'%';
  return tile;
}
function lookButton(item, row=false) {
  const button=document.createElement('button');
  button.type='button';button.className=row?'look-row':'look';button.dataset.id=item.id;
  button.setAttribute('aria-pressed',String(item.id===selected?.id));
  button.setAttribute('aria-label',lookFullName(item));
  button.append(thumbnail(item));
  if(row) {
    const copy=document.createElement('span');copy.className='row-copy';
    const title=document.createElement('strong');title.textContent=lookFullName(item);
    const description=document.createElement('small');description.textContent=item.description;
    description.id='look-description-'+item.id;button.setAttribute('aria-describedby',description.id);
    const mark=document.createElement('span');mark.className='row-check';mark.textContent='✓';
    mark.setAttribute('aria-hidden','true');
    copy.append(title,description);button.append(copy,mark);
  } else {
    const name=document.createElement('span');name.className='look-label';
    name.textContent=({ 'cinematic-night':'Night · Core', 'cinematic-night-enhanced':'Night · Enhanced',
      'teal-orange-enhanced':'Teal & Orange · Enhanced' }[item.id] ?? lookFullName(item));
    button.append(name);
  }
  button.addEventListener('click',()=>{
    if(row) $('look-dialog').close();
    selectLut(item);
  });
  return button;
}
function clearShareFeedback(kind) {
  $(kind+'-share-status').textContent='';
  const field=$(kind+'-share-url');
  field.hidden=true;field.value='';
}
function setShareTarget(kind,value,title) {
  const link=$('share-'+kind);
  clearShareFeedback(kind);
  if(value===null) {
    link.removeAttribute('href');
    link.setAttribute('aria-disabled','true');
    return;
  }
  link.href=shareURL(location.href,kind==='look'?'lut':'category',value);
  link.dataset.shareTitle='LUTBridge — '+title;
  link.removeAttribute('aria-disabled');
}
async function shareFrom(event,kind) {
  if(event.metaKey||event.ctrlKey||event.shiftKey||event.altKey) return;
  event.preventDefault();
  const link=event.currentTarget;
  if(!link.hasAttribute('href')||link.getAttribute('aria-busy')==='true') return;
  const url=link.href;
  clearShareFeedback(kind);
  link.setAttribute('aria-busy','true');
  let result;
  try { result=await deliverShare({title:link.dataset.shareTitle,url},navigator); }
  finally { link.removeAttribute('aria-busy'); }
  if(link.href!==url||result==='cancelled') return;
  const status=$(kind+'-share-status');
  if(result==='shared') status.textContent='Link shared.';
  else if(result==='copied') status.textContent='Link copied.';
  else {
    status.textContent='Copy this link.';
    const field=$(kind+'-share-url');
    field.hidden=false;field.value=url;field.focus();field.select();
  }
}
function renderLooks() {
  $('looks').replaceChildren(...orderedLooks().map(item=>lookButton(item)));
}
function renderLookList() {
  $('look-list').replaceChildren(...orderedLooks().filter(matchesFilter).map(item=>lookButton(item,true)));
}
function updateSelection(item) {
  for(const button of document.querySelectorAll('.look, .look-row')) {
    button.setAttribute('aria-pressed',String(button.dataset.id===item.id));
  }
  const list=$('looks');
  const button=Array.from(list.children).find(button=>button.dataset.id===item.id);
  if(button) {
    const outer=list.getBoundingClientRect(), inner=button.getBoundingClientRect();
    if(inner.left<outer.left) list.scrollLeft-=outer.left-inner.left+4;
    else if(inner.right>outer.right) list.scrollLeft+=inner.right-outer.right+4;
  }
}
function setFilter(value) {
  filter=value;
  setShareTarget('category',filter,filter==='All'?'All LUTs':filter+' LUTs');
  for(const button of document.querySelectorAll('[data-filter]')) {
    button.setAttribute('aria-pressed',String(button.dataset.filter===filter));
  }
  renderLookList();
}
function openLooks() {
  renderLookList();
  $('look-dialog').showModal();
  const list=$('look-list'), item=list.querySelector('[aria-pressed="true"]');
  if(item) {
    const outer=list.getBoundingClientRect(), inner=item.getBoundingClientRect();
    if(inner.bottom>outer.bottom||inner.top<outer.top) list.scrollTop+=inner.top-outer.top;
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
  $('look-family').textContent=familyTitle(item);
  $('look-family').hidden=!item.group;
  $('look-name').textContent=lookTitle(item);
  $('look-description').textContent=item.description;
  setShareTarget('look',item.id==='original'?null:item.id,lookFullName(item));
  updateSelection(item);
  if(item.id==='original') {
    active={lut:null}; loadingLut=false;
    worker.postMessage({type:'lut',lut:null});
    controls();requestPreview();
    return;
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
async function loadPhoto(url,name,credit,ownedURL=false,sampleKey='street') {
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
    document.body.dataset.sample=sampleKey;
    $('thumbnail-note').hidden=!ownedURL;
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
      previewReady=true;updateSplit();status(selected?.id==='original'?'Original · no LUT':'Rendered locally');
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
    worker=new Worker(asset('./worker.mjs'),{type:'module'});
    worker.onmessage=handleWorker;
    worker.onerror=()=>{workerFailed=true;busy=false;exportJob=null;controls();status('Render worker unavailable. Reload in a modern browser.');};
    const response=await fetch(asset('./catalog.json'));
    if(!response.ok)throw new Error('Could not load the LUT catalogue.');
    catalogue=await response.json();
    if(catalogue.luts.length!==26)throw new Error('Catalogue is incomplete.');
    renderLooks();
    setFilter('All');
    for(const kind of ['look','category']) {
      $('share-'+kind).addEventListener('click',event=>shareFrom(event,kind));
    }
    $('browse-looks').disabled=false;
    $('browse-looks').addEventListener('click',openLooks);
    $('close-looks').addEventListener('click',()=>$('look-dialog').close());
    $('open-photo').addEventListener('click',()=>$('photo-file').click());
    $('photo-file').addEventListener('change',event=>{openFile(event.target.files[0]);event.target.value='';});
    $('sample-toggle').addEventListener('click',()=>{
      $('samples').hidden=!$('samples').hidden;
      $('sample-toggle').setAttribute('aria-expanded',String(!$('samples').hidden));
    });
    for(const button of $('samples').querySelectorAll('button'))button.addEventListener('click',()=>{
      const item=samples[button.dataset.sample];loadPhoto(item.src,item.name,item.credit,false,button.dataset.sample);
      $('samples').hidden=true;$('sample-toggle').setAttribute('aria-expanded','false');
    });
    for(const button of document.querySelectorAll('[data-filter]'))button.addEventListener('click',()=>{
      setFilter(button.dataset.filter);
    });
    $('strength').addEventListener('input',()=>{
      $('strength-value').value=$('strength').value+'%';requestPreview();
    });
    $('reset-strength').addEventListener('click',()=>{
      $('strength').value=100;$('strength-value').value='100%';requestPreview();
    });
    $('compare-toggle').addEventListener('click',()=>{compare=!compare;updateSplit();});
    $('split').addEventListener('input',updateSplit);
    $('export').addEventListener('click',exportPhoto);
    $('stage').addEventListener('dragover',event=>event.preventDefault());
    $('stage').addEventListener('drop',event=>{event.preventDefault();openFile(event.dataTransfer.files[0]);});
    new ResizeObserver(sizeFrame).observe($('stage'));
    const route=readShareLink(location.href,catalogue.luts);
    const initial=route.category?original:catalogue.luts.find(item=>item.id===(route.lut??'cinematic-night-enhanced'));
    const sample=samples.street;
    const photoTask=loadPhoto(sample.src,sample.name,sample.credit,false,'street');
    const lookTask=selectLut(initial);
    if(route.category) {setFilter(route.category);openLooks();}
    await Promise.all([photoTask,lookTask]);
  } catch(error) {status(error.message);controls();}
}
init();

