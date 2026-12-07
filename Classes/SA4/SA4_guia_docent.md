# SA4 · Guia docent — Moviment: servos, motors i ponts H

**Durada:** 6 h (3 sessions; curs 2026-27: el T2 té 10 setmanes, vegeu el calendari al doc 08) · **Maquinari:** Arduino UNO + braç MeArm (4 servos) + potenciòmetres + ultrasons + motor DC + driver/pont H (L298N) · **Llenguatge:** C/C++
**Referència:** [`Programació didàctica/13_SA4_Moviment_servos_motors.md`](../../Programació%20didàctica/13_SA4_Moviment_servos_motors.md) · **Esquemes:** [`SA4_esquemes_connexions.md`](SA4_esquemes_connexions.md)

> 🧭 **Com s'usa aquesta guia.** **Abans de la SA:** objectius, material i codi de suport (la logística, al checklist docent). **A cada sessió:** la secció «SESSIÓ n» corresponent, amb el «Guió de modelatge» i els «Errors freqüents» a mà. **Durant tota la SA:** diversitat (DUA), ajuda i revisió entre iguals, i pensament computacional. **En avaluar:** «Avaluació formativa (instruments)». **Per contextualitzar:** context real i ODS.

> 🚩 **Format de passos (3-11-2026):** l'alumnat segueix la **ruta de pràctiques de la [portada](README.md)** al seu ritme: cada pràctica té els passos i el torn de taller a dins i acaba enviant el seu formulari i la foto de la pràctica (tasques «Foto» de Classroom). Tu fas una **arrencada de 5-10'** amb la pràctica de la fita del dia (el guió de modelatge de cada sessió) i després circules. El **quadern imprès** es manté: el full de cada sessió s'omple en acabar.

> 🦾 **Fil conductor (des del 28-10-2026):** totes les pràctiques de la SA es
> fan **sobre el braç MeArm** de cada alumne/a, que es munta en torns de
> taller al final de cada sessió. El motor DC queda com a pràctica curta,
> fora del braç (el pont H es fa servir de debò al rover del T3). Calendari,
> pins i rúbrica: [dossier del braç](../00_General/00_Projecte_T2_Brac.md).

## Objectius de la SA
1. Controlar la **posició** d'un servo dins del seu **rang segur** i la **velocitat/direcció** d'un motor DC.
2. Comprendre per què cal un **driver (pont H)** i una **alimentació externa**.
3. Usar llibreries (`Servo.h`) i estructurar el control en **funcions amb paràmetres**.
4. Relacionar entrada (sensor/potenciòmetre) amb el moviment del braç (control).
5. **Muntar i cablejar** el MeArm seguint una guia tècnica.

## Material per alumne/a
- Arduino UNO + USB, protoboard, cables.
- **Caixa del MeArm** (peces tallades, cargols M3, 4 servos: Starter a la base, 2 MG90S als laterals i 1 KS0194 a la pinça) → [guia de muntatge](../00_General/00_Muntatge_brac_MeArm.md).
- 4 potenciòmetres, ultrasons HC-SR04 amb el seu suport, portapiles 4×AA.
- Motor DC i mòdul driver **L298N** (o pont H del kit), per a la pràctica de la S2.

## Codi de suport (`codi/`)

> Cada sketch té la seva **pàgina de pràctica** (per què es fa + codi explicat per blocs, l'`EXPLICACIO.md` de la seva carpeta): és el text que l'alumnat pot rellegir si falta a classe o repassa a casa. El guió oral de sota continua sent teu.

| Fitxer | Contingut |
|---|---|
| `01_servo_potenciometre.ino` | El servo de la base del braç controlat per potenciòmetre; la mateixa pàgina explica el pas 0 (centrar els 4 servos). |
| `02_motor_pont_h.ino` | Motor DC (fora del braç): direcció + velocitat (PWM) amb L298N (amb esquelet «Si t'encalles» a la seva pàgina). |
| `03_ultrasons_brac.ino` | L'ultrasons de l'estació de recollida fa girar la base i obrir la pinça. |
| `04_brac_potenciometres.ino` | Producte: el MeArm amb 4 potenciòmetres, rang segur i zona morta. |
| `05_dos_servos_millis.ino` | Bastida S3 (opcional, 10'): base i pinça a ritmes diferents sense `delay()` (patró `millis()`, prepara la SA6). |

## Mètode de projecte i continuïtat
- **Cicle de treball** (com a tot el curs): *analitzar → dissenyar → prototipar → provar → millorar* (vegeu SA1). El **producte** n'és el recorregut complet i el **quadern tècnic** el documenta.
- **Lectura de codi amb PRIMM:** a cada *modelatge* l'alumnat **prediu** què farà el sketch **abans** d'executar-lo, després l'**investiga**, el **modifica** i en **crea** un de nou. **Operativa (val per a totes les sessions amb codi):** dedica els primers ~5' del Modelatge a projectar el codi nou **sense executar-lo** i recollir prediccions; només després, executa i investiga.
- **Pont (d'on venim / on anem):** ve de la **SA3** (sensors) → portem a la **SA5** (micro:bit + MicroPython, **canvi de plataforma i llenguatge**). El control sensor→moviment d'aquí és la llavor del **control** (SA6) i la **robòtica mòbil** (SA7).
- **Activació de cada sessió (rutina #1 del curs):** els primers **5'** dels 10' d'activació són la **graella de repàs espaiat** — 3 preguntes projectades, tothom escriu, no qualifica. Les graelles d'aquesta SA, llestes per projectar, són al [banc](../00_General/00_Banc_activacio_repas.md); la pregunta ganxo que obre cada sessió, aquí sota, ocupa la resta. *(El dia del mini-check, el mini-check les substitueix totes dues.)*

---

## SESSIÓ 1 (2 h) — El servomotor i el motor DC (la base del braç)

> 📅 **Curs 2026-27 (des del 7-12-2026):** la SA4 passa de 4 a 3 sessions perquè el T2 només té 10 setmanes (11-01 → 16-03-2027). El motor DC, que ja era una pràctica curta i fora del braç, s'ajunta amb el servo en aquesta S1. La sessió es fa en dues hores separades: **dilluns = 1a hora** (servo i pas 0) i **dimarts = 2a hora** (motor DC i taller).

- **Activació (5'):** *"Com es controla l'angle exacte d'un braç robòtic? I per què no puc connectar un motor directament a un pin?"* Reparteix les caixes del MeArm.
- 🔭 **Referent (1', dins l'activació):** **Edith Clarke**, primera enginyera elèctrica professional — potència i transmissió, el perquè de l'alimentació externa ([guió](../00_General/00_Referents_tecnologia.md)).
- **1a hora · Pràctica 1 (servo, 40'):** modelatge de `01_servo_potenciometre.ino` amb el **servo de la base** (`Servo.h`, `attach()`, `write(angle)` 0-180°, diferència servo ↔ motor DC) i control amb el potenciòmetre (`map(0-1023 → 0-180)`). Després, el **pas 0** del taller: amb el mateix sketch i `write(90)`, els 4 servos centrats i etiquetats.
- **2a hora · Pràctica 2 (motor DC, 25'):** `02_motor_pont_h.ino`. **Pont H** (L298N): `IN1`/`IN2` (direcció), `ENA` (velocitat per PWM), **massa comuna**. Només les tres funcions (`endavant`, `enrere`, `atura`) funcionant; la seqüència pròpia és ⭐. Avisa d'entrada: *el motor no és del braç, és per al rover del T3*.
- 🔧 **Torn de taller del braç (25'):** **blocs A-B** de la [guia de muntatge](../00_General/00_Muntatge_brac_MeArm.md) (banyes, base i laterals).
- **Tancament (10'):** formulari de la Pràctica 1 i full del quadern imprès. El formulari de la Pràctica 2 s'envia a la S2, quan tinguin els angles límit del calibratge.

> ⏱️ **Marge:** és la sessió més plena de la SA. Si vas just, retalla primer: **l'escombrada i la seqüència pròpia del motor** (l'escombrada ja és feta a la Pràctica 2, pas 4, per al calibratge). El pas 0 no es retalla: sense ell no es pot muntar. Si els blocs A-B no s'acaben, es fan al començament del torn de la S2.

**Punt clau:** el servo es controla per posició (angle); el motor DC, per sentit i velocitat amb un **driver**. Tots dos van amb **alimentació externa i massa comuna** (mai el motor des del pin 5V). El pas 0 es fa amb **un sol servo connectat cada vegada**: així n'hi ha prou amb l'USB.

---

## SESSIÓ 2 (2 h) — Del sensor al braç (+ pinça)
- **Activació (10'):** *"Com sap un braç d'una fàbrica que ha arribat una peça a la cinta?"*
- **Modelatge (15'):** `03_ultrasons_brac.ino`. Integració: l'ultrasons de l'estació de recollida mesura la distància → si hi ha objecte, la base s'hi gira i la pinça s'obre (percepció→acció). Primer cop de l'HC-SR04 i d'una **funció que retorna un valor** (`mesuraDistancia()`): 5' amb l'analogia del ratpenat; **pins** (D7/D8, perquè el D11 és la pinça).
- **Pràctica guiada (20'):** connecten l'ultrasons i els servos de base i pinça amb piles; omplen la taula distància → què fa el braç amb el Serial Plotter obert.
- 🔧 **Torn de taller del braç (55'):** **blocs C-D**: pinça (passos 7-8) i **calibratge** dels servos de pinça, esquerre i dret amb l'escombrada de la Pràctica 2 (passos 9-11), i **començar el bloc E** (passos 12-18). El **pas 15 es fa en parella**: organitza-ho perquè tothom ajudi i sigui ajudat (evidència per a R5). Que anotin al quadern els angles límit.
- **Tancament (10'):** formularis de les Pràctiques 2 (angles límit) i 3 i full del quadern imprès (taula distància→braç i angles límit).

> ⏱️ **Marge:** el temps efectiu real és ~100'. Si vas just, retalla primer: **el repte ⭐** (pinça proporcional amb `map()`). El calibratge no es retalla: el bloc E i la S3 el necessiten fet. El bloc E es pot acabar al principi de la S3.

**Punt clau:** la sortida (moviment del braç) depèn de l'entrada (sensor) → primer pas cap al **control** (SA6). Fes notar el «ball» del braç amb l'objecte **just al llindar**: és el problema que la **histèresi** de la SA6 resoldrà.

> 🧩 **Bastida `millis()` (10', per a qui acaba aviat — recomanat, prepara la SA6):** [`05_dos_servos_millis`](codi/05_dos_servos_millis/EXPLICACIO.md): base i pinça a ritmes diferents **sense `delay()`**. Repesca el concepte presentat a la SA2 S1 («`delay()` bloqueja») i és el patró que la **màquina d'estats del braç** (SA6) dona per sabut. Si no hi arriba ningú, reserva els 10' d'escalfament previstos a la S3 de SA6.

---

## SESSIÓ 3 (2 h) — Producte: el braç amb potenciòmetres
- **Mini-check individual (10', substitueix l'activació):** les 3 línies del servo a 90° + per què els servos i el motor DC van amb alimentació externa — [`00_Mini_checks_individuals.md`](../00_General/00_Mini_checks_individuals.md).
- 🔧 **Taller i cablatge definitiu (25'):** qui no hagi acabat el bloc E, l'acaba ara; 4 servos a les piles amb GND comú i 4 potenciòmetres a A0-A3 ([mapa de pins](../00_General/00_Projecte_T2_Brac.md#cablatge)).
- **Pràctica (45'):** `04_brac_potenciometres.ino`. Amb el Monitor sèrie obert, troben els **angles límit** de cada servo, els posen a les constants `_MIN`/`_MAX` i ajusten la zona morta.
- **Documentació + defensa (15'):** **mini-defensa individual** (1' per alumne/a) amb la **mini-rúbrica R4·DO** ([`07_Rubriques.md`](../../Programació%20didàctica/07_Rubriques.md)): **una decisió tècnica justificada** (per què aquests angles límit, per què aquesta zona morta).
- **Tancament (10'):** formulari de la Pràctica 4, **Entrega final** (autoavaluació + checklist) i full del quadern imprès.

> ⏱️ **Marge:** el temps efectiu real és ~100'. Si vas just, retalla primer: **la prova d'agafar un objecte** (passa a la SA5-S2, on el braç obeeix ordres). Aquesta sessió **ja no és comprimible**: el braç amb potenciòmetres és la base de la SA5 i la SA6.

**Producte:** el braç MeArm muntat i controlat amb quatre potenciòmetres, dins dels seus angles límit.
**Avaluació:** rúbriques **R1** (codi), **R2** (circuit), **R3** parcial (control).

### Mapa d'avaluació (traçabilitat)
| Instrument | Què evidencia | Criteri | Rúbrica |
|---|---|---|---|
| Producte (el braç amb potenciòmetres) | Control de posició dins del rang segur, sensor→actuador (S2) | CA3.1 | R3 (parcial), R1 |
| Repte de codi (funcions amb paràmetres) | `Servo.h`, lògica del pont H, `map()`, funcions | CA1.1 | R1 |
| Quadern tècnic (25 %) = **formularis de pràctica** (P1-P4, 33 punts cadascun a Classroom) + **full imprès** de cada sessió | Respostes ✍️ (pont H, taula distància→braç, angles límit) + preguntes de reflexió + errors | CA1.1 | **R4** |
| Observació de muntatge segur | Massa comuna, servos a les piles, no alimentar motors des de l'Arduino; muntatge del MeArm seguint la guia | CA2.1 | R2 |
| Ajuda entre iguals i **revisió creuada** de codi | Cooperació sense producte compartit: línia d'ajuda del quadern + una millora concreta i un dubte al company | CA5.3 | **R5** |

*(CA1.1 = programar en C/C++; CA2.1 = dissenyar/muntar circuits amb seguretat; CA3.1 = implementar sistemes de control. Vegeu [`Programació didàctica/06_Avaluacio_criteris_qualificacio.md`](../../Programació%20didàctica/06_Avaluacio_criteris_qualificacio.md). Comparteix R1, R2 i R3 **abans** de començar.)*

## Errors freqüents
| Error | Causa | Solució |
|---|---|---|
| El servo vibra/no arriba a l'angle | Alimentació insuficient | Alimentació externa de 5 V; massa comuna. |
| El motor no gira | Falta `ENA` en HIGH/PWM o massa no comuna | Activar `ENA`; unir GND Arduino–driver–piles. |
| L'Arduino es reinicia en moure el motor | Pic de corrent des del 5V | Mai alimentar el motor des de l'Arduino. |
| Gira sempre en el mateix sentit | `IN1`/`IN2` mal posats | Revisar la lògica IN1≠IN2 per a cada sentit. |

---

## Guió de modelatge (què verbalitzar)

> Frases i preguntes clau per al **Modelatge** de cada sessió (què mirar, què preguntar abans d'executar, error a anticipar).

> ✍️ **Katas (arxivats el 14-11-2026):** ja no formen part de la ruta de l'alumnat. Els enunciats i les solucions són a `docs/arxiu/SA4_katas/`, com a **material d'ampliació per a alumnat avançat**: un kata de 10' per sketch, per escriure el bloc central abans d'obrir el codi.

- **S1 · `01_servo_potenciometre` (servo):** distingeix **servo** (controla *posició*/angle 0–180°) de **motor DC** (gir continu). Demana predir on anirà `write(90)`: és exactament el **pas 0** del muntatge. Avís: *si mous diversos servos, alimentació externa*. *Error a anticipar:* el servo vibra per alimentació insuficient.
- **S1 (2a hora) · `02_motor_pont_h` (pont H):** dibuixa la **taula IN1/IN2** per a cada sentit i assenyala **ENA = velocitat (PWM)**. Repeteix com un mantra: *MASSA COMUNA, mai el motor des del 5V*. *Error a anticipar:* l'Arduino es reinicia pel pic de corrent del motor.
- **S2 · `03_ultrasons_brac` (percepció→acció):** és el **primer cop** que veuen l'HC-SR04 i una **funció que retorna un valor** (des del 3-11-2026 ja no es fan a la SA3): explica el ratpenat (crida i escolta l'eco) i que `mesuraDistancia()` **et torna** un número amb `return`; pregunta *per què l'ultrasons va al D7/D8* (el D11 és la pinça). Pregunta: *"què farà el braç amb l'objecte just a 15 cm?"* (el «ball»: llavor de la histèresi).
- **S3 · `04_brac_potenciometres` (integració):** pregunta *què passa si el `map()` va a 0-180 en lloc del rang segur* (el servo força el topall). Explica el `&` de `mouSiCal()` amb la imatge de l'original vs la fotocòpia.

> 🤖 **Fil conductor de robots (des del 28-10-2026):** el MeArm **es munta
> en els torns de taller de les S1-S3** i la S3 n'és el **producte**
> ([`00_Fil_conductor_robots.md`](../00_General/00_Fil_conductor_robots.md),
> [dossier](../00_General/00_Projecte_T2_Brac.md)). Curs 2026-27: la SA4
> ja s'ha comprimit a 3 sessions (vegeu la S1), així que el T2 ja no té
> cap sessió de marge.
>
> *Contingència:* si les peces no eren tallades a la s13, les pràctiques es
> fan amb **servos solts a la breadboard** (cap pràctica no depèn del braç) i
> el muntatge sencer es fa a la S3 (~1 h) i la Pràctica 4 passa a la SA5-S2. Si el prototip del MeArm va
> fallar, el pla B és `brac.svg` (3 servos): vegeu el dossier.

## Atenció a la diversitat (DUA)

| Via | Mesura |
|---|---|
| **Bastida** (qui s'encalla) | Moure el servo a **angles fixos** abans del control amb potenciòmetre; donar la **taula de lògica del pont H** ja resolta; l'**esquelet amb `// TODO`** de les funcions de moviment a la [pàgina del motor](codi/02_motor_pont_h/EXPLICACIO.md) i el de `millis()` a la [pàgina de `05_dos_servos_millis`](codi/05_dos_servos_millis/EXPLICACIO.md); al taller, parella de muntatge al pas 15. |
| **+ Ampliació** (qui va sobrat) | Dos servos coordinats, pinça proporcional a la distància, `05_dos_servos_millis`; reptes ⭐ de [`Reptes/Reptes_SA4.md`](../../Reptes/Reptes_SA4.md) (dispensador, registre/replay). |
| **Representació múltiple** | Esquemes SVG del braç, simulació Wokwi (servo), guia de muntatge amb les fotos oficials, codi comentat. |
| **Implicació** | Cada alumne/a tria els angles, la tasca que farà el braç i el decora (etiquetes, colors) com a seu. |

## Cooperació (amb treball individual)

El treball és **individual**: cadascú munta el seu circuit, escriu el seu codi i lliura el seu producte ([`04_Metodologia.md` §4.3](../../Programació%20didàctica/04_Metodologia.md)). La cooperació —el **CA5.3** i la **R5**— s'evidencia en la **revisió creuada de codi** (abans de tancar el producte, cadascú llegeix el codi d'un company i li retorna **una millora concreta i un dubte**) i en l'**ajuda documentada** al quadern («qui m'ha ajudat / a qui he ajudat»).

> Si en algun moment ajuntes dues persones (material que falla, una absència, un repte massa gros), reparteix només dos rols —**qui escriu** i **qui verifica**— i fes que s'intercanviïn a mitja sessió; el lliurable continua sent de cadascú.

## Pensament computacional i depuració

- **PC d'aquesta SA:** **descomposició del moviment** (agafar un objecte = girar → baixar → tancar → pujar) i **abstracció** amb funcions (`llegeixAngle()`, `mouSiCal()`, `endavant()`…: una funció, quatre articulacions).
- **Depuració:** rutina **DEPURA**; atenció especial a la **seguretat elèctrica** en aïllar el problema (alimentació, massa comuna).

## Avaluació formativa (instruments)

- **Diana d'autoavaluació** (fitxa) · **Revisió creuada de codi** (una millora concreta i un dubte sobre el codi d'un company) · **Exit ticket** de tancament.
- **Mini-check individual** (10', **inici de la S3, substitueix l'activació**, no qualifica): les 3 línies del servo a 90° + per què el motor DC va amb alimentació externa. Vegeu [`../00_General/00_Mini_checks_individuals.md`](../00_General/00_Mini_checks_individuals.md).

## Referent (coeducació)

> **Cynthia Breazeal** — enginyera del MIT, pionera de la **robòtica social** (robots que es mouen i interaccionen per comunicar-se, com Kismet i Jibo).
>
> *Connexió amb la SA:* el moviment controlat (servos, motors) no només **desplaça** —també **expressa i assisteix** (robòtica assistencial, ODS 10)—. Pregunta: *quins moviments fan que un robot sembli "viu" o proper?*

## Context real i ODS

- **Context:** braços robòtics industrials (cadenes de muntatge, *pick and place*), cirurgia robòtica, pròtesis de mà, robòtica assistencial.
- **ODS 9** (indústria i innovació) i **ODS 10** (reduir desigualtats: accessibilitat i tecnologia assistencial).
