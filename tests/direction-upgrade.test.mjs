import test from 'node:test';import assert from 'node:assert/strict';import {directionPatch} from '../js/direction-upgrade.mjs';
const MOD='mr-trono-de-la-sed';const src={_id:'x',flags:{[MOD]:{source:MOD}}};const target={journal:'j',journalEntryPage:'p',playlist:'m',playlistSound:'s',flags:{[MOD]:{direction:{music:'merit'}}}};
test('old module scenes receive only missing direction links',()=>{const p=directionPatch(src,target);assert.deepEqual(Object.keys(p),['_id','journal','journalEntryPage','playlist','playlistSound','flags.'+MOD+'.direction']);});
test('custom music, journals, and director mappings remain intact',()=>{assert.equal(directionPatch({...src,journal:'mine',journalEntryPage:'mypage',playlist:'mylist',playlistSound:'mysound',flags:{[MOD]:{source:MOD,direction:{music:'custom'}}}},target),null);assert.equal(directionPatch({_id:'other',flags:{}},target),null);});
import {tilesPatch} from '../js/direction-upgrade.mjs';
test('foreground tiles follow the pack; GM tiles stay',()=>{
 const pp=(id,x,b)=>({_id:id,x,y:0,width:10,height:10,elevation:b*100,texture:{src:id+'.webp'},flags:{[MOD]:{primerPlano:b}}});
 const mine={_id:'gm',x:1,texture:{src:'mine.webp'},flags:{}};
 const p=tilesPatch([pp('a',0,.8),pp('old',5,.7),mine],[pp('a',3,.9),pp('new',1,.6)]);
 assert.deepEqual(p.borrar,['old']);
 assert.deepEqual(p.cambiar,[{_id:'a',x:3,elevation:90,[`flags.${MOD}.primerPlano`]:.9}]);
 assert.deepEqual(p.crear.map(x=>x._id),['new']);
 assert.deepEqual(tilesPatch([pp('a',3,.9)],[pp('a',3,.9)]),{borrar:[],cambiar:[],crear:[]});
});
