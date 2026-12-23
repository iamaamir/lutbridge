import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { createAnalytics } from '../analytics.mjs';
const ids=JSON.parse(readFileSync(new URL('../catalog.json',import.meta.url))).luts.map(item=>item.id);
function setup(overrides={}) {
  const calls=[], map=new Map();
  const storage={getItem:key=>map.get(key)??null,setItem:(key,value)=>map.set(key,value)};
  const options={lutIds:ids,location:new URL('https://iamaamir.github.io/lutbridge/?filename=private.jpg'),
    platform:{},storage,topLevel:true,send:(href,opts)=>calls.push({url:new URL(href),opts}),...overrides};
  const analytics=createAnalytics(options);
  return {calls,map,options,analytics};
}
test('all catalogue IDs and only fixed event types produce minimal requests',()=>{
  const {calls,analytics}=setup();
  for(const id of ids) for(const kind of ['lut-select','lut-preview','lut-download-click','lut-share-click','photo-export-started'])
    analytics.event(kind,id);
  assert.equal(calls.length,5*ids.length);
  for(const {url,opts} of calls) {
    assert.equal(url.origin,'https://lutbridge.goatcounter.com');
    assert.equal(url.pathname,'/count');
    assert.deepEqual([...url.searchParams.keys()],['p','e']);
    assert.equal(url.searchParams.get('e'),'1');
    assert.ok(ids.includes(url.searchParams.get('p').split('/')[1]));
    assert.deepEqual(opts,{method:'GET',mode:'no-cors',credentials:'omit',referrerPolicy:'no-referrer',cache:'no-store',keepalive:true});
  }
});
test('arbitrary filenames, queries, IDs, event names and objects are rejected',()=>{
  const {calls,analytics}=setup();
  for(const id of ['original','private.jpg','film-01?secret=1','/private','https://example.com','film-01/extra',{},null,undefined]) {
    analytics.event('lut-select',id);analytics.event('lut-preview',id);analytics.event('lut-download-click',id);
  }
  analytics.event('private.jpg','film-01');analytics.event('photo-opened','private.jpg');
  analytics.event('category-opened','private');analytics.event('photo-export-started','private.jpg');
  assert.equal(calls.length,0);
});
test('category, photo and Original export are fixed events',()=>{
  const {calls,analytics}=setup();
  for(const category of ['All','Mobile','Film','Print','Mono']) {
    analytics.event('category-opened',category);analytics.event('category-share-click',category);
  }
  analytics.event('photo-opened');analytics.event('photo-export-started','original');
  assert.deepEqual(calls.map(x=>x.url.searchParams.get('p')),[
    'category-opened/all','category-share-click/all','category-opened/mobile','category-share-click/mobile',
    'category-opened/film','category-share-click/film','category-opened/print','category-share-click/print','category-opened/mono','category-share-click/mono',
    'photo-opened','photo-export-started/original']);
});
test('pageview is emitted once and strips URL data to validated public routes',()=>{
  for(const [route,expected] of [[{lut:'film-04'},'/share/lut/film-04/'],[{category:'Film'},'/share/category/film/'],
    [{lut:'private.jpg',category:'private.jpg'},'/'],[{},'/']]) {
    const {calls,analytics}=setup();analytics.page(route);analytics.page(route);
    assert.equal(calls.length,1);
    assert.deepEqual([...calls[0].url.searchParams.entries()],[['p',expected]]);
  }
});
test('opt-out persists and other tabs read it before each event',()=>{
  const {calls,map,options,analytics}=setup();
  analytics.event('lut-select','film-01');assert.equal(calls.length,1);
  analytics.setEnabled(false);assert.equal(analytics.enabled(),false);
  analytics.event('lut-select','film-01');assert.equal(calls.length,1);
  const next=createAnalytics(options);assert.equal(next.enabled(),false);
  next.page({});assert.equal(calls.length,1);
  next.setEnabled(true);assert.equal(analytics.enabled(),true);
  analytics.event('lut-select','film-01');assert.equal(calls.length,2);
  assert.deepEqual([...map.entries()],[['lutbridge-usage-analytics','on']]);
});
test('privacy signals, automation, frames and non-production locations prevent even preference writes',()=>{
  for(const overrides of [{platform:{globalPrivacyControl:true}},{platform:{doNotTrack:'1'}},
    {platform:{doNotTrack:'yes'}},{platform:{webdriver:true}},{topLevel:false},
    {location:new URL('http://localhost:8000/')},{location:new URL('https://iamaamir.github.io/other/')},
    {location:new URL('https://evil.example/lutbridge/')}]) {
    const {calls,map,analytics}=setup(overrides);
    assert.equal(analytics.available(),false);
    analytics.setEnabled(true);analytics.page({});analytics.event('lut-select','film-01');
    assert.equal(calls.length,0);assert.equal(map.size,0);
  }
});
test('unavailable storage fails closed',()=>{
  for(const storage of [{getItem(){throw Error('denied')},setItem(){}},
    {getItem(){return null},setItem(){throw Error('denied')}}]) {
    const {calls,analytics}=setup({storage});
    assert.equal(analytics.enabled(),false);
    analytics.page({});analytics.setEnabled(true);analytics.event('lut-select','film-01');
    assert.equal(calls.length,0);
  }
});
test('network errors cannot interrupt editing',async()=>{
  for(const send of [()=>{throw Error('offline')},()=>Promise.reject(Error('blocked'))]) {
    const {analytics}=setup({send});assert.doesNotThrow(()=>analytics.event('lut-select','film-01'));
    await new Promise(resolve=>setImmediate(resolve));
  }
});
