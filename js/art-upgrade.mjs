/** Actualiza exclusivamente campos artísticos propios; respeta imágenes personalizadas. */
const MOD='mr-trono-de-la-sed';
const prefix=`modules/${MOD}/assets/`;
const people=['Merit','Khety','Tia','Panehsy','Nefru','Serekh','Neb-Sekhem','Hori','Paser','Tamerit','Kasa','Beset','Dedi','Henut'];
export function artworkPatch(actor) {
  if(actor.type!=='litm-npc' || actor.flags?.[MOD]?.source!==MOD || !people.includes(actor.name)) return null;
  const slug=actor.name.toLowerCase();
  const owned=value=>!value || value.startsWith('icons/') || value.startsWith(`modules/${MOD}/`);
  const patch={_id:actor._id??actor.id};
  if(owned(actor.img)) patch.img=`${prefix}npc/${slug}-portrait.webp`;
  const token=actor.prototypeToken?.texture?.src;
  if(owned(token)) patch['prototypeToken.texture.src']=`${prefix}npc/${slug}-token.webp`;
  return Object.keys(patch).length>1 ? patch : null;
}
export async function upgradeArtwork() {
  if(!game.user.isGM || (game.users.activeGM && game.users.activeGM.id!==game.user.id)) return;
  const patches=game.actors.contents.map(actor=>artworkPatch(actor.toObject?.() ?? actor)).filter(Boolean).filter(patch=>{
    const a=game.actors.get(patch._id);
    return (patch.img && a.img!==patch.img) || (patch['prototypeToken.texture.src'] && a.prototypeToken.texture.src!==patch['prototypeToken.texture.src']);
  });
  if(patches.length) await Actor.updateDocuments(patches);
  // 2.1: variantes de ánimo de MR- Dirección (bandera mr-direccion.moods) en los actores importados antes; no pisa las del máster.
  let animos={};
  try{animos=await (await fetch(`modules/${MOD}/content/animos.json`)).json();}catch{}
  // 2.3: la variante que puso el módulo sigue al formato de esta versión (.webp fija o .webm animada); las que cambió el máster no se tocan.
  const sinExt=s=>s?.replace(/\.web[mp]$/,'');
  const moods=[];
  for(const a of game.actors.contents){
    const f=a.flags?.[MOD]?.source===MOD&&animos[a.flags[MOD].slug];if(!f)continue;
    const d=a.flags?.['mr-direccion']?.moods??{};
    if(!Object.keys(d).length){moods.push({_id:a.id,'flags.mr-direccion.moods':f});continue;}
    const c={};for(const [m,src] of Object.entries(f)) if(d[m]!==src&&sinExt(d[m])===sinExt(src)) c[`flags.mr-direccion.moods.${m}`]=src;
    if(Object.keys(c).length) moods.push({_id:a.id,...c});
  }
  if(moods.length) await Actor.updateDocuments(moods);
  const validos=new Set(Object.values(animos).flatMap(Object.values));
  for(const scene of game.scenes.contents){
    const t=[];
    for(const k of scene.tokens?.contents??[]){
      const src=k.texture.src;if(!src?.startsWith(`${prefix}animos/`)||validos.has(src))continue;
      const otro=/\.webm$/.test(src)?src.replace(/\.webm$/,'.webp'):src.replace(/\.webp$/,'.webm');
      if(validos.has(otro)) t.push({_id:k.id,'texture.src':otro});
    }
    if(t.length) await scene.updateEmbeddedDocuments('Token',t);
  }
  // Los tokens ya colocados también conservan imágenes personales.
  for(const scene of game.scenes.contents) {
    const updates=[];
    for(const token of (scene.tokens?.contents ?? [])) {
      const actor=game.actors.get(token.actorId);if(!actor)continue;
      const p=artworkPatch(actor.toObject?.() ?? actor);const old=token.texture.src;
      if(old?.startsWith(`${prefix}animos/`)) continue;  // ficha en un ánimo de Dirección: no volver a la imagen base
      if(p?.['prototypeToken.texture.src'] && (!old || old.startsWith('icons/') || old.startsWith(`modules/${MOD}/`)) && old!==p['prototypeToken.texture.src']) updates.push({_id:token.id,'texture.src':p['prototypeToken.texture.src']});
    }
    if(updates.length) await scene.updateEmbeddedDocuments('Token',updates);
  }
}
