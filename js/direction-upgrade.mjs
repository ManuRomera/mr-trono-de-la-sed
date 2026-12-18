/** Completa enlaces nuevos de dirección sin reemplazar contenidos personalizados. */
const MOD='mr-trono-de-la-sed';
export function directionPatch(existing,target){
 if(existing.flags?.[MOD]?.source!==MOD||!target)return null;
 const p={_id:existing._id??existing.id};
 for(const key of ['journal','journalEntryPage','playlist','playlistSound']){
  const old=existing[key];const wanted=target[key];
  if(!old&&wanted&&!(key==='journalEntryPage'&&existing.journal&&existing.journal!==target.journal)&&!(key==='playlistSound'&&existing.playlist&&existing.playlist!==target.playlist))p[key]=wanted;
 }
 if(!existing.flags?.[MOD]?.direction&&target.flags?.[MOD]?.direction)p[`flags.${MOD}.direction`]=target.flags[MOD].direction;
 return Object.keys(p).length>1?p:null;
}
export async function upgradeDirection(){
 if(!game.user.isGM||(game.users.activeGM&&game.users.activeGM.id!==game.user.id)||!game.scenes.contents.some(s=>s.getFlag?.(MOD,'source')===MOD))return;
 const pack=game.packs.get(MOD+'.aventura');if(!pack)return;
 const adv=(await pack.getDocuments())[0];if(!adv)return;
 const targets=new Map(adv.toObject().scenes.map(s=>[s._id,s]));const patches=[];
 for(const s of game.scenes.contents){const p=directionPatch(s.toObject(),targets.get(s.id));if(!p)continue;
  // Los destinos deben estar importados antes de enlazarlos; no crear referencias huérfanas.
  if(p.journal&&!game.journal.has(p.journal))delete p.journal;
  if(p.journalEntryPage&&!game.journal.has(targets.get(s.id).journal))delete p.journalEntryPage;
  if(p.playlist&&!game.playlists.has(p.playlist))delete p.playlist;
  if(p.playlistSound&&!game.playlists.has(targets.get(s.id).playlist))delete p.playlistSound;
  if(Object.keys(p).length>1)patches.push(p);
 }
 if(patches.length)await Scene.updateDocuments(patches);
 // Baldosas propias (marca MR animada y primeros planos) en mundos importados antes: se crean las que falten y los primeros planos
 // se ponen como en el paquete (2.1: recortes nuevos, más objetos); las baldosas del máster no se tocan.
 for(const s of game.scenes.contents){const t=targets.get(s.id);if(!t||s.getFlag(MOD,'source')!==MOD)continue;
  const p=tilesPatch(s.tiles.contents.map(x=>x.toObject()),t.tiles??[]);
  if(p.borrar.length)await s.deleteEmbeddedDocuments('Tile',p.borrar);
  if(p.cambiar.length)await s.updateEmbeddedDocuments('Tile',p.cambiar);
  if(p.crear.length)await s.createEmbeddedDocuments('Tile',p.crear,{keepId:true});
 }
}
const propia=x=>x.flags?.[MOD]?.marca||x.flags?.[MOD]?.primerPlano!==undefined;
const esPP=x=>x.flags?.[MOD]?.primerPlano!==undefined;
/** Diferencias entre las baldosas propias de la escena y las del paquete: {borrar:[id], cambiar:[{_id,…}], crear:[datos]}. */
export function tilesPatch(actuales,objetivo){
 const quiero=new Map(objetivo.filter(propia).map(x=>[x._id,x]));
 const borrar=actuales.filter(x=>esPP(x)&&!quiero.has(x._id)).map(x=>x._id);
 const cambiar=[];
 for(const x of actuales){const o=quiero.get(x._id);if(!o||!esPP(o))continue;
  const c={};for(const k of ['x','y','width','height','elevation'])if(x[k]!==o[k])c[k]=o[k];
  if(x.texture?.src!==o.texture?.src)c['texture.src']=o.texture.src;
  if(x.flags?.[MOD]?.primerPlano!==o.flags[MOD].primerPlano)c[`flags.${MOD}.primerPlano`]=o.flags[MOD].primerPlano;
  if(Object.keys(c).length)cambiar.push({_id:x._id,...c});
 }
 const hay=new Set(actuales.map(x=>x._id));
 return {borrar,cambiar,crear:[...quiero.values()].filter(x=>!hay.has(x._id))};
}
