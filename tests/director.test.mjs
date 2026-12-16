import test from 'node:test';import assert from 'node:assert/strict';
import {audioVolume,missingCast,splitCommand,dispatchDirector,clampBar} from '../js/director.mjs';
test('reading mix reduces music and clamps invalid levels',()=>{assert.equal(audioVolume(.5,true),.14);assert.equal(audioVolume(3,false),1);assert.equal(audioVolume(-2,false),0);assert.equal(audioVolume('bad',false),.3);});
test('cast placement ignores actors already present but keeps missing characters',()=>{assert.deepEqual(missingCast([{actorId:'a'}],[{id:'a'},{id:'b'}]),[{id:'b'}]);});
test('journal action parser preserves scene and actor arguments',()=>{assert.deepEqual(splitCommand('token|pesaje~neb-sekhem'),{action:'token',arg:'pesaje~neb-sekhem'});assert.equal(splitCommand('invalid'),null);});
test('players cannot execute journal sound, scene, or actor actions',async()=>{globalThis.game={user:{isGM:false}};for(const x of ['music','effect','activate','actor','token','quiet','stop'])assert.equal(await dispatchDirector(x,'pesaje'),false);});
test('secondary Narrator cannot modify audio or place tokens',async()=>{let warned=0;globalThis.game={user:{id:'gm2',isGM:true},users:{activeGM:{id:'gm1'}},i18n:{localize:s=>s}};globalThis.ui={notifications:{warn(){warned++;}}};assert.equal(await dispatchDirector('music','pesaje'),false);assert.equal(await dispatchDirector('heroes','pesaje'),false);assert.equal(warned,2);});

test('toolbar position is clamped inside the viewport',()=>{
 assert.deepEqual(clampBar({x:-50,y:-9},[600,90],[1600,900]),{x:0,y:0});
 assert.deepEqual(clampBar({x:5000,y:5000},[600,90],[1600,900]),{x:1000,y:810});
 assert.deepEqual(clampBar({x:300,y:200},[600,90],[1600,900]),{x:300,y:200});
});

test('with MR- Dirección active, Trono orders map to its dispatch and keep scene-specific effects', async () => {
 const {toDireccion}=await import('../js/director.mjs');
 assert.deepEqual(toDireccion('activate','funeral',{sceneId:'S1'}),['activate','S1']);
 assert.deepEqual(toDireccion('effect','campana',{sceneId:'S1',cueIndex:0}),['effect','S1~0']);
 assert.deepEqual(toDireccion('effect','corazon',{sceneId:'S1',global:true}),['effect','g~corazon']);
 assert.equal(toDireccion('effect','raro',{sceneId:'S1'}),null);
 assert.deepEqual(toDireccion('motif','tension~funeral',{sceneId:'S1'}),['motif','tension~S1']);
 assert.deepEqual(toDireccion('ambient','funeral~dark',{sceneId:'S1'}),['ambient','S1~dark']);
 assert.equal(toDireccion('heroes','funeral',{sceneId:'S1'}),null);
});
