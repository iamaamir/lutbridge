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
    frame.src='../index.html?v=2';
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
    await render('Rendered locally');
    check($('look-name').textContent==='Cinematic Night'&&$('look-family').textContent==='Enhanced','Default enhanced look');
    check($('photo-name').textContent==='Night street','Default night photograph');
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
    }
    button('original','look-list').click();
    await render('Original · no LUT');
    check(!$('look-dialog').open&&button('original').getAttribute('aria-pressed')==='true','Sheet selection synchronizes the strip');
    check(identical(),'Original canvas reproduces the source bytes');
    check($('strength').disabled&&$('download-lut').getAttribute('aria-disabled')==='true'&&!$('export').disabled,'Original disables LUT controls but allows export');
    button('cinematic-night').click();
    await render('Rendered locally');
    check($('download-lut').href.startsWith('blob:')&&$('download-lut').download==='cinematic-night.cube','Verified CUBE download enabled');
    check(!$('strength').disabled&&!$('export').disabled,'Graded photo controls enabled');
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
    frame.width=320; await nextLayout();
    check(fits(),'320px viewport has no horizontal page overflow');
    frame.width=1024; await nextLayout();
    check(fits()&&w.getComputedStyle(bar).position!=='fixed','1024px desktop uses the adaptive workspace');
    $('browse-looks').click();
    $('close-looks').click();
    check(!$('look-dialog').open,'Desktop dialog closes');
    status.textContent='PASS · UI checks complete';
  } catch(error) {
    status.textContent='FAIL · '+error.message;
  } finally {
    run.disabled=false;
  }
});
