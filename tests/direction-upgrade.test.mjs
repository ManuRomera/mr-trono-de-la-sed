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

import {musicPatch,sceneMusicPatch,MUSICA_ANTES} from '../js/direction-upgrade.mjs';import {readFileSync} from 'node:fs';
const pista=(slug,name,path=slug+'.ogg')=>({_id:'id-'+slug,name,path,flags:{[MOD]:{slug,source:MOD}}});
test('new soundtrack: adds tracks and renames only untouched ones',()=>{
 const nuevas=[pista('batalla','Batalla · Arena'),pista('rey','El rey · Sed'),pista('zahra','Zahra')];
 const p=musicPatch([pista('batalla','Batalla'),pista('rey','Mi rey')],nuevas);
 assert.deepEqual(p.crear.map(x=>x.name),['Zahra']);assert.deepEqual(p.cambiar,[{_id:'id-batalla',name:'Batalla · Arena'}]);
 assert.deepEqual(musicPatch(nuevas,nuevas),{crear:[],cambiar:[]});
 assert.deepEqual(musicPatch([pista('batalla','Batalla','mia.ogg'),...nuevas.slice(1)],nuevas).cambiar,[]);
});
test('scene music moves to the new theme unless the table changed it',()=>{
 const idDe=new Map([['muhar','m'],['duelo','d']]);const t={playlistSound:'d',flags:{[MOD]:{direction:{music:'duelo'}}}};
 const e=(music,playlistSound)=>({_id:'x',playlistSound,flags:{[MOD]:{source:MOD,slug:'casa-panehsy',direction:{music}}}});
 assert.deepEqual(sceneMusicPatch(e('muhar','m'),t,idDe),{_id:'x',[`flags.${MOD}.direction.music`]:'duelo',playlistSound:'d'});
 assert.equal(sceneMusicPatch(e('mia','m'),t,idDe),null);assert.equal(sceneMusicPatch(e('duelo','d'),t,idDe),null);
 assert.equal('playlistSound' in sceneMusicPatch(e('muhar','otra'),t,idDe),false);
});
test('every soundtrack theme is reachable from a scene or a motif, and its file exists',()=>{
 const j=f=>JSON.parse(readFileSync(new URL('../content/'+f,import.meta.url)));const pack=j('direccion-es.json');
 const usados=new Set([...pack.scenes.map(s=>s.music?.flag[2]),...pack.settings.motifs.map(m=>m.music.flag[2])]);
 const temas=j('audio.json').filter(a=>a.kind==='music');assert.equal(temas.length,38);assert.equal(new Set(temas.flatMap(a=>a.versions)).size,76);
 for(const a of temas){assert.ok(usados.has(a.slug),a.slug);assert.ok(readFileSync(new URL('../'+a.path,import.meta.url)).length===a.bytes,a.path);}
 const musica=new Map(j('direction.json').map(d=>[d.slug,d.music]));for(const [s,antes] of Object.entries(MUSICA_ANTES))assert.notEqual(musica.get(s),antes,s);
});
