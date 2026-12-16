# SA7 · Guia docent — Robòtica mòbil: cinemàtica i trajectòries

**Durada:** 6 h (3 sessions, més la sessió 0 de muntatge, de 2 h) · **Maquinari:** el **rover propi** (Arduino UNO + L298N) + sensors de línia (IR) i de distància (ultrasons); Imagina 3dBot de reserva · **Llenguatge:** C/C++
**Referència:** [`Programació didàctica/16_SA7_Robotica_mobil.md`](../../Programació%20didàctica/16_SA7_Robotica_mobil.md) · **Esquemes:** [`SA7_esquemes_connexions.md`](SA7_esquemes_connexions.md)

> 🧭 **Com s'usa aquesta guia.** **Abans de la SA:** objectius, material i codi de suport (la logística, al checklist docent). **A cada sessió:** la secció «SESSIÓ n» corresponent, amb el «Guió de modelatge» i els «Errors freqüents» a mà. **Durant tota la SA:** diversitat (DUA), cooperació entre iguals i pensament computacional. **En avaluar:** «Avaluació formativa (instruments)». **Per contextualitzar:** context real i ODS.

> 🚩 **Format de passos (14-11-2026):** l'alumnat segueix la **ruta de pràctiques de la [portada](README.md)** al seu ritme: ⓪ muntatge del rover (Sessió 0, al dossier), ① moviment bàsic (S1), ② quadrat i ③ evita-obstacles (S2, una pràctica per hora) i ④ seguidor de línia + repte de pista (el producte, S3). Cada pràctica acaba enviant el seu formulari i la foto de la pràctica (tasques «Foto» de Classroom). Tu fas una **arrencada de 5-10'** amb la pràctica de la fita del dia (el guió de modelatge de cada sessió) i després circules. El **quadern imprès** es manté: el full de cada sessió s'omple en acabar.

## Objectius de la SA
1. Programar el moviment d'un robot mòbil (endavant, gir, aturada) amb **control diferencial**.
2. Dissenyar i programar **trajectòries** (quadrat, recorregut definit).
3. Implementar un **comportament autònom** (seguir línia o evitar obstacles).
4. **Provar, mesurar i iterar** per millorar la fiabilitat.

## ⚙️ Abans de començar (important)
La SA es fa amb el **rover** de cada alumne/a. A l'inici de cada `.ino` hi ha un bloc `// === PINS (AJUSTAR) ===` amb constants per als motors esquerre/dret: amb el rover cal substituir-hi els pins **i** la funció `motors()` (vegeu l'avís de més avall). Amb la **Imagina 3dBot** de reserva, n'hi ha prou de posar-hi els pins reals segons el manual de la placa, que depenen del model. La **lògica no s'ha de tocar**.

> 🆘 **Pla B si avui no hi ha robot** (avaria, bateries, fabricació endarrerida): el *sandbox* de Wokwi [`SA7_robot_reactiu`](../../Simulacions/Wokwi/README.md) reprodueix el cicle percepció → decisió → acció amb ultrasons i tres LED. No mou rodes, però l'alumnat escriu i prova **la mateixa estructura d'`if`** de l'evita-obstacles. Detall i altres vies (demo projectada, vídeo, diagrama de decisió): [esquemes de connexions, «Si avui no hi ha robot»](SA7_esquemes_connexions.md#si-avui-no-hi-ha-robot-pla-b).

## Material per alumne/a
- El rover muntat a la sessió 0 (motors, rodes, piles), cable de programació. Reserva: Imagina 3dBot.
- Sensors de línia IR i sensor d'ultrasons (ja muntats al rover).
- **Circuit de proves** a terra: pista amb línia negra i recorregut amb obstacles.

## Codi de suport (`codi/`)

> Cada sketch té la seva **pàgina de pràctica** (per què es fa + codi explicat per blocs, l'`EXPLICACIO.md` de la seva carpeta): és el text que l'alumnat pot rellegir si falta a classe o repassa a casa. El guió oral de sota continua sent teu.

| Fitxer | Contingut |
|---|---|
| `01_moviment_basic.ino` | Funcions `endavant`, `enrere`, `gira_dreta`, `gira_esquerra`, `atura`. |
| `02_trajectoria_quadrat.ino` | Recórrer un quadrat (calibratge de gir). |
| `03_evita_obstacles.ino` | Comportament reactiu amb ultrasons. |
| `04_seguidor_linia.ino` | Seguidor de línia amb sensors IR. |

## Mètode de projecte i continuïtat
- **Cicle de treball** (com a tot el curs): *analitzar → dissenyar → prototipar → provar → millorar* (vegeu SA1). Aquí la fase **provar → millorar** és central: el repte de pista s'**itera** mesurant temps i errors.
- **Lectura de codi amb PRIMM:** a cada *modelatge* l'alumnat **prediu** què farà el robot **abans** d'executar-lo, després l'**investiga**, el **modifica** i en **crea** un de nou. **Operativa (val per a totes les sessions amb codi):** dedica els primers ~5' del Modelatge a projectar/llegir el codi nou **sense executar-lo** i recollir prediccions del comportament del robot; només després, executa i investiga.
- **Pont (d'on venim / on anem):** ve de la **SA6** (control: llaç tancat i màquines d'estats) → portem a la **SA8** (IoT i IA). L'evita-obstacles i el seguidor de línia són **control en llaç tancat** (SA6) aplicat al moviment.
- **Activació de cada sessió (rutina #1 del curs):** els primers **5'** dels 10' d'activació són la **graella de repàs espaiat** — 3 preguntes projectades, tothom escriu, no qualifica. Les graelles d'aquesta SA, llestes per projectar, són al [banc](../00_General/00_Banc_activacio_repas.md); la pregunta ganxo que obre cada sessió, aquí sota, ocupa la resta. *(El dia del mini-check, el mini-check les substitueix totes dues.)*
- **Retirada de bastida — repte "a full en blanc" (nou en aquesta SA):** cada alumne/a escriu **un** dels reptes amb l'**editor buit** — només el seu pseudocodi i el full-xuleta de crides (`motors()`, `dist()`…), sense obrir cap sketch fet. És el penúltim graó abans de la SA9 (vegeu `Programació didàctica/04_Metodologia.md` §4.2 bis). El paper del docent: **no deixar obrir el sketch de referència fins que el pseudocodi estigui ensenyat**; si s'encallen, la pista és el pseudocodi, no el codi fet.

> 🤖 **Fil conductor de robots**
> ([`00_Fil_conductor_robots.md`](../00_General/00_Fil_conductor_robots.md)):
> el trimestre obre amb una **sessió 0 de muntatge del rover** (2 h) abans de
> començar aquesta SESSIÓ 1. Curs 2026-27: sessió 0 (2 h) + SA7 (6 h) + SA8
> (4 h) + SA9 (10 h) = 22 h. El pla detallat de la sessió 0 (repartiment de peces,
> xassís, cablatge, test de fum) és al
> [dossier del rover, secció «Sessió 0 de muntatge»](../00_General/00_Projecte_T3_Rover.md#sessió-0-de-muntatge-2-h) —
> no es duplica aquí. La SA7 es fa amb el **rover
> propi** de cada alumne/a; la Imagina 3dBot queda de **reserva** (pla B, vegeu
> el dossier) per si un rover no arriba a temps.
>
> ⚠️ **Amb el rover, la funció `motors()` dels sketches canvia** (no només els
> pins): els `.ino` d'aquesta SA estan escrits per a una placa amb **un** pin
> de direcció per motor i el L298N del rover en vol **dos** (IN1/IN2, IN3/IN4).
> El bloc de substitució, llest per copiar, és a
> [«Adaptar els sketches de SA7 al rover»](../00_General/00_Projecte_T3_Rover.md#adaptar-els-sketches-de-sa7-al-rover):
> es fa **un sol cop a la sessió 0** i la resta de cada sketch no es toca.
> Aprofita-ho a l'aula: canviar de maquinari ha costat una funció **perquè
> tot el moviment passava per `motors()`** — és la lliçó d'encapsulació de
> SA2/SA4 cobrant-se sola.

---

## SESSIÓ 1 (2 h) — Moviment i cinemàtica diferencial

> 🔄 **Represa de C++ (abans de la sessió):** l'alumnat ve de les vacances de trimestre i d'una sessió 0 de muntatge gairebé sense codi: l'últim programa que va escriure és de fa 3-4 setmanes. Aquí no canvia el llenguatge (SA6 i SA7 són C++): el que cal reactivar és el **patró de control de la SA6**, que aquesta SA reutilitza sobre el robot. Dedica **5' de l'activació** al «flash de trasllat» de sota. ⏱️ **Aquell dia l'activació no hi cap sencera**: el flash **substitueix la graella de repàs** (`00_Banc_activacio_repas.md`) — 5' de flash + 4' de pregunta ganxo + 1' de referent. No els sumis. Qui no recordi la sintaxi bàsica: targeta [`00_Repas_expres_Cpp.md`](../00_General/00_Repas_expres_Cpp.md) com a deures abans de la S2.
>
> **Guió del «flash de trasllat» (5', oral i col·lectiu).** Projecta el nucli de la pinça automàtica de la SA6 ([`02_pinca_histeresi.ino`](../SA6/codi/02_pinca_histeresi/02_pinca_histeresi.ino)) — la van programar sobre el braç fa un mes — i demana **traduir-la al rover** en veu alta. No es tradueix de llenguatge: es tradueix de **domini** (mateix patró, peces noves).
>
> ```cpp
> float d = mesuraDistancia();
> if (!pincaTancada && d < TANCA_CM) {
>   pinca.write(PINCA_TANCADA);    // objecte a prop: l'agafa
> }
> ```
>
> Preguntes en cadena (una per mà alçada): *al robot, què fa de sensor?* (l'ultrasons: `distancia()`, en cm) → *què fa d'actuador?* (els motors: `atura()`, `gira_dreta()`…) → *què és el llindar?* (`DIST_MIN`, p. ex. 15 cm) → *com queda l'`if`?* — fixa't que el sensor i el signe són els mateixos (`<`, a prop): només canvia l'actuador (la pinça → les rodes). Resultat esperat a la pissarra:
>
> ```cpp
> float d = distancia();
> if (d < DIST_MIN) {
>   atura();          // obstacle a prop: reacciona
> } else {
>   endavant();
> }
> ```
>
> Remata amb la pregunta pont: *"on és la realimentació, aquí?"* → el sensor **decideix** el moviment: això és el **llaç tancat** de la SA6 amb rodes. Digues-ho en veu alta: l'evita-obstacles de la S2 **és la pinça del braç traduïda al rover** — la SA7 no comença de zero, comença de la SA6.

- **Activació (10'):** *"Com gira un robot que no té volant?"* → **cinemàtica diferencial** (velocitat de cada roda).
- 🔭 **Referent (1', dins l'activació):** **Ayanna Howard**, navegació autònoma per a rovers de Mart (NASA JPL) ([guió](../00_General/00_Referents_tecnologia.md)).
- **Modelatge (25'):** `01_moviment_basic.ino`. Ajust dels pins; funcions de moviment; per què girar = rodes a velocitats/sentits diferents.
- **Pràctica guiada (35'):** ajusten els pins, proven endavant/enrere/girs.
- **Repte (40'):** seqüència de moviments (p. ex. "balla"); **+ repte:** ajustar velocitats per anar recte (compensar desviació).
- **Tancament (10'):** formulari i foto de la Pràctica 1 i full del quadern imprès (taula de funcions i efecte).

> ⏱️ **Marge:** el temps efectiu real és ~100' (arrencada + recollida), no 120'. Si vas just, retalla primer: **+ repte: ajustar velocitats per anar recte**.

**Punt clau:** en un robot diferencial, **les dues rodes a la mateixa velocitat = recte**; **velocitats/sentits diferents = gir**. Cal calibrar perquè vagi recte de debò.

---

## SESSIÓ 2 (2 h) — Trajectòries i evitar obstacles

> ⏱️ **Dues pràctiques, una per hora.** La 1a hora (dilluns) és la trajectòria en quadrat i la 2a (dimarts), l'evita-obstacles. El contrast és la lliçó de la sessió: dilluns el robot va **a cegues** (per temps) i dimarts **mira** abans d'actuar.

**1a hora (~50') · Trajectòria programada (Pràctica 2)**

- **Activació (5'):** *"Com fa per girar exactament 90°?"*
- **Modelatge (15'):** `02_trajectoria_quadrat.ino`. Trajectòria = seqüència de moviments + temps; **calibratge** del temps de gir de 90°.
- **Pràctica guiada (25'):** recorren un quadrat; mesuren l'error i ajusten el temps de gir. **+ repte (qui acabi):** triangle, "L" o tornar al punt de sortida.
- **Tancament (5'):** formulari i foto de la Pràctica 2 i davant del full del quadern imprès (temps de gir calibrat).

**Punt clau:** el control per **temps** és senzill però poc precís (depèn de bateria/superfície). Per això a la 2a hora s'usa **realimentació** (sensors) → connexió amb SA6.

> 📐 **Full de càlcul previ (10', com a deures de la S1 o dins el Modelatge — no saltis directament a provar temps a ull):** abans de calibrar, fes fer aquests tres càlculs al quadern (connexió amb **Matemàtiques I**):
> 1. **Perímetre de la roda:** mesura el diàmetre D → perímetre = π·D. Cada volta de roda = ____ cm.
> 2. **Velocitat real:** el robot recorre 1 m; cronometra → v = ____ cm/s. Predicció: quant de temps per recórrer 50 cm?
> 3. **Gir de 90° sobre si mateix** (rodes en sentits oposats): cada roda recorre un arc = (π·L)/4, on **L** = distància entre rodes. Amb la v del pas 2, temps teòric de gir = ____ s.
>
> Després **comparen el temps teòric amb el calibrat**: la diferència (fregament, bateria, inèrcia) és exactament el motiu del Punt clau — per què el control per temps no és fiable. Així la **cinemàtica diferencial** deixa de ser una frase i passa a ser un càlcul que han fet.

**2a hora (~50') · Evita-obstacles (Pràctica 3)**

- **Activació (5'):** *"Com sobreviu un robot en un entorn desconegut?"*
- **Modelatge (10'):** `03_evita_obstacles.ino`. Bucle percepció→decisió→acció amb ultrasons; estratègia (si a prop → girar).
- **Pràctica guiada (25'):** proven el robot en un recorregut amb obstacles i milloren l'estratègia (retrocedir abans de girar). **+ repte (qui acabi):** girar a un costat aleatori; com més a prop, gir més tancat.
- **Tancament (10'):** formulari i foto de la Pràctica 3 i darrere del full del quadern imprès (diagrama de la decisió).

> ⏱️ **Marge:** si vas just, retalla primer els **+ repte** de totes dues hores. Les dues pràctiques bàsiques es mantenen: l'evita-obstacles és la base del mini-check de la S3 i de la prova T3.

**Punt clau:** és un **control en llaç tancat** (el sensor decideix l'acció). L'estratègia es pot modelar com una **màquina d'estats** (SA6).

---

## SESSIÓ 3 (2 h) — Seguidor de línia + repte de pista
- **Mini-check individual (10', substitueix l'activació):** [`00_Mini_checks_individuals.md`](../00_General/00_Mini_checks_individuals.md). Aprofita el canvi de full per presentar en 1' com segueix una línia un robot industrial (AGV).
- **Modelatge (25'):** `04_seguidor_linia.ino`. Lectura dels sensors IR; lògica de correcció (si es desvia, corregir cap a la línia).
- **Pràctica guiada (35'):** calibren i proven el seguidor a la pista.
- **Repte de pista (40'):** completar el recorregut autònom; **mesurar temps**; iterar per millorar; **+ repte:** correcció proporcional (suau).
- **Tancament + autoavaluació (10').** 📡 **Deures de represa (2'):** reparteix (o envia pel Classroom) la targeta [`00_Repas_expres_Radio.md`](../00_General/00_Repas_expres_Radio.md) — la ràdio micro:bit no es toca des de la SA5 i la S1 de la SA8 hi arrenca.

> ⏱️ **Marge:** el temps efectiu real és ~100' (arrencada + recollida), no 120'. Si vas just, retalla primer: **+ repte: correcció proporcional (suau)**.

> ⚖️ **Pont del control proporcional (per al «+ repte», ~5' si algú l'agafa):** el proporcional era **+ampliació a la SA6** — part de l'alumnat no l'ha vist. Abans de deixar-los amb el repte, recorda la idea en una línia: **correcció = Kp·error**, on l'error és *com de lluny és el robot del centre de la línia*. Com més desviat, més gir; a prop del centre, correcció suau (per això no fa ziga-zaga com el tot/res). Qui va fer l'ampliació de SA6 ho reconeixerà; qui no, en té prou amb això per provar-ho. Segueix sent **+ampliació**: el nucli de la SA és el seguidor tot/res.

**Producte:** robot mòbil que completa un repte autònom (seguir línia o evitar obstacles) amb codi modular i **registre d'iteracions de millora**.
**Avaluació:** rúbriques **R1** (codi), **R3** (robot/control), **R4** (documentació).

### Mapa d'avaluació (traçabilitat)
| Instrument | Què evidencia | Criteri | Rúbrica |
|---|---|---|---|
| Demostració a la pista | Comportament autònom (trajectòria/línia/obstacles) | CA4.1 | R3 |
| Codi del robot | Funcions de moviment, lògica de comportament | CA1.1, CA3.1 | R1, R3 |
| Quadern tècnic (25 %) = **formularis de pràctica** (P1-P4, 33 punts cadascun a Classroom) + **full imprès** de cada sessió | Calibratge, mesura d'errors i millores documentades | CA4.1 | R4 |
| Observació del procés | Ús segur del robot a la pista | CA4.1 | R4 |
| Ajuda entre iguals i **revisió creuada** de codi | Cooperació sense producte compartit: línia d'ajuda del quadern + una millora concreta i un dubte al company | CA5.3 | **R5** |

*(CA1.1 = programar en C/C++; CA3.1 = control (llaç tancat); CA4.1 = programar un robot mòbil amb trajectòries i comportaments autònoms. Vegeu [`Programació didàctica/06_Avaluacio_criteris_qualificacio.md`](../../Programació%20didàctica/06_Avaluacio_criteris_qualificacio.md). Comparteix R1, R3 i R4 **abans** de començar.)*

## Errors freqüents
| Error | Causa | Solució |
|---|---|---|
| El robot no va recte | Motors desiguals | Compensar velocitats; calibrar. |
| Gira més/menys de 90° | Temps de gir no calibrat | Ajustar el temps; superfície i bateria afecten. |
| No detecta la línia | Sensors IR sense calibrar / alçada | Ajustar llindar i distància al terra. |
| Es queda encallat amb l'obstacle | Estratègia massa simple | Retrocedir abans de girar; gir més ampli. |

---

## Guió de modelatge (què verbalitzar)

> Frases i preguntes clau per al **Modelatge** de cada sessió (què mirar, què preguntar abans d'executar, error a anticipar).

> ✍️ **Katas (arxivats el 14-11-2026):** ja no formen part de la ruta de l'alumnat. Els enunciats i les solucions són a `docs/arxiu/SA7_katas/`, com a **material d'ampliació per a alumnat avançat**: un kata de 10' per sketch, per escriure el bloc central abans d'obrir el codi.

- **S1 · `01_moviment_basic` (cinemàtica diferencial):** **AVÍS previ:** ajusta els **pins del model** abans de pujar res. Explica el gir amb les mans (dues rodes): *mateixa velocitat = recte; diferent = gir*. Demana predir què fa amb una roda més ràpida. *Error a anticipar:* no va recte per motors desiguals (cal calibrar).
- **S2, 1a hora · `02_trajectoria_quadrat`:** el gir **per temps** és imprecís (depèn de bateria i superfície). Demana **mesurar l'error** del gir de 90° i calibrar. *Error a anticipar:* esperar precisió del control per temps.
- **S2, 2a hora · `03_evita_obstacles`:** és **percepció → decisió → acció** (llaç tancat, SA6). Demana predir l'estratègia quan detecta un obstacle. *Error a anticipar:* estratègia massa simple → es queda encallat.
- **S3 · `04_seguidor_linia`:** calibra el **llindar dels sensors IR** segons la pista. Demana **iterar mesurant el temps** de volta. *Error a anticipar:* no detecta la línia per alçada/llindar mal ajustats.

## Atenció a la diversitat (DUA)

| Via | Mesura |
|---|---|
| **Bastida** (qui s'encalla) | Provar **una funció de moviment cada cop** abans de la trajectòria; donar el bloc de pins ja ajustat; l'**esquelet amb `// TODO`** de la secció «Si t'encalles» de la [pàgina de la pràctica de l'evita-obstacles](codi/03_evita_obstacles/EXPLICACIO.md); si cal, **agrupament puntual** amb un company per a una sessió (cadascú documenta el seu al quadern). |
| **+ Ampliació** (qui va sobrat) | Gir proporcional a la proximitat, correcció suau del seguidor, tornar al punt de sortida; reptes ⭐ de [`Reptes/Reptes_SA7.md`](../../Reptes/Reptes_SA7.md). |
| **Representació múltiple** | Diagrama de decisió (percepció→acció), demostració física, vídeo de les iteracions. |
| **Implicació** | Cada alumne/a tria l'estratègia i el repte de pista; competició amistosa per temps. |

## Cooperació amb treball individual

El treball és **individual** (`Programació didàctica/04_Metodologia.md` §4.3): cada alumne/a programa i prova el seu robot. La cooperació —i el **CA5.3**— s'evidencia en tres moments concrets, no en un producte compartit:

- **Revisió creuada de codi** abans de tancar el repte de pista: cadascú llegeix el codi d'un company i li retorna **una millora concreta i un dubte**.
- **Ajuda documentada** al quadern: la línia «qui m'ha ajudat / a qui he ajudat i com» de cada sessió (és el que alimenta la R5).
- **Depuració a dues veus** i posada en comú quan algú s'encalla a la pista.

Si en alguna sessió convé **ajuntar dues persones** (un rover avariat, una absència llarga), es fa per a aquella sessió: qui **escriu** i qui **verifica**, intercanviant-se a mitja sessió, i cadascú documenta el seu al quadern.

## Pensament computacional i depuració

- **PC d'aquesta SA:** **algorismes** (lògica del seguidor/evita-obstacles) i **descomposició** (moviment en funcions).
- **Depuració:** rutina **DEPURA**; com que el robot és físic, l'*Examina* és **observar el comportament real** i el calibratge (temps de gir, llindar IR).

## Avaluació formativa (instruments)

- **Diana d'autoavaluació** (fitxa) · **Revisió creuada** entre companys (demostració i codi) · **Exit ticket** de tancament.
- El **registre d'iteracions** (temps de volta per intent) és en si mateix avaluació formativa del cicle provar→millorar.
- **Mini-check individual** (10', **inici de la S3**, no qualifica): escriure el `loop()` reactiu de l'evita-obstacles amb les funcions donades. Vegeu [`../00_General/00_Mini_checks_individuals.md`](../00_General/00_Mini_checks_individuals.md).

## Referent (coeducació)

> **Daniela Rus** — directora del CSAIL del MIT, referent mundial en **robòtica mòbil i autònoma** i sistemes distribuïts (eixams de robots, vehicles autònoms).
>
> *Connexió amb la SA:* és exactament el que feu aquí —fer que un robot es mogui i **decideixi sol**—, a escala de recerca. Pregunta: *quins reptes té un vehicle autònom que el vostre seguidor de línia ja insinua?*

## Connexió amb la IA (llavor)

> Llavor conceptual de **2–3'** (eix A del curs; vegeu `../00_IA_a_la_materia.md`). Lliga directament amb el referent (Daniela Rus, vehicles autònoms).

El vostre robot evita obstacles i segueix línia amb **regles programades** (`if` sobre sensors IR/ultrasons). Un cotxe autònom real fa el mateix tipus de decisions, però amb **IA**: **aprèn** a reconèixer vianants, senyals i carrils a partir de **milions d'exemples** (visió per computador).

> *"El vostre seguidor de línia segueix una regla. Un Tesla **aprèn** a veure la carretera. Quina diferència hi ha? Què passa si apareix una situació que **no** era a les dades d'entrenament?"*

**Idea clau:** comportament **programat** (regles que escrivim) vs **après** (patrons que el model dedueix de dades). Bo per debatre límits i seguretat. *(Suport: 1–2 vídeos curts + guia de descàrrega offline a [`SA7_recursos_video_IA.md`](SA7_recursos_video_IA.md).)*

## Context real i ODS

- **Context:** vehicles autònoms, AGV de logística, robots de repartiment.
- **ODS 9** (indústria i innovació) i **ODS 11** (mobilitat urbana sostenible).
