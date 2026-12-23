# Cambios

## 2.4.0 — 23 de diciembre de 2026

- **Banda sonora propia.** 76 pistas nuevas en 38 temas sustituyen a toda la música anterior. Está generada con inteligencia artificial (Suno) por Manu Romera, con su licencia de Suno. Cada tema une sus versiones A y B en un bucle de entre tres y siete minutos, sin costura y con la sonoridad igualada (`tools/musica.py`).
- **Cada escena, su música.** Catorce escenas estrenan tema propio: la casa de Panehsy, el taller de Tia, la casa de Nefru, el Laberinto, la galería, el dormitorio, la sala de las vasijas…
- **Motivos nuevos:** tema principal, combate al sol, investigación, Khety, descanso y «un nombre vuelve», un tema para cada uno de los cinco héroes y uno para cada final. Los finales aparecen en el menú de la Cámara del Pesaje, la coronación y el amanecer.
- **Guía para usarla.** El manual dice qué tema poner y cuándo, y el diario de cada escena enlaza los que le van.
- **Los mundos ya importados se actualizan solos:** pistas, nombres, música de cada escena y créditos. Lo que haya cambiado el Narrador se respeta.
- **Corregido:** en pantallas de portátil, los menús de la barra propia (sin MR- Dirección) mostraban solo iconos; ahora llevan su nombre.
- **Corregido:** el manual y el panel aún hablaban de «siete luces del altar»; son seis en el altar y la lámpara de la puerta de servicio.

**English.** **An original soundtrack:** 76 new tracks in 38 themes replace all previous music, generated with AI (Suno) by Manu Romera under the author's Suno licence; each theme joins its A and B versions into a seamless, loudness-matched three-to-seven-minute loop (`tools/musica.py`). **Every scene has its music:** fourteen scenes get a new theme. **New motifs:** main theme, daylight combat, investigation, Khety, rest and «a name returns», one theme for each of the five heroes and one for each ending (endings show in the Weighing Chamber, coronation and dawn menus). **How to use it:** the manual says which theme to play and when, and each scene journal links the ones that suit it. **Already imported worlds update themselves:** tracks, names, scene music and credits; anything the Narrator changed is kept. **Fixed:** on laptop screens the module's own bar (without MR- Dirección) showed icon-only menus; they now show their names. **Fixed:** the manual and panel still mentioned «seven altar lights»; there are six on the altar plus the lamp over the service door.

## 2.3.1 — 21 de diciembre de 2026

- **El mundo se mueve si nadie responde.** La tabla «Qué hacen los demás» (entre visitas) tiene una columna nueva, *Si nadie le responde*, con el paso visible de Khety, Serekh, Neb-Sekhem, Tia y Nefru y el servidor antiguo. Lo dan cuando la ficción lo permite, nunca por reloj, y los héroes siempre llegan a tiempo de intervenir. El cuaderno de jugadores ya no promete que descansar «no condena a nadie».
- **Ruta de una sola noche.** La edición breve del Apéndice C empieza con una partida de cuatro horas, bloque a bloque y con margen, que conserva la decisión final; la introducción remite a ella.
- **Sellos más claros.** Fuera la variante opcional que cambiaba qué rompe el segundo sello. En el altar quedan seis lámparas, una por cautivo; la lámpara sin marca cuelga sobre la puerta de servicio, separada del rito.

**English.** **The world moves when nobody answers:** the «What the others do» table now has an *If nobody answers* column with a visible move for Khety, Serekh, Neb-Sekhem, Tia and Nefru and the old servant, triggered by fiction, never by a clock, always early enough to step in; the players' booklet no longer promises that resting «dooms no one». **One-night route:** Appendix C's short edition opens with a four-hour game, block by block with slack, that keeps the final decision; the introduction points to it. **Clearer seals:** removed the optional variant that changed what breaks the second seal; the altar now holds six lamps, one per captive, and the unmarked lamp hangs over the service door, apart from the rite.

## 2.3.0 — 20 de diciembre de 2026

- **Las 65 variantes de ánimo se mueven.** Cada figura de ánimo de MR- Dirección (combate, investigar, herido, alegre y poder) es ahora un vídeo de Google Flow con transparencia: respiración, ropa y gesto, en bucle sin salto, con los pies y la escala de la figura fija y la marca en el pie (`tools/animar.py`). Sin disparos ni humo: el combate es estar en guardia.
- **Los mundos ya importados pasan solos a las figuras animadas.** Las variantes que puso el módulo cambian de `.webp` a `.webm`, también en las fichas ya colocadas; las que cambió el Narrador se respetan.
- **Corregido:** la lista de ánimos (`content/animos.json`) no entraba en el ZIP, así que los mundos importados antes de la 2.1 nunca recibían los ánimos.
- **Corregido:** al cargar el mundo, las fichas de PNJ que estaban en un ánimo volvían a su imagen base.
- Probada en Foundry 13.351 y 14.371 con mist-engine-fvtt 14.5.4 y MR- Dirección 0.18.4.

**English.** **All 65 mood variants now move:** every MR- Dirección mood figure (combat, investigate, wounded, joyful, power) is a transparent Google Flow video — breathing, cloth and gesture in a seamless loop, with the still figure's feet, scale and foot mark (`tools/animar.py`); no gunfire or smoke, combat means standing on guard. **Already imported worlds switch automatically:** module-set variants move from `.webp` to `.webm`, placed tokens included; variants changed by the Narrator are kept. **Fixed:** the mood list (`content/animos.json`) was missing from the ZIP, so worlds imported before 2.1 never received moods. **Fixed:** NPC tokens shown in a mood reverted to their base image when the world loaded. Tested on Foundry 13.351 and 14.371 with mist-engine-fvtt 14.5.4 and MR- Dirección 0.18.4.

## 2.2.3 — 20 de diciembre de 2026

- **Coherencia de pistas, ayudas y referencias (`mr-narrativa-rol`):**
  - **Resguardo del archivo funerario (`Apéndice H` y ayuda de Foundry):** incluye en el dorso la prueba doméstica citada en `M1`, `M2` y la matriz de pistas (*«El de las manos de barro devuelve el pan duro. Mojadlo antes»*).
  - **Invitación a cenar (`M7` y `Apéndice H`):** texto unificado y sin hora fija, coherente con la regla «sin reloj».
  - **Casa de Nefru (`M4`, lecturas y ficha de actor):** sustituida la sandalia infantil sin vínculo por una taza astillada del mismo barro que el plato vacío, evitando confusiones con Khety (Nebu) y Henut (Dedi).
  - **Tapas de vasijas (`C5` y `Apéndice B`):** asignadas las dos tapas restantes —Paser (tapa de carnero) y Hori (tapa de máscara humana)—.
  - **Plano de la Corte y colofón:** el pie del plano indica `L` (Laberinto) y `C1b` (umbral exterior), y el colofón corrige la cuenta de música (*veintiún temas*).
- **Dirección en mesa y diales opcionales:**
  - **Apéndice C:** nueva sección *«Si tu mesa pide un filo más duro»* con tres diales opcionales y declarados para mesas que busquen un horror gótico más áspero sin añadir reloj oculto.
  - **Escenas `M4`, `M6`, `C5`, `P1`, `P2` y `P6`:** redacción aligerada para consulta rápida en caliente.

**English.** **Clue, handout and reference consistency (`mr-narrativa-rol`):** added the missing dry-bread note (*«El de las manos de barro devuelve el pan duro. Mojadlo antes»*) to the *Funeral Archive Receipt* handout; unified the dinner invitation across `M7` and Appendix H with no fixed time; replaced the unexplained child's sandal in Nefru's house (`M4`, readings and actor sheet) with a chipped clay cup; assigned the remaining canopic lids to Paser (ram) and Hori (human mask); clarified `L` and `C1b` in the Court map caption; fixed the music track count (*21 tracks*) in `NOTICE.md`; added optional sharper-horror dials in Appendix C; and trimmed repetitive GM caveats inside live scenes.

## 2.2.2 — 19 de diciembre de 2026

- **Manual del Narrador revisado con `mr-narrativa-rol`:**
  - **Sin comandos `[/sn ...]` crudos en Apéndice F:** el PDF transforma las 32 etiquetas de estado a texto legible en cursiva y color rubí, conservando intacto `content/actors.json` para Foundry VTT.
  - **Contraportada unificada:** `DURACIÓN ABIERTA`, coherente con la introducción y la edición breve.
  - **Marcadores PDF navegables (`TOC`):** 74 entradas jerárquicas generadas automáticamente para capítulos, escenas `M/C/P/V`, tablas y apéndices.
  - **Índice de `C5. La sala de las vasijas` corregido (pág. 52):** `break-after: avoid` en `h2`/`h3` y búsqueda por clave exacta en `locate()`.
  - **Ayudas de Apéndice H aisladas:** borde discontinuo de recorte y salto seguro entre piezas.
- **Reestructuración narrativa y de dirección en el manual y los diarios de Foundry:**
  - **C2 (Banquete):** recuadro *«Ritmo del banquete · repartir las cinco tentaciones»* con propuesta de reparto y pregunta para devolver el foco al resto de la mesa.
  - **P4 (El príncipe pierde la cortesía):** tabla *«Palancas en caliente»* según cuántos sellos siguen en pie, si Merit está presente y si Khety fue retenido como testigo.
  - **P5 (Coronación):** vía **sin especialista** y efecto **si solo se frena a medias** en los tres actos (*Nombrar*, *Atraer*, *Sellar*).

**English.** **Narrator's Manual reviewed with `mr-narrativa-rol`:** all 32 raw `[/sn ...]` commands in Appendix F are rendered as clean italic ruby status tags in the PDF while keeping `content/actors.json` untouched for Foundry VTT; the back cover now reads *Open duration* (`DURACIÓN ABIERTA`); 74 hierarchical PDF bookmarks are generated automatically; Appendix H handouts have dashed cut-out borders; and the index entry for `C5. La sala de las vasijas` now points to page 52 with orphan-free headings. **Narrative & GM usability improvements (synced into Foundry journals):** *Banquet pacing* box in C2, *Live leverage* table in P4, and *No-specialist* / *partial interruption* options for every act of P5.

## 2.2.1 — 19 de diciembre de 2026

- **Portada del mundo también en mundos que ya existían.** Antes solo se ponía al importar la aventura en un mundo con el fondo del sistema, así que en un mundo con otro fondo se seguía viendo ese. Ahora se pone una vez en cualquier mundo con el módulo activo; si el Narrador elige después otro fondo, se respeta.
- **Escenas que se pueden alejar.** Con MR- Dirección activa, la presentación propia del Trono se aparta: ya no obliga a llenar la pantalla, así que con la rueda del ratón se puede ver la escena en pequeño (MR- Dirección 0.18.1).
- **Escala recalibrada con objetos de tamaño conocido.** En la coronación las figuras eran más altas que media escalinata: ahora guardan proporción con los peldaños y con el trono. En el funeral, las figuras de la derecha, junto al sarcófago, salen más grandes.
- **El sarcófago del funeral, en tiras.** Un objeto en diagonal con una sola línea de suelo tapaba a quien estaba delante de su extremo lejano. Ahora va en 14 tiras, cada una con su línea de suelo (`tools/rebanar.py`). Los mundos importados reciben las tiras.
- **Capturas nuevas en el README**, con los personajes en sus ánimos en cada escena (también en la sección inglesa), recorrido animado, manual, banner y tarjeta social.
- Probada en Foundry 13.351 y 14.371 con mist-engine-fvtt 14.5.4 y MR- Dirección 0.18.1.

**English.** **World cover in existing worlds too:** before, it was set only when importing into a world that still had the system background; now it is set once in any world with the module active, and a background the Narrator picks later is kept. **Scenes you can zoom out of:** with MR- Dirección active, the Throne's own presentation steps aside and no longer forces the scene to fill the screen (MR- Dirección 0.18.1). **Scale recalibrated against objects of known size:** at the coronation, figures no longer stand taller than half the stairs; at the funeral, figures next to the sarcophagus are larger. **The funeral sarcophagus is cut into 14 strips**, each with its own floor line, so a figure in front of its far end is no longer hidden. **New README screenshots** with every scene's characters in their moods (in the English section too), plus a new animated tour, manual preview, banner and social card. Tested on Foundry 13.351 and 14.371 with mist-engine-fvtt 14.5.4 and MR- Dirección 0.18.1.

## 2.2.0 — 18 de diciembre de 2026

- **Manual del Narrador más legible.** Fuera las notas de versión («Lo que cambia en esta edición», la edición en el índice): en su lugar, **Seis reglas de esta aventura** en lista. Letra algo mayor y con más interlineado, más aire entre párrafos, 59 párrafos largos partidos y, en cada escena, los apartados (*Qué hay*, *Qué quieren*, *Desarrollo*, *Si falla*, *Etiquetas*…) como rótulos propios en lugar de negritas dentro del texto. Ninguna página queda casi vacía. **Sin claves de escena en el texto:** donde antes ponía «(C2)» o «juega P5», ahora pone el sitio y su página, «el banquete (pág. 46)», «juega la coronación (pág. 61)»; las claves solo quedan como etiqueta en los títulos de escena y en el índice. En los diarios de Foundry, el nombre sin página.
- **Perspectiva escena a escena (MR- Dirección 0.18+).** Las 26 escenas con fondo tienen su **suelo pisable**: una figura soltada sobre un muro, una columna o un foso baja al suelo más cercano. Las **escaleras, gradas y estrados** (coronación, Neb-Sekhem, láminas, banquete, sala de las vasijas, el pozo, la procesión…) tienen su propio plano con la altura que toca, así que las figuras que suben ya no encogen ni crecen de golpe. Horizontes revisados en todas.
- **Primeros planos recortados de nuevo** en el banquete, las casas de Nefru y Panehsy, el dormitorio, la inscripción, el eco de Merit y el taller de Tia: recorte por segmentación, objeto a objeto, sin halos ni restos del fondo, y sin la línea entre la tablilla y la mesa.
- Probada en Foundry 13.351 y 14.371 con mist-engine-fvtt 14.5.4 y MR- Dirección 0.18.0.

**English.** **A more readable Narrator's Manual:** version notes removed (replaced by a list of the adventure's six rules), slightly larger type with more leading and paragraph spacing, 59 long paragraphs split, and each scene's sections (*What's there*, *What they want*, *Development*, *If it fails*, *Tags*…) set as their own headings. Scene codes such as “(C2)” or “play P5” are gone from the text: it now names the place and its page; codes remain only as labels on scene titles and in the contents. **Scene-by-scene perspective** (MR- Dirección 0.18+): all 26 backgrounds have a **walkable floor**, so a figure dropped on a wall, column or pit moves down to the nearest floor, and **stairs, tiers and daises** get their own plane with the right height. **Foregrounds recut** in seven scenes by segmentation, object by object, with no halos or background leftovers. Tested on Foundry 13.351 and 14.371 with mist-engine-fvtt 14.5.4 and MR- Dirección 0.18.0.

## 2.1.0 — 18 de diciembre de 2026

- **Variantes de ánimo (MR- Dirección 0.17.1+).** 64 imágenes nuevas para 25 figuras, cada una con el equipo de su personaje y encuadrada como la original (pies a la misma altura y mismo tamaño): **Combate**, **Investigar** (siempre con papiros), **Herido** y **Alegre** para los cinco protagonistas; variantes de investigación, heridas y alegría para Tia, Panehsy y Nefru; los cautivos **agotados** y **liberados**; y **Poder** para los malos (Neb-Sekhem bebiendo un nombre, Khety, Merit, Custodios, Pesadores, Plañideras, Borrados y sombras de chacal). Sin estado «asustado»: el paquete fija los ánimos Combate, Investigar, Herido, Alegre y Poder.
- **Cada escena trae su ánimo**: el camino de los chacales, Combate; la casa de Panehsy, la galería, la inscripción y la sala de las vasijas, Investigar; la coronación, Poder; el último amanecer, Alegre. Los mundos ya importados reciben las variantes en sus actores sin tocar las que el Narrador haya elegido.
- **Primeros planos rehechos.** Los 40 objetos de 9 escenas (antes recortados por profundidad, con bordes imprecisos) se recortan ahora con su forma exacta y lo que tienen encima, con huecos transparentes entre las patas: tras una mesa se ven los pies y todo lo que el tablero no tapa. Los mundos importados reciben las baldosas nuevas y pierden las que sobran; las baldosas propias del Narrador no se tocan.
- La marca MR de las fichas pasa al pie de cada figura.
- Capturas nuevas en el README.
- Probada en Foundry 13.351 y 14.371 con mist-engine-fvtt 14.5.4 y MR- Dirección 0.17.2.

**English.** **Mood variants** for MR- Dirección 0.17.1+: 64 new images for 25 figures, framed like the original token (Combat, Investigate with papyri, Wounded, Joyful; captives drained and freed; **Power** for the villains). No *scared* mood. Each scene sets its own mood, and imported worlds receive the variants without overwriting the Narrator's choices. **Foregrounds rebuilt:** the 40 objects in 9 scenes are cut out along their exact shape with transparent gaps between legs, so a figure behind a table shows its feet and everything the surface does not cover; imported worlds get the new tiles. The MR mark on tokens moves to the foot. New README screenshots. Tested on Foundry 13.351 and 14.371 with mist-engine-fvtt 14.5.4 and MR- Dirección 0.17.2.

## 2.0.0 — 16 de diciembre de 2026

Edición rehecha a partir de la evaluación de la 1.8.0: **campaña de duración abierta**.

- **Sin reloj.** Las siete lámparas ya no cuentan hacia atrás: son **las siete luces del altar**, seis con la marca de un cautivo y una sin marca, y se encienden cuando ocurre lo que representan. El rito se resuelve por sus requisitos visibles; la sed es una decisión de cuidado y nunca llega a 5; la corte necesita vivos a sus cautivos. Pausar es gratis.
- **Neb-Sekhem puede equivocarse:** tabla de lo que observa, deduce o solo saben los jugadores; demostraciones revisadas; se le puede hacer ceder terreno.
- **Tres lugares que se pueden revisitar** (Muhar, la Corte, la Cámara) y una **Parte IV · Volver a casa** con seis escenas (V1–V6) y cómo salir de la corte y volver.
- **Desenlace nuevo F0** para quien vuelve sin prometer nada, y una nueva pregunta de cierre.
- **P6 corregida:** la corte solo se derrumba cuando se detiene el latido del corazón.
- **Registro de cautivos** que separa cuerpo, vasija, nombre y compañía; tabla de protagonismo con una decisión que cada héroe puede adelantar; partida con cuatro personas; avisos de contenido y alternativa (mentor adulto, sello heredado).
- **Límites de desafío reescritos** para no contar dos veces a la gente (huida del dormitorio, liberación de nombres, coronación, caída de la corte).
- **Apéndice C:** al guardar una partida, jugar desde la superficie, edición breve para otras mesas y preguntas tras la primera prueba.
- **Foundry:** selector «Parte de la aventura» (las campañas 1.x se migran solas), **registro de jornadas**, dónde está cada persona, su vasija y quién la acompaña en el altar, protagonistas **en juego / fuera de esta partida** («Traer protagonistas» respeta la elección), luces del altar vinculadas a nombres (el valor antiguo se conserva). El funeral trae a Henut en lugar de Hori.
- La entrada de cada capítulo llega también a los diarios de Foundry (antes solo estaba en el PDF). El panel de hitos y luces queda por encima de la barra del Narrador.
- **Integración con MR- Dirección 0.15** (recomendada): el Trono le entrega su paquete y queda una sola barra. Incluye las 29 escenas con su música, 64 efectos repartidos por escena, 12 motivos, el reparto de cada escena (87 figuras), las ayudas para enseñar, la lectura enlazada y la perspectiva. Los botones de la guía del Trono se delegan en Dirección; sin ella, la barra propia sigue funcionando.
- **Efectos de sonido reales:** los 18 efectos y ambientes sintetizados se sustituyen por grabaciones de Freesound con licencia CC0. Están acreditadas en AUDIO-CREDITS.md y en el diario de créditos, y los ambientes se repiten en bucle sin hueco.
- **Primeros planos con profundidad** en 9 escenas de interior (banquete, casas de Nefru y Panehsy, dormitorio, funeral, inscripción, eco de Merit, sala de las vasijas, taller de Tia). Mesas, camas y plintos tapan a quien queda detrás, y cada ficha toma la altura de sus pies.
- **Marca MR animada** en las 29 escenas. **Portada y descripción del mundo** en la pantalla de unirse, salvo que el Narrador haya puesto las suyas. Los mundos ya importados reciben las baldosas nuevas sin perder nada.
- **Piel del Trono** para fichas y tiradas de LitM: lapislázuli, oro y rojo de sello, con variante para el tema claro. Se quita con un ajuste de cliente.
- Los desafíos y la compañía tienen ya imagen de ficha. En el Libro de los Muertos, las partes aparecen en orden de lectura.
- Probada en Foundry 13.351 y 14.371 con mist-engine-fvtt 14.5.4 y MR- Dirección 0.15.1.

**English.** Rebuilt edition as an **open-length campaign**: no clock (the seven lamps become seven altar lights that record events, one per captive plus an unmarked one); the rite resolves by visible requirements; Neb-Sekhem can be wrong; three revisitable places plus **Part IV · Going home** (scenes V1–V6); new ending F0; the court collapses only when the heart stops; captive registry (body, vessel, name, company); protagonism table and four-player play; content warnings with alternatives; rewritten challenge limits. In Foundry: *Part of the adventure* selector (1.x campaigns migrate), play log, per-captive location fields, heroes in play/benched, altar lights linked to names. Chapter introductions now reach the Foundry journals; the milestones panel sits above the Narrator bar. Tested on Foundry 13.351 and 14.371. Integrates with MR- Dirección 0.15 (one bar: 29 scenes, music, 64 per-scene effects, motifs, cast, handouts, reading and perspective). The 18 synthesized sound effects are replaced by CC0 Freesound recordings. Adds depth foregrounds in 9 interior scenes, an animated MR mark on every scene, a world cover and a Throne skin for LitM sheets and rolls. Tested on Foundry 13.351 and 14.371 with MR- Dirección 0.15.1.

## 1.8.0 — 22 de octubre de 2026

- **Vista previa de escena:** el selector de la barra es ahora un menú propio; al dejar el cursor 2 s sobre una escena aparece su miniatura (260 px) junto a la lista, recolocada para no salirse de la pantalla vaya donde vaya la barra.

## 1.7.2 — 22 de octubre de 2026

- El estilo predefinido de la barra del Narrador es ahora **Cristal líquido** (el Clásico sigue disponible en la configuración).

## 1.7.1 — 22 de octubre de 2026

- **Barra del Narrador más compacta:** botones, selector y chips más pequeños y menos altura (66 px en lugar de unos 110); por debajo de 1500 px de ancho los botones de audio y escena pasan a solo icono con su nombre al pasar el cursor.

## 1.7.0 — 22 de octubre de 2026

- **Barra del Narrador:** el fondo ya cubre todos los botones (la fila se parte en varias si no caben).
- Nuevas opciones de cliente: **fondo de la barra** (mostrar/ocultar) y **estilo de botones** Clásico o **Cristal líquido** (translúcido, al estilo de Apple).

## 1.6.1 — 22 de octubre de 2026

- Los menús desplegables de la barra del Narrador y el panel de hitos se cierran al hacer clic fuera de ellos.

## 1.6.0 — 22 de octubre de 2026

- **Música por motivo:** 12 pistas nuevas (batalla, combate oscuro, persecución, sigilo, tensión, horror, el rey sin nombre, amenaza creciente, misterio, duelo, esperanza, latido) y 8 efectos nuevos (plañidera, cincel, cerrojo, lámpara, libación, sistro, corte, sombra). 39 pistas en total, normalizadas y con bucle sin costura; menú «Motivos» en la barra del Narrador.
- **Sin huecos entre pistas:** fundido cruzado de 3,5 s con suma de volumen constante, incluso al repetir la misma pista.
- **Insignia de hitos arrastrable** con el botón derecho a cualquier punto de la pantalla; se recuerda la posición y «Restablecer posición» la devuelve a su sitio.
- **Todo objeto tiene su imagen:** nuevas ilustraciones para los 7 documentos y ritos que usaban imágenes genéricas, y emblema propio para los 16 desafíos; icono de macro y portada de la aventura.
- **Miniaturas de escena incluidas:** el menú de escenas de Foundry muestra la vista previa desde la importación.
- **Ayudas como imágenes:** las 13 ayudas se entregan como pieza ambientada (carta, lino, rollo, cuaderno…) con el texto del manual compuesto encima, como primera página de cada diario; PDF nuevo «Ayudas de juego».

## 1.5.0 — 22 de octubre de 2026

- **Neb-Sekhem es un dios.** Nuevo apartado «Un dios en la arena»: qué puede hacer en su corte, cómo mostrar su escala, cinco demostraciones de poder (el Primer Gesto, la sed, su gracia…), Palabra de Retirada, sombra arrodillada y las tres únicas vías para dañarlo. Aspecto de Might «Greatness» en su ficha.
- **Se nota Egipto.** Nuevo capítulo 2 «Har’Akir, el reino del nombre»: las cinco partes del alma (Ren, Ka, Ba, Ib, Sheut) aplicadas a la trama, tabla de símbolos, las vasijas como canopes deformados, el cartucho vacío, la confesión negativa en la balanza, fórmulas, paleta y olores. Línea **Símbolos** en los lugares clave.
- **Muertos dominados de horror gótico, sin momias.** Nuevo capítulo 3: **Borrados** (multitud sin rostro), **Plañideras** (heraldos), **Pesadores** (guardia) y sombras arrodilladas, con arte nuevo, fichas de desafío, tarjetas y tokens.
- **Acción e infiltración:** A1 (los Borrados en el camino), C4b (la huida del dormitorio), C5b (la cámara que pesa), el cincel, la coronación en tres actos (P5) y la caída de la corte (P6), con una tarea para cada héroe. Tabla «Cuándo brilla cada héroe».
- **Reloj de las siete lámparas** y **sed de la corte**, con marcador solo para el Narrador en el panel de hitos.
- Fallos de guión corregidos: por qué Neb necesita a Khety (solo un sacerdote consagrado rompe el sello y los muertos no obran sin un vivo), el villano tiene dientes (el cincel) y la aventura tiene urgencia.
- Manual de 87 páginas, 7 desafíos y 3 criaturas nuevos, dos láminas nuevas.

## 1.4.0 — 21 de octubre de 2026

- **Escala por perspectiva real:** cada fondo declara su línea de horizonte (la cabeza de una persona de pie queda en ella) y puntos de apoyo solo sobre suelo firme; el tamaño de cada figura sale de su altura en el cuadro (más pequeña junto al trono, grande ante la mesa y las sillas) y se recalcula al arrastrarla.
- La marca MR de los tokens pasa a ser un sello diminuto y muy discreto cosido en la ropa de cada figura (antes iba bajo los pies).
- **Ambiente por escena:** claro, penumbra u oscuro cambian la luz de la escena y el volumen del fondo a la vez; se recuerda por escena.
- **Hitos de la investigación:** doce descubrimientos sin spoilers que marca el Narrador; insignia y panel visibles para toda la mesa (Alt+H) con aviso en cada hito nuevo.
- **Tutoriales:** nuevo recorrido de dirección de escena (barra arrastrable, figuras, escala por profundidad, ambiente y hitos) y paso de hitos en el de jugadores.
- Las 22 presentaciones de personajes y criaturas, revisadas y ampliadas, con el mismo texto en fichas, diarios y manual.
- **Tarjetas de PNJ** recortables (PDF aparte) y **edición de imprenta** del manual con 3 mm de sangrado.
- README con GIF de recorrido y capturas nuevas.

## 1.3.0 — 21 de octubre de 2026

- **Figuras con profundidad.** Cada fondo declara su zona de suelo y puntos de apoyo reales (`content/stage.json`). Al colocar protagonistas y PNJ, cada figura pisa un lugar de la escena y su tamaño depende de la distancia; al arrastrarla hacia el fondo se encoge y hacia el frente crece, conservando el apoyo. Opción «Escala por profundidad» en el menú Figuras.
- **Barra del Narrador rediseñada.** Botones nuevos con grupos y acción principal destacada, chips de efectos, menús con cristal, monograma MR, plegado a una fila y **arrastre con el botón derecho** con posición recordada por usuario («Centrar barra» la restablece).
- **Marca MR en todo.** Monograma en escenas, mapas, láminas, retratos, fichas y bajo los pies de cada token (`tools/brand.py`, idempotente), en la cabecera de los libros y en la barra; portada, cabecera de página, colofón y contraportada del manual y del cuaderno; banner y tarjeta social del repositorio.
- **Libros del Narrador y de los recuerdos** con pestañas y botones renovados.
- **Capturas reales de Foundry** con los tokens a su escala, nueva página de repositorio y manual de 74 páginas (con contraportada) y cuaderno de 10.
- Corrección de la portada del PDF (el monograma ya no se escala a toda la página).

## 1.2.0 — 21 de octubre de 2026

- **Manual del Narrador reescrito** con la estructura de una gran campaña gótica: introducción con resumen, estructura y «Cómo describir el horror»; capítulo del villano con historia, metas, interpretación y los dos sellos; capítulo de Muhar con costumbres, rumores y encuentros; tres partes con lugares claveados (M1–M7, C1–C6, P1–P5) y bloques fijos *Qué hay · Qué quieren · Pistas · Desarrollo · Etiquetas · Riesgos*; tarjetas de personaje (presencia, ideal, vínculo, defecto, voz); acontecimientos especiales; epílogo en seis finales; tablas aleatorias; documentos con referencia desde cada lugar.
- **La Lectura de la Arena**: tres tablas (dónde duerme la séptima vasija, cómo abre la mesa el rey, último argumento de Khety) para variar la partida; el resultado 1 de cada una es la versión de siempre.
- **Maquetación nueva** (HTML + Chrome): dos columnas justificadas con guionado en español, capitulares, cajas de lectura, tablas a ancho completo, planos de Muhar, el pozo y la Corte, y siluetas de personajes con el texto ajustado a su contorno. Manual de 73 páginas y cuaderno de 9.
- Fuente única en `content/manual/*.md`; `tools/manual.py --sync` regenera narrativa, lecturas y dirección de escenas. Los diarios de Foundry usan el texto nuevo y tienen estilo propio para las cajas.
- La validación del PDF usa PyMuPDF y comprueba frases en lugar de párrafos enteros.

### Escenas y dirección incluidas en 1.2.0

- Los 29 fondos de escena pasan a 1920 × 1080 (16:9). Se retiran personajes, multitudes, criaturas y apariciones integrados; las figuras se colocan solo mediante tokens. Las estatuas y relieves arquitectónicos permanecen.
- Nuevas composiciones panorámicas para las láminas y los tres mapas grabados en piedra. Las ilustraciones editoriales del PDF conservan sus versiones propias.
- Encuadre de cobertura en cada cliente, con zoom y paneo limitados a la ilustración para evitar bandas grises. Botón Ajustar pantalla y opción para desactivar la cobertura.
- Menú Figuras con tamaño numérico al aparecer, botones de 240/360/480 px y aplicación a seleccionadas o a todas las figuras de la escena. El reparto se alinea en el primer plano y evita duplicados.
- Bloqueo de giro mediante TokenDocument y ocultación del historial, recorrido y trazado de movimiento mediante la regla nativa de tokens de Foundry v13. Ajustes independientes que no cambian otras escenas.
- 21 introducciones de unas 200 palabras y 22 presentaciones ampliadas, enlazadas en diarios y fichas. Nueva sección de consulta de presentaciones en el manual. El cortejo tiene lectura propia.
- Manual de 73 páginas y cuaderno de nueve páginas, con revisión de páginas casi vacías y láminas de arte completo en el manual.
- Capítulos reorganizados con identificadores nuevos y conservación de los capítulos anteriores; actualización de lecturas y biografías originales sin tocar las modificadas por la mesa; se conservan fichas, recuerdos, secretos, música personal y registro privado cifrado. Escenas originales se adaptan junto con sus objetos; las escenas con fondo o dimensiones personalizados se conservan.


## 1.0.0 — 21 de octubre de 2026

Primera publicación de MR · El Trono de la Sed — La Corte del Rey sin Nombre.

- Cubierta con nueva jerarquía tipográfica, letras ornamentales y composición de horror gótico; se conserva la ilustración aprobada.
- 68 ilustraciones de la misma colección y 22 siluetas completas con transparencia para personajes y criaturas.
- Barra superior del Narrador: lectura, escena, música, volumen, modo de lectura, efectos y reparto.
- 29 diarios de dirección enlazados a sus escenas, con lectura en voz alta y accesos a personajes, PNJ y objetos.
- Nueve bucles instrumentales acreditados y diez efectos y ambientes sin voces, integrados en listas nativas.
- Cinco héroes nativos con fichas amplias y compactas, 34 actores, ayudas y libros de campaña y recuerdos.
- Importación aditiva y actualización de vínculos de dirección sin sustituir imágenes, textos ni progreso personalizados.
- Manifiesto instalable y ambos PDF incluidos en la publicación de GitHub.

Las ediciones 0.1–0.3 fueron revisiones locales de desarrollo.
