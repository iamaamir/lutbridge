// Only public catalogue identifiers belong in a shared URL.
const categories = ['All','Mobile','Film','Mono'];

export function readShareLink(href,luts) {
  const params=new URL(href).searchParams;
  const lut=luts.find(item=>item.id===params.get('lut'));
  if(lut) return {lut:lut.id,category:null};
  const category=categories.find(name=>name.toLowerCase()===params.get('category')?.toLowerCase());
  return {lut:null,category:category??null};
}

export function shareURL(href,kind,value) {
  const url=new URL('./',href);
  if(kind==='lut'&&/^[a-z0-9]+(?:-[a-z0-9]+)*$/.test(value)&&value!=='original') {
    url.searchParams.set('lut',value);
  } else if(kind==='category'&&categories.includes(value)) {
    url.searchParams.set('category',value.toLowerCase());
  } else throw new Error('Invalid share target.');
  return url.href;
}

// Native share where available; copy or present a selectable link otherwise.
export async function deliverShare(data,platform) {
  if(typeof platform.share==='function') {
    try { await platform.share(data); return 'shared'; }
    catch(error) { if(error?.name==='AbortError') return 'cancelled'; }
  }
  try {
    await platform.clipboard.writeText(data.url);
    return 'copied';
  } catch { return 'manual'; }
}
