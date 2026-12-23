import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readShareLink, shareURL, deliverShare } from '../links.mjs';
import { readFileSync } from 'node:fs';
const luts=JSON.parse(readFileSync(new URL('../catalog.json',import.meta.url))).luts;
const base='https://iamaamir.github.io/lutbridge/';
test('Every catalogue LUT can be linked and read',()=>{
  for(const {id} of luts){
    const href=shareURL(base,'lut',id);
    assert.equal(href,base+'share/lut/'+id+'/');
    assert.deepEqual(readShareLink(href,luts),{lut:id,category:null});
  }
});
test('Every category round trips and ignores case',()=>{
  for(const category of ['All','Mobile','Film','Print','Mono']){
    assert.equal(shareURL(base,'category',category),base+'share/category/'+category.toLowerCase()+'/');
    assert.deepEqual(readShareLink(base+'?category='+category.toUpperCase(),luts),{lut:null,category});
  }
});
test('Only the requested public identifier is retained',()=>{
  const old=base+'index.html?v=4&filename=private.jpg&category=mono#private';
  assert.equal(shareURL(old,'lut','cinematic-night'),base+'share/lut/cinematic-night/');
  assert.equal(shareURL(old,'category','Film'),base+'share/category/film/');
});
test('Unknown IDs and categories fall back safely; a valid LUT has precedence',()=>{
  for(const query of ['','?lut=original','?lut=unknown','?category=bogus','?lut=__proto__','?lut=https://example.com']){
    assert.deepEqual(readShareLink(base+query,luts),{lut:null,category:null});
  }
  assert.deepEqual(readShareLink(base+'?lut=cinematic-night&category=film',luts),{lut:'cinematic-night',category:null});
  assert.deepEqual(readShareLink(base+'?lut=nope&category=film',luts),{lut:null,category:'Film'});
});
test('Reject invalid share targets',()=>{
  for(const [kind,value] of [['lut','original'],['lut','../foo'],['category','unknown'],['foo','film']]){
    assert.throws(()=>shareURL(base,kind,value));
  }
});
const data={title:'LUTBridge — Film LUTs',url:base+'share/category/film/'};
test('Native sharing sends only the link and title',async()=>{
  let actual;
  const result=await deliverShare(data,{share:async value=>{actual=value},clipboard:{writeText:()=>assert.fail('Unexpected copy')}});
  assert.equal(result,'shared');assert.deepEqual(actual,data);
});
test('Cancel does not copy a link',async()=>{
  const result=await deliverShare(data,{share:async()=>{throw Object.assign(new Error(),{name:'AbortError'})},clipboard:{writeText:()=>assert.fail('Unexpected copy')}});
  assert.equal(result,'cancelled');
});
test('Desktop copies the URL',async()=>{
  let copied;
  assert.equal(await deliverShare(data,{clipboard:{writeText:async value=>{copied=value}}}),'copied');
  assert.equal(copied,data.url);
});
test('Native failure falls back to copying',async()=>{
  let copied;
  assert.equal(await deliverShare(data,{share:async()=>{throw new Error('Unavailable')},clipboard:{writeText:async value=>{copied=value}}}),'copied');
  assert.equal(copied,data.url);
});
test('Missing or blocked clipboard requests manual copy',async()=>{
  assert.equal(await deliverShare(data,{}),'manual');
  assert.equal(await deliverShare(data,{clipboard:{writeText:async()=>{throw new Error('Denied')}}}),'manual');
});


test('Nested share pages do not accumulate paths or private parameters',()=>{
  const nested=base+'share/lut/cinematic-night/index.html?filename=private.jpg#edit';
  assert.equal(shareURL(nested,'category','Film'),base+'share/category/film/');
  assert.equal(shareURL(base+'share/category/film/','lut','film-04'),base+'share/lut/film-04/');
  assert.equal(shareURL(base+'share/category/film','lut','film-04'),base+'share/lut/film-04/');
  assert.deepEqual(readShareLink(nested,luts),{lut:'cinematic-night',category:null});
});
test('Legacy URLs remain compatible and path takes precedence over query',()=>{
  assert.deepEqual(readShareLink(base+'?lut=film-04',luts),{lut:'film-04',category:null});
  assert.deepEqual(readShareLink(base+'?category=film',luts),{lut:null,category:'Film'});
  assert.deepEqual(readShareLink(base+'share/lut/film-04/?category=mono',luts),{lut:'film-04',category:null});
  assert.deepEqual(readShareLink(base+'share/category/mono/?lut=film-04',luts),{lut:null,category:'Mono'});
  assert.deepEqual(readShareLink(base+'share/lut/unknown/',luts),{lut:null,category:null});
});
test('Local development root and other hosting subpaths are supported',()=>{
  for(const root of ['http://localhost:8000/','https://example.com/some/site/']){
    const href=shareURL(root+'index.html?v=5','lut','film-04');
    assert.equal(href,root+'share/lut/film-04/');
    assert.equal(shareURL(href,'category','Mono'),root+'share/category/mono/');
  }
});
