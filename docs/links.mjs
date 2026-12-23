// Only public catalogue identifiers belong in a shared URL.
const categories = ['All','Mobile','Film','Print','Mono'];
const sharePath = /\/share\/(lut|category)\/([a-z0-9]+(?:-[a-z0-9]+)*)(?:\/(?:index\.html)?)?$/;

export function readShareLink(href,luts) {
  const url=new URL(href);
  const path=url.pathname.match(sharePath);
  const kind=path?.[1], id=path?.[2];
  const lut=luts.find(item=>item.id===(path ? (kind==='lut'?id:null) : url.searchParams.get('lut')));
  if(lut) return {lut:lut.id,category:null};
  const value=path ? (kind==='category'?id:null) : url.searchParams.get('category');
  const category=categories.find(name=>name.toLowerCase()===value?.toLowerCase());
  return {lut:null,category:category??null};
}

export function shareURL(href,kind,value) {
  const current=new URL(href);
  const route=current.pathname.match(sharePath);
  const root=route ? new URL(current.pathname.slice(0,route.index+1),current) : new URL('./',current);
  if(kind==='lut'&&typeof value==='string'&&/^[a-z0-9]+(?:-[a-z0-9]+)*$/.test(value)&&value!=='original') {
    return new URL('share/lut/'+value+'/',root).href;
  }
  if(kind==='category'&&categories.includes(value)) {
    return new URL('share/category/'+value.toLowerCase()+'/',root).href;
  }
  throw new Error('Invalid share target.');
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
