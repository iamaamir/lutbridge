const run = document.getElementById('run');
const status = document.getElementById('status');
const results = document.getElementById('results');
const frame = document.getElementById('viewer');
const check = (condition, message) => {
  if (!condition) throw new Error(message);
  results.textContent += 'PASS · '+message+'\n';
};
const until = async (predicate, message) => {
  const deadline = performance.now()+30_000;
  while (performance.now()<deadline) {
    if (predicate()) return;
    await new Promise(resolve=>setTimeout(resolve,50));
  }
  throw new Error(message);
};
const nextLayout = () => new Promise(resolve=>requestAnimationFrame(()=>requestAnimationFrame(resolve)));

run.addEventListener('click',async()=>{
  run.disabled=true; status.textContent='Running…'; results.textContent='';
  try {
    frame.width=390;
    frame.height=844;
    frame.src='../index.html?v=5';
    await until(()=>frame.contentDocument?.getElementById('looks')?.children.length===27,'Viewer did not initialize.');
    const d=frame.contentDocument, w=frame.contentWindow;
    const $=id=>d.getElementById(id);
    const render = value=>until(()=>$('preview-status').textContent===value,'Preview did not render: '+$('preview-status').textContent);
    const button=(id,container='looks')=>$(container).querySelector('[data-id="'+id+'"]');
    const pixels=id=>{
      const canvas=$(id);
      return canvas.getContext('2d').getImageData(0,0,canvas.width,canvas.height).data;
    };
    const identical=()=>{
      const before=pixels('before'),after=pixels('after');
      return before.length===after.length && before.every((x,i)=>x===after[i]);
    };
    const fits=()=>d.documentElement.scrollWidth<=d.documentElement.clientWidth+1;
    const rows = () => [...$('look-list').children];
    // Check full row geometry, including rows outside the scroll viewport.
    const rowsFit = () => {
      let previousBottom = -Infinity;
      for (const row of rows()) {
        const box = row.getBoundingClientRect();
        if (box.height < 44 || box.top < previousBottom - 1) return false;
        for (const child of row.children) {
          const bounds = child.getBoundingClientRect();
          if (bounds.top < box.top - 1 || bounds.bottom > box.bottom + 1 ||
              bounds.left < box.left - 1 || bounds.right > box.right + 1) return false;
        }
        previousBottom = box.bottom;
      }
      return true;
    };
    const lastLookReachable = () => {
      const list = $('look-list');
      const previous = list.scrollTop;
      list.scrollTop = list.scrollHeight;
      const last = list.lastElementChild.getBoundingClientRect();
      const viewport = list.getBoundingClientRect();
      const reachable = last.top >= viewport.top - 1 && last.bottom <= viewport.bottom + 1;
      list.scrollTop = previous;
      return list.scrollHeight > list.clientHeight && reachable;
    };
    await render('Rendered locally');
    check($('look-name').textContent==='Cinematic Night'&&$('look-family').textContent==='Enhanced','Default enhanced look');
    check($('photo-name').textContent==='Night street','Default night photograph');
    const cleanLink = (href,kind,value) => {
      const url=new URL(href);
      return url.origin===w.location.origin&&url.hash===''&&
        url.search===''&&
        url.pathname===new URL('./share/'+kind+'/'+value+'/',w.location.href).pathname;
    };
    check(cleanLink($('share-look').href,'lut','cinematic-night-enhanced'),'Selected look has a clean share URL');
    check($('looks').children.length===27,'26 LUTs plus Original');
    check(fits(),'390px viewport has no horizontal page overflow');
    const bar=d.querySelector('.action-bar');
    check(w.getComputedStyle(bar).position==='fixed'&&Math.abs(bar.getBoundingClientRect().bottom-w.innerHeight)<2,'Mobile actions remain at viewport bottom');
    $('browse-looks').click();
    check($('look-dialog').open,'Native look dialog opens');
    check(Math.abs($('look-dialog').getBoundingClientRect().bottom-w.innerHeight)<2,'Mobile dialog is a bottom sheet');
    for(const [filter,count] of [['Mobile',11],['Film',12],['Mono',4],['All',27]]) {
      d.querySelector('[data-filter="'+filter+'"]').click();
      check($('look-list').children.length===count,filter+' category contains '+count+' options');
      check(cleanLink($('share-category').href,'category',filter.toLowerCase()),filter+' category has a clean share URL');
    }
    check(rowsFit(),'390px: no LUT row or content overlap');
    check(lastLookReachable(),'390px: scroll reaches the final LUT');
    // Restore the former flex-shrink behavior as a discriminating fault control.
    for (const row of rows()) row.style.flexShrink='1';
    check(!rowsFit(),'Regression detector rejects compressed rows');
    for (const row of rows()) row.style.removeProperty('flex-shrink');
    check(rowsFit(),'Restored row sizing passes');
    button('original','look-list').click();
    await render('Original · no LUT');
    check(!$('look-dialog').open&&button('original').getAttribute('aria-pressed')==='true','Sheet selection synchronizes the strip');
    check(identical(),'Original canvas reproduces the source bytes');
    check(!$('share-look').hasAttribute('href')&&$('share-look').getAttribute('aria-disabled')==='true','Original is not a shareable LUT');
    check($('strength').disabled&&$('download-lut').getAttribute('aria-disabled')==='true'&&!$('export').disabled,'Original disables LUT controls but allows export');
    button('cinematic-night').click();
    await render('Rendered locally');
    check($('download-lut').href.startsWith('blob:')&&$('download-lut').download==='cinematic-night.cube','Verified CUBE download enabled');
    check(!$('strength').disabled&&!$('export').disabled,'Graded photo controls enabled');
    check(cleanLink($('share-look').href,'lut','cinematic-night'),'Share URL changes with selected LUT');
    $('strength').value='0';
    $('strength').dispatchEvent(new w.Event('input',{bubbles:true}));
    await render('Rendered locally');
    check(identical()&&$('strength-value').value==='0%','Intensity zero is identity');
    $('reset-strength').click();
    await render('Rendered locally');
    check($('strength').value==='100'&&!identical(),'Intensity reset reapplies the grade');
    $('compare-toggle').click();
    check($('split').hidden,'Comparison can be hidden');
    $('compare-toggle').click();
    check(!$('split').hidden,'Comparison can be restored');
    $('sample-toggle').click();
    check(!$('samples').hidden,'Sample picker opens');
    d.querySelector('[data-sample="dunes"]').click();
    await render('Rendered locally');
    check(d.body.dataset.sample==='dunes'&&$('photo-name').textContent==='Desert dunes','Sample preview and thumbnails change together');
    frame.width=320; frame.height=640; await nextLayout();
    check(fits(),'320px viewport has no horizontal page overflow');
    $('browse-looks').click();
    check(rowsFit(),'320px: wrapped descriptions fit without overlap');
    check(lastLookReachable(),'320px: scroll reaches the final LUT');
    $('close-looks').click();
    frame.width=1024; frame.height=844; await nextLayout();
    check(fits()&&w.getComputedStyle(bar).position!=='fixed','1024px desktop uses the adaptive workspace');
    $('browse-looks').click();
    check(rowsFit(),'1024px: no LUT row or content overlap');
    check(lastLookReachable(),'1024px: scroll reaches the final LUT');
    $('close-looks').click();
    check(!$('look-dialog').open,'Desktop dialog closes');
    // Follow actual generated links in a fresh document, not synthetic state.
    const sharedLook=$('share-look').href;
    const loadShared=async(url,ready)=>{
      frame.src=url;
      await until(()=>frame.contentDocument!==d&&frame.contentWindow.location.href===url&&
        ready(frame.contentDocument),'Shared link did not initialize.');
      return frame.contentDocument;
    };
    const openedLook=await loadShared(sharedLook,doc=>doc.getElementById('preview-status')?.textContent==='Rendered locally');
    const og = (doc, key) => doc.querySelector('meta[property="og:'+key+'"]')?.content;
    check(og(openedLook,'title')==='Cinematic Night · Core | LUTBridge','Shared LUT has a specific Open Graph title');
    check(og(openedLook,'url')==='https://iamaamir.github.io/lutbridge/share/lut/cinematic-night/','Shared LUT has its own canonical URL');
    const imageResponse=await fetch(new URL('../../../assets/share/cinematic-night.jpg',sharedLook));
    check(imageResponse.ok&&imageResponse.headers.get('content-type')?.includes('image/jpeg'),'Shared LUT example JPEG is accessible');
    check(og(openedLook,'image')==='https://iamaamir.github.io/lutbridge/assets/share/cinematic-night.jpg','Shared LUT points to its curated example');
    check(openedLook.getElementById('share-look').href===sharedLook,'Sharing again from a nested page keeps the canonical URL');
    check(openedLook.querySelector('#looks [data-id="cinematic-night"]').getAttribute('aria-pressed')==='true','Shared LUT opens directly with verified preview');
    openedLook.getElementById('browse-looks').click();
    openedLook.querySelector('[data-filter="Film"]').click();
    const sharedCategory=openedLook.getElementById('share-category').href;
    const openedCategory=await loadShared(sharedCategory,doc=>doc.getElementById('look-dialog')?.open);
    check(openedCategory.querySelector('[data-filter="Film"]').getAttribute('aria-pressed')==='true'&&
      openedCategory.getElementById('look-list').children.length===12,'Shared category opens the filtered sheet');
    check(openedCategory.querySelector('#looks [data-id="original"]').getAttribute('aria-pressed')==='true','Shared category starts with the Original preview');
    check(og(openedCategory,'title')==='Film LUTs | LUTBridge','Shared collection has its own Open Graph title');
    check(og(openedCategory,'url')==='https://iamaamir.github.io/lutbridge/share/category/film/','Shared collection has its own canonical URL');
    const legacy=new URL('../../../?lut=cinematic-night',sharedLook).href;
    const legacyLook=await loadShared(legacy,doc=>doc.getElementById('preview-status')?.textContent==='Rendered locally');
    check(legacyLook.querySelector('#looks [data-id="cinematic-night"]').getAttribute('aria-pressed')==='true','Legacy query links still open the correct look');
    status.textContent='PASS · UI checks complete';
  } catch(error) {
    status.textContent='FAIL · '+error.message;
  } finally {
    run.disabled=false;
  }
});

