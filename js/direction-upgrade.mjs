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
/** 2.4: música que tenía cada escena antes de la banda sonora propia; solo se cambia si la mesa no la había tocado. */
export const MUSICA_ANTES={'casa-panehsy':'muhar','taller-tia':'tumbas','casa-nefru':'merit','laberinto':'laberinto','galeria-rostros':'tumbas','dormitorio-victimas':'merit','sala-vasijas':'pesaje','neb-sekhem':'banquete','corte':'banquete','map-muhar':'muhar','lamina-procesion':'procesion','lamina-nombres':'pesaje','lamina-corazon':'pesaje','lamina-khety':'procesion'};
const NOMBRES_ANTES={procesion:'Procesión funeraria',laberinto:'El Laberinto',banquete:'El banquete',merit:'La negativa de Merit',pesaje:'La Cámara del Pesaje',coronacion:'La coronación',batalla:'Batalla','batalla-oscura':'Combate oscuro',persecucion:'Persecución',sigilo:'Sigilo e infiltración',tension:'Tensión',horror:'Horror',rey:'El rey sin nombre',amenaza:'Amenaza creciente',misterio:'Misterio',duelo:'Duelo',esperanza:'Esperanza',bestia:'Latido del corazón'};
const slugDe=x=>x?.flags?.[MOD]?.slug;
/** Pistas de la lista del módulo: {crear:[datos], cambiar:[{_id,name}]}. */
export function musicPatch(actuales,objetivo){
 const hay=new Set(actuales.map(slugDe)),ids=new Set(actuales.map(x=>x._id)),por=new Map(objetivo.map(x=>[slugDe(x),x]));
 return {crear:objetivo.filter(x=>!hay.has(slugDe(x))&&!ids.has(x._id)),
  cambiar:actuales.filter(x=>{const o=por.get(slugDe(x));return o&&x.path===o.path&&x.name===NOMBRES_ANTES[slugDe(x)]&&x.name!==o.name;}).map(x=>({_id:x._id,name:por.get(slugDe(x)).name}))};
}
/** Música de una escena ya importada: pasa a la nueva solo si conserva la de la edición anterior. `idDe`: slug → id de pista del paquete. */
export function sceneMusicPatch(existing,target,idDe){
 const antes=MUSICA_ANTES[slugDe(existing)],nueva=target?.flags?.[MOD]?.direction?.music;
 if(!antes||!nueva||antes===nueva||existing.flags?.[MOD]?.source!==MOD||existing.flags[MOD].direction?.music!==antes)return null;
 const p={_id:existing._id,[`flags.${MOD}.direction.music`]:nueva};
 if(existing.playlistSound===idDe.get(antes))p.playlistSound=target.playlistSound;
 return p;
}
async function upgradeMusic(adv){
 const target=adv.playlists.find(p=>p.flags?.[MOD]?.kind==='music');
 const pl=game.playlists.find(p=>p.getFlag(MOD,'source')===MOD&&p.getFlag(MOD,'kind')==='music');
 if(!target||!pl)return;
 const p=musicPatch(pl.sounds.contents.map(s=>s.toObject()),target.sounds);
 if(p.crear.length)await pl.createEmbeddedDocuments('PlaylistSound',p.crear,{keepId:true});
 const idDe=new Map(target.sounds.map(s=>[slugDe(s),s._id])),escenas=new Map(adv.scenes.map(s=>[s._id,s]));
 const cambios=game.scenes.contents.map(s=>sceneMusicPatch(s.toObject(),escenas.get(s.id),idDe)).filter(Boolean);
 if(cambios.length)await Scene.updateDocuments(cambios);
 // Los créditos de la música retirada no pueden quedarse: es un diario del módulo, no de la mesa.
 const creditos=adv.journal.find(j=>slugDe(j)==='audio-credits'),pagina=creditos&&game.journal.get(creditos._id)?.pages.get(creditos.pages[0]._id);
 if(pagina?.text?.content?.includes('Kevin MacLeod'))await pagina.update({'text.content':creditos.pages[0].text.content});
 // Foundry no deja tocar una pista que quedó sonando hasta el primer clic (audio bloqueado): los nombres van al final y, si hace falta, esperan.
 if(!p.cambiar.length)return;
 const renombra=()=>pl.updateEmbeddedDocuments('PlaylistSound',p.cambiar);
 if(game.audio?.locked&&pl.sounds.contents.some(s=>s.playing))game.audio.unlock.then(renombra).catch(e=>console.error(MOD+' | nombres de la música',e));
 else await renombra();
}
export async function upgradeDirection(){
 if(!game.user.isGM||(game.users.activeGM&&game.users.activeGM.id!==game.user.id)||!game.scenes.contents.some(s=>s.getFlag?.(MOD,'source')===MOD))return;
 const pack=game.packs.get(MOD+'.aventura');if(!pack)return;
 const adv=(await pack.getDocuments())[0];if(!adv)return;
 const datos=adv.toObject();await upgradeMusic(datos);
 const targets=new Map(datos.scenes.map(s=>[s._id,s]));const patches=[];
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
