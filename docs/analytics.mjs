// Only public catalogue identifiers and fixed event names may leave the viewer.
const endpoint = 'https://lutbridge.goatcounter.com/count';
const preference = 'lutbridge-usage-analytics';
const categories = new Set(['All','Mobile','Film','Print','Mono']);

export function createAnalytics({lutIds, location, platform, storage, topLevel, send}) {
  const ids = new Set(lutIds);
  let storageFailed=false;
  const available = () => !storageFailed && topLevel && location.origin === 'https://iamaamir.github.io' &&
    location.pathname.startsWith('/lutbridge/') && !platform.webdriver &&
    platform.globalPrivacyControl !== true && !['1','yes'].includes(platform.doNotTrack);
  const enabled = () => {
    try { return available() && storage.getItem(preference) !== 'off'; }
    catch { storageFailed=true;return false; }
  };
  const setEnabled = value => {
    try { if(available()) storage.setItem(preference,value?'on':'off'); }
    catch { storageFailed=true; }
    return enabled();
  };
  // A browser that refuses preference writes cannot offer a persistent opt-out.
  // Disable analytics entirely in that case.
  if(available()) {
    try { storage.setItem(preference,storage.getItem(preference)==='off'?'off':'on'); }
    catch { storageFailed=true; }
  }
  function transmit(path,event=false) {
    if(!enabled()) return;
    try {
      const url = new URL(endpoint);
      url.searchParams.set('p',path);
      if(event) url.searchParams.set('e','1');
      // GET /count is the documented browser pixel endpoint; never send cookies,
      // URL queries, referrers, photos, filenames, or an application tracking ID.
      Promise.resolve(send(url.href,{
        method:'GET',mode:'no-cors',credentials:'omit',referrerPolicy:'no-referrer',
        cache:'no-store',keepalive:true
      })).catch(()=>{});
    } catch { /* analytics must never interrupt grading */ }
  }
  let pageSent = false;
  function page(route) {
    if(pageSent || !enabled()) return;
    pageSent=true;
    const path=ids.has(route.lut)?'/share/lut/'+route.lut+'/':
      categories.has(route.category)?'/share/category/'+route.category.toLowerCase()+'/':'/';
    transmit(path);
  }
  function event(kind,id) {
    if(kind==='photo-opened' && id===undefined) return transmit(kind,true);
    if(['category-opened','category-share-click'].includes(kind) && categories.has(id))
      return transmit(kind+'/'+id.toLowerCase(),true);
    if(['lut-select','lut-preview','lut-download-click','lut-share-click'].includes(kind) && ids.has(id))
      return transmit(kind+'/'+id,true);
    if(kind==='photo-export-started' && (ids.has(id)||id==='original'))
      return transmit(kind+'/'+id,true);
  }
  return {available,enabled,setEnabled,page,event};
}
