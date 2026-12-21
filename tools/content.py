"""Genera diarios, escenas, Adventure y manuscrito desde las fuentes estructuradas."""
from pathlib import Path
import json,hashlib,re,copy
root=Path(__file__).resolve().parents[1];mod='mr-trono-de-la-sed';prefix='modules/'+mod+'/'
def uid(value):return hashlib.sha256(value.encode()).hexdigest()[:16]
def read(p):return json.loads((root/p).read_text())
def flags(slug,audience='gm'):return {mod:{'source':mod,'slug':slug,'audience':audience}}
secrets=read('content/personal-secrets.json')
actors=read('content/actors.json');items=read('content/items.json');story=read('content/narrative.json');journals=[];md=[]
for a in actors:
 slug=a['name'].lower();a.setdefault('flags',{}).setdefault(mod,{}).update({'source':mod,'slug':slug})
 if a['type']=='litm-character':
  a['img']=prefix+f'assets/characters/{slug}-portrait.webp';a['system']['customBackground']=prefix+f'assets/characters/{slug}-sheet.webp';a['system']['customFontColor']='#f2e6c9'
  a['prototypeToken']={'name':a['name'],'actorLink':True,'texture':{'src':prefix+f'assets/characters/{slug}-token.webp'},'width':3.6,'height':3.6,'lockRotation':True,'disposition':1}
  a['ownership']={'default':0}
  a['system']['notes']+='<h3>Tu secreto personal · compartir solo si tú decides</h3><p>'+secrets[a['name']]+'</p>'
  a['flags'][mod]['memories']={'trueName':a['name'],'bonds':'Completa tus vínculos con el grupo antes de empezar.','changes':'','entries':[]}
object_images={'Registro de ofrendas':'registro-ofrendas','Testimonio de Merit':'testimonio-merit','Cordón de Zahra':'cordon-zahra','Cofre del corazón':'cofre-corazon','Lectura del nombre velado':'lectura-nombre','Bendición del umbral recordado':'bendicion-umbral','Contrafirma de la negativa':'contrafirma','Escarabajo funerario':'escarabajo','Corazón de Neb-Sekhem':'corazon','Pluma de Merit':'pluma','Vasija de Hori':'vasija-hori','Vasija de Paser':'vasija-paser','Vasija de Tamerit':'vasija-tamerit','Vasija de Kasa':'vasija-kasa','Vasija de Beset':'vasija-beset','Vasija de Dedi':'vasija-dedi','Séptima vasija':'vasija-septima','Arpa de Seneb':'arpa','Invitación al banquete':'invitacion','Canto del testigo':'arpa'}
for a in actors:
 creature={'Sombras de chacal':'sombra-chacal','Custodios de la corte':'custodio','Servidores sin nombre':'servidor'}.get(a['name'])
 if creature:
  a['img']=prefix+f'assets/objects/{creature}.webp'
  a['prototypeToken']={'name':a['name'],'actorLink':False,'texture':{'src':a['img']},'width':3.6,'height':3.6,'lockRotation':True}
for it in items:
 slug=object_images.get(it['name'])
 if slug:it['img']=prefix+f'assets/objects/{slug}.webp'
 it.setdefault('flags',{}).setdefault(mod,{}).update({'source':mod,'slug':it['name'].lower()})
for a in actors:
 npcslug={'Merit':'merit','Khety':'khety','Tia':'tia','Panehsy':'panehsy','Nefru':'nefru','Serekh':'serekh','Neb-Sekhem':'neb-sekhem','Hori':'hori','Paser':'paser','Tamerit':'tamerit','Kasa':'kasa','Beset':'beset','Dedi':'dedi','Henut':'henut','Borrados':'borrado','Plañideras':'planidera','Pesadores':'pesador'}.get(a['name'])
 if npcslug:
  a['img']=prefix+f'assets/npc/{npcslug}-portrait.webp'
  a['flags'][mod]['thumbnail']=prefix+f'assets/npc/{npcslug}-thumb.webp'
  a['prototypeToken']={'name':a['name'],'actorLink':True,'texture':{'src':prefix+f'assets/npc/{npcslug}-token.webp'},'width':3.6,'height':3.6,'lockRotation':True}
 if a['type']=='litm-fellowship-themecard':a['ownership']={'default':3}
EMBLEM_OF={'El funeral imposible':'funeral','La presión de los agentes religiosos':'presion','La investigación de los registros':'registros','La procesión funeraria':'procesion','El banquete de Neb-Sekhem':'banquete','La seducción sobrenatural':'seduccion','La liberación de los nombres robados':'liberacion','La Cámara del Pesaje':'pesaje','El corazón protegido':'corazon','La coronación':'coronacion','Los sacerdotes de Ankhtepot':'sacerdotes','La huida del dormitorio':'huida','La cámara que pesa':'camara-pesa','El cincel':'cincel','La caída de la corte':'caida','Los que todavía recuerdan':'compania'}
for a in actors:
 e=EMBLEM_OF.get(a['name'])
 if e and (root/f'assets/emblems/{e}.webp').exists():a['img']=prefix+f'assets/emblems/{e}.webp'
for a in actors:
 if not a.get('img') or a['img'].startswith('icons/'):
  visual={'El funeral imposible':'scenes/funeral','La memoria de Muhar':'scenes/muhar','La invitación':'objects/invitacion','El banquete':'scenes/banquete','El Laberinto':'scenes/laberinto','El pesaje':'scenes/pesaje'}.get(a['name'],'objects/escarabajo')
  a['img']=prefix+'assets/'+visual+'.webp'
for c in story['chapters']:
 pages=[];md.append('# '+c['title'])
 # 2.0: la entrada del capítulo también llega a Foundry, antes de las secciones (ids de sección intactos).
 if c.get('intro'):pages.append({'_id':uid('edition-2.0/'+c['id']+'/intro'),'name':c['title'],'type':'text','sort':-100000,'title':{'show':True,'level':1},'text':{'format':1,'content':c['intro']}});md.extend([re.sub('<[^>]+>','',c['intro']),''])
 for i,s in enumerate(c['sections']):
  body=s['body'];pages.append({'_id':uid('edition-1.1/'+c['id']+'/'+str(i)),'name':s['title'],'type':'text','sort':i*100000,'title':{'show':True,'level':1},'text':{'format':1,'content':body}})
  md.extend(['## '+s['title'],re.sub('<[^>]+>','',body),''])
 journals.append({'_id':uid('edition-1.1/journal/'+c['id']),'name':c['title'],'pages':pages,'ownership':{'default':2 if c['audience']=='players' else 0},'flags':{mod:{**flags(c['id'],c['audience'])[mod],'editorialEdition':'1.1.0'}}})
for h in story.get('handouts',[]):
 journals.append({'_id':uid('handout/'+h['id']),'name':'Ayuda · '+h['title'],'pages':([{'_id':uid('page-img/'+h['id']),'name':h['title']+' (imagen)','type':'image','src':prefix+f"assets/handouts/{h['id']}.webp",'sort':0,'image':{'caption':h['title']}}] if (root/f"assets/handouts/{h['id']}.webp").exists() else [])+[{'_id':uid('page/'+h['id']),'name':h['title'],'type':'text','text':{'format':1,'content':h['body']},'sort':100000}],'ownership':{'default':0},'flags':{mod:{**flags(h['id'],'players')[mod],'reveal':h.get('reveal','')}}})
for fig in story.get('figures',[]):
 import html
 body='<table><thead><tr>'+''.join('<th>'+html.escape(h)+'</th>' for h in fig['headers'])+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+html.escape(c)+'</td>' for c in row)+'</tr>' for row in fig['rows'])+'</tbody></table><p>'+html.escape(fig.get('note',''))+'</p>'
 journals.append({'_id':uid('figure/'+fig['id']),'name':fig['title'],'pages':[{'_id':uid('figure-page/'+fig['id']),'name':fig['title'],'type':'text','text':{'format':1,'content':body}}],'ownership':{'default':0},'flags':flags(fig['id'])})
mapdata=read('content/maps-wide.json')['corte'];scenes=[]
mapscene={'_id':uid('scene/corte'),'name':'La Corte · Plano de orientación','width':1920,'height':1080,'padding':0,'grid':{'type':0,'size':100,'distance':1,'units':'pasos'},'background':{'src':prefix+'assets/maps/corte.svg'},'tokenVision':False,'fog':{'exploration':False},'globalLight':True,'navigation':False,'ownership':{'default':0},'flags':flags('corte'),'walls':[{'_id':uid('wall/'+str(i)),'c':c,'move':20,'sight':20,'light':20,'sound':20,'door':0} for i,c in enumerate(mapdata['walls'])]}
# Notas privadas con la clave del plano; las ayudas no revelan localizaciones por defecto.
mapscene['notes']=[]
mapscene['tokens']=[]
scenes.append(mapscene)
for slug,name,w,h in [('muhar','Muhar · Plano de rutas',1920,1080),('pozo','Pozo · Plano de las siete ranuras',1920,1080)]:
 scenes.append({'_id':uid('map/'+slug),'name':name,'width':w,'height':h,'padding':0,'grid':{'type':0,'size':100},'background':{'src':prefix+'assets/maps/'+slug+'.svg'},'tokenVision':False,'fog':{'exploration':False},'navigation':False,'flags':flags('map-'+slug)})
scene_names={'funeral':'El funeral imposible','banquete':'El banquete','pesaje':'La Cámara del Pesaje','laberinto':'El Laberinto','muhar':'Muhar al anochecer','casa-panehsy':'Casa de Panehsy','taller-tia':'Taller de Tia','casa-nefru':'Casa de Nefru','camino-chacales':'El camino de los chacales','procesion':'La procesión funeraria','pozo':'El pozo de las siete ranuras','entrada-palacio':'El umbral de la corte','galeria-rostros':'La galería de los rostros borrados','dormitorio-victimas':'El dormitorio de las víctimas','sala-vasijas':'La sala de las vasijas','inscripcion-merit':'El testimonio de Merit','amanecer':'El último amanecer','merit-eco':'Merit · El eco que elige','neb-sekhem':'Neb-Sekhem · La invitación del rey','coronacion':'Coronación · El triunfo de la sed'}
# Versiones panorámicas de las láminas: solo entorno para colocar tokens.
scene_names.update({'lamina-funeral':'Lámina · El funeral imposible','lamina-procesion':'Lámina · El descenso a la corte','lamina-nombres':'Lámina · Los nombres cautivos','lamina-corazon':'Lámina · El corazón y la balanza','lamina-merit':'Lámina · La negativa de Merit','lamina-khety':'Lámina · La falsa promesa de Khety'})
for slug,name in scene_names.items():
 asset=f'assets/scenes/{slug}.webp'
 if (root/asset).exists():
  from PIL import Image
  im=Image.open(root/asset)
  scenes.append({'_id':uid('scene/'+slug),'name':name,'width':im.width,'height':im.height,'padding':0,'grid':{'type':0,'size':100},'background':{'src':prefix+asset},'tokenVision':False,'fog':{'exploration':False},'navigation':False,'flags':flags(slug)})
macro={'img':prefix+'assets/emblems/mr-icono.webp','_id':uid('macro/libros'),'name':'MR · Abrir el Libro de los Muertos','type':'script','scope':'global','command':f"game.modules.get('{mod}').api[game.user.isGM ? 'openGMBook' : 'openMemories']();",'ownership':{'default':2},'flags':flags('abrir-libros')}
folder_specs=[('heroes','Protagonistas','Actor'),('voices','Voces de la corte','Actor'),('victims','Las seis víctimas','Actor'),('challenges','Desafíos','Actor'),('rites','Ritos y técnicas','Item'),('objects','Objetos y testimonios','Item'),('guide-1.1','Manual del Narrador · edición revisada','JournalEntry'),('handouts','Documentos por descubrir','JournalEntry'),('players','Cuaderno inicial','JournalEntry'),('cinematic','Escenas ilustradas','Scene'),('maps','Planos de orientación','Scene'),('tools','Herramientas','Macro')]
folders=[{'_id':uid('folder/'+slug),'name':name,'type':type,'sorting':'a','color':'#6d2939','flags':flags('folder-'+slug)} for slug,name,type in folder_specs]
folder_id=lambda slug:uid('folder/'+slug)
for a in actors:
 category='heroes' if a['type'] in ['litm-character','litm-fellowship-themecard'] else 'victims' if a['name'] in ['Hori','Paser','Tamerit','Kasa','Beset','Dedi'] else 'voices' if a['name'] in ['Neb-Sekhem','Merit','Khety','Tia','Panehsy','Nefru','Serekh','Henut'] else 'challenges'
 a['folder']=folder_id(category)
for it in items:it['folder']=folder_id('rites' if it['type']=='rote' else 'objects')
for j in journals:j['folder']=folder_id('handouts' if j['name'].startswith('Ayuda ·') else 'players' if j['flags'][mod]['audience']=='players' else 'guide-1.1')
for scene in scenes:
 scene['flags'][mod]['presentationEdition']='1.1.0';slug_=scene['flags'][mod]['slug']
 if (root/f'assets/thumbs/{slug_}.webp').exists():scene['thumb']=prefix+f'assets/thumbs/{slug_}.webp'
for scene in scenes:scene['folder']=folder_id('maps' if scene['flags'][mod]['slug'].startswith('map-') or scene['flags'][mod]['slug']=='corte' else 'cinematic')
macro['folder']=folder_id('tools')
import runpy
playlists=runpy.run_path(str(root/'tools/director-content.py'))['add_direction'](root,uid,flags,prefix,actors,items,story,journals,scenes,folders)
# Marca MR animada: brillo mr-marca.webm justo encima del monograma de esquina (marca común), por encima de todo.
# Geometría copiada de Trabajo LOGO/marca/marca.py (caja_animada) para que el repo compile solo, también en CI.
def caja_animada(w,h):
 alto=max(18,round(min(w,h)*.055));ancho=round(501*alto/373);m=round(min(w,h)*.03);p=round(alto*.35)
 return w-m-ancho-p,h-m-alto-p,ancho+2*p,alto+2*p
for sc in scenes:
 x,y,w,h=caja_animada(sc['width'],sc['height'])
 sc.setdefault('tiles',[]).append({'_id':uid('marca/'+sc['_id']),'texture':{'src':prefix+'assets/brand/mr-marca.webm'},'x':x,'y':y,'width':w,'height':h,'elevation':1000,'sort':1000,'locked':True,'alpha':1,
  'video':{'loop':True,'autoplay':True,'volume':0},'occlusion':{'mode':0,'alpha':0},'restrictions':{'light':False,'weather':False},'flags':{mod:{'marca':True}}})
# Primeros planos (tools/profundidad.py): cada objeto recortado es una baldosa a elevación base×100; js/primer-plano.mjs da a cada
# ficha la elevación de sus pies, así quien está detrás de la mesa queda tapado y quien está delante, encima.
pp=json.loads((root/'content/primer-plano.json').read_text())
for sc in scenes:
 slug=sc['flags'][mod]['slug']
 for n,o in enumerate(pp.get(slug,[])):
  if o.get('oculto'):continue # recorte entero sustituido por sus tiras (tools/rebanar.py)
  sc['tiles'].append({'_id':uid(f'primer-plano/{slug}/{n}'),'texture':{'src':o['src']},'x':round(o['x']*sc['width']),'y':round(o['y']*sc['height']),
   'width':round(o['w']*sc['width']),'height':round(o['h']*sc['height']),'elevation':o['base']*100,'sort':10+n,'locked':True,'alpha':1,
   'occlusion':{'mode':0,'alpha':0},'restrictions':{'light':False,'weather':False},'flags':{mod:{'primerPlano':o['base']}}})
# Ningún actor sin imagen de ficha: los desafíos y el tema compartido usan su emblema.
for a in actors:
 tok=a.setdefault('prototypeToken',{}).setdefault('texture',{})
 if not tok.get('src') or tok['src'].startswith('icons/'):tok['src']=a['img']
# Variantes de ánimo (tools/animos.py) para MR- Dirección ≥0.17: bandera mr-direccion.moods = {ánimo: ruta}; content/animos.json
# (slug del actor → ánimos) lo usa js/art-upgrade.mjs para los mundos importados antes.
import sys;sys.path.insert(0,str(root/'tools'));from animos import VARIANTES,ruta as ruta_animo
FIGURA={'Sombras de chacal':'sombra-chacal','Custodios de la corte':'custodio','Servidores sin nombre':'servidor','Borrados':'borrado','Plañideras':'planidera','Pesadores':'pesador'}
animos={}
for a in actors:
 k=FIGURA.get(a['name'],a['name'].lower())
 vid=lambda r:r[:-5]+'.webm' if (root/(r[:-5]+'.webm')).exists() else r  # animada con Flow (tools/animar.py) si la hay
 m={x:prefix+vid(ruta_animo(k,x)) for x in VARIANTES.get(k,{}) if (root/ruta_animo(k,x)).exists()}
 if m:a['flags'].setdefault('mr-direccion',{})['moods']=m;animos[a['flags'][mod]['slug']]=m
(root/'content/animos.json').write_text(json.dumps(animos,ensure_ascii=False,indent=1))
adv={'_id':uid('adventure/trono'),'img':prefix+'assets/emblems/portada.webp','name':'MR · El Trono de la Sed — La Corte del Rey sin Nombre','description':'<p>Aventura completa con dirección de escenas, lecturas enlazadas y audio instrumental. La importación añade documentos ausentes y conserva los existentes.</p>','actors':actors,'items':items,'journal':journals,'scenes':scenes,'macros':[macro],'folders':folders,'playlists':playlists,'tables':[],'cards':[],'flags':flags('aventura')}
(root/'_data').mkdir(exist_ok=True);(root/'_data/aventura.json').write_text(json.dumps([adv],ensure_ascii=False,indent=2));(root/'docs/manuscrito.md').write_text('\n\n'.join(md))
print(json.dumps({'actors':len(actors),'items':len(items),'journals':len(journals),'scenes':len(scenes),'words':len(' '.join(md).split())}))
