# 04 · Metodologia

## 4.1. Principis metodològics

La matèria adopta un **enfocament competencial** basat en **situacions d'aprenentatge** contextualitzades, coherent amb el Decret 171/2022. Principis:

- **Aprendre fent** (*learning by doing*) i **fes-ho tu mateix** (*DIY*): cada concepte es consolida amb una pràctica real.
- **Aprenentatge basat en projectes (ABP)** i en **reptes**: les unitats culminen en un producte/repte.
- **Design thinking i metodologies àgils**: iteració, prototip mínim viable, millora contínua.
- **L'error com a part de l'aprenentatge**: la depuració (*debugging*) és contingut, no fracàs.
- **Progressió del concret a l'abstracte**: del component físic al sistema autònom; del codi guiat al codi autònom.

## 4.2. Estructura tipus d'una sessió (2 h)

| Fase | Temps | Descripció |
|---|---|---|
| **0. Arrencada i preparació** | 5-10' | Repartiment i recompte de kits, encesa d'ordinadors, obrir l'IDE/simulador, seleccionar placa/port. **No es pot ometre:** és temps real d'aula. |
| **Activació** | 10' | Repte o pregunta inicial; recuperació del que se sap. Inclou la **graella de repàs espaiat** (5': 3 preguntes retrospectives — sessió anterior · SA anterior · trimestre —, tothom escriu, no qualifica). Banc complet per sessió: `../Classes/00_General/00_Banc_activacio_repas.md`. |
| **Modelatge (amb PRIMM)** | 20' | El docent mostra el concepte/codi clau (live coding). **Predir abans d'executar:** projecta el codi nou **sense executar-lo** i recull prediccions (~5') *abans* d'investigar-lo. |
| **Pràctica guiada** | 30-40' | Cadascú segueix els passos de la pràctica: replica el sketch donat i el modifica. *(El kata d'escriptura de 10' és opcional des del 14-11-2026: vegeu la nota sobre els katas, més avall.)* |
| **Pràctica autònoma / repte** | 30-40' | Repte obert que aplica el concepte. El **"+ repte"** fa de marge: s'escurça si la sessió va justa. |
| **Tancament i registre** | 10' | Posada en comú, autoavaluació i **quadern tècnic** (*logbook*). |
| **Recollida** | 5' | Desconnexió segura, recompte i ordre del material. |

> ⏱️ **Temps realista (important per a la planificació):** la suma de les fases nuclears és de ~110-120', però **l'arrencada i la recollida (15-20') són temps real** que sovint no es pressuposta. El temps lectiu efectiu d'una sessió de 2 h és de ~95-105'. Per no quedar endarrerit: tracta el **registre del quadern com a distribuït** (2-3' després del modelatge i del repte, no tot al final) i considera el **"+ repte" com a marge**, no com a obligatori.
>
> 👥 **Els minutatges d'aquest material estan calculats per a un grup mitjà** (~20-24 alumnes). **Amb un grup petit, les sessions van clarament més folgades**, i val la pena saber per què: el que encongeix **no** és el contingut sinó la **cua d'ajuda** i la logística. Concretament:
>
> | Fase | Amb grup petit |
> |---|---|
> | Arrencada i recollida | 15-20' → **8-10'** (menys material a repartir i recomptar) → el temps efectiu puja a **~110'** |
> | Modelatge | **igual**: són exposició i escriptura individual, no depenen de la ràtio |
> | Pràctica guiada i repte | **-25/-30 %**: pots atendre tothom sense que ningú esperi torn |
> | Mini-defenses i defenses | proporcionals al nombre d'alumnes (amb 5, ~5' en lloc de ~12') |
>
> Conseqüència pràctica: **amb menys de ~10 alumnes, les notes de «Marge» de les sessions més carregades deixen de ser crítiques** i les retallades que proposen passen a ser opcionals. Amb un grup gran, són obligatòries.

## 4.2 bis. De llegir codi a escriure'l: retirada progressiva de la bastida

Amb PRIMM l'alumnat sempre parteix de **codi donat**; el projecte final (SA9) demana **escriure'n de propi**. Perquè el salt no es faci de cop, la bastida es retira **per graons planificats**:

| Tram | Bastida | Què fa l'alumnat |
|---|---|---|
| **SA1–SA3** | PRIMM complet sobre codi donat. | Prediu, modifica i amplia sketches. **Des de la SA3**, abans de codificar el repte escriu el **pseudocodi (3–5 línies)** al quadern: és el pas *Dissenyar* del mètode de projecte fet visible. |
| **SA4–SA6** | Codi donat com a **referència**, no com a plantilla. | La fase **Crea** de cada repte parteix del **pseudocodi propi**; el sketch de la sessió es consulta, no es retoca. |
| **SA7–SA8** | Full-xuleta d'API (les crides, sense estructura). | **Un repte per SA "a full en blanc"**: editor buit, només amb la xuleta i el pseudocodi propi. |
| **SA9** | Cap (plantilla d'esquelet opcional). | Escriu el seu propi codi (per això la SA9 **no** té PRIMM). |

> ✍️ **Si fas servir els katas (opcionals i arxivats), segueixen els mateixos trams:** **SA2-SA3**, el kata és la **rèplica** del que s'ha modelat (fixar sintaxi); **SA4-SA6**, és una **variació** del que s'ha modelat (transferir el patró amb valors o peça diferents); **SA7-SA8**, el kata es fa **abans** que el docent modeli el bloc (enunciat de comportament: primer escriuen, després el modelatge tanca). En cada sessió hi ha **un sol kata** (el del sketch nuclear); el dia de mini-check, el mini-check el substitueix (mateix múscul: escriptura individual).
>
> 🗄️ **Des del 14-11-2026**, els katas de totes les SA (SA2-SA8) són arxivats a `docs/arxiu/` (material d'ampliació per a alumnat avançat): ja no formen part de la ruta de l'alumnat.

**El pseudocodi, tal com el demanem** (paraules pròpies, sense sintaxi; una acció per línia):

```
REPETEIX sempre:
    llegeix la distància
    SI distància < 10  → encén el LED i fes sonar el piezo
    SINÓ               → apaga-ho tot
```

> Val igualment un **diagrama de flux** senzill (rombes per a decisions, rectangles per a accions). El pseudocodi/diagrama **s'ensenya abans d'obrir l'editor**: 2 minuts del docent amb cada alumne/a eviten 20 minuts de codi sense rumb, i és la bastida de "diagrames de flux" que promet `05_Atencio_a_la_diversitat.md`.

## 4.3. Agrupaments: **el treball és individual**

**Cada alumne/a munta el seu circuit, escriu el seu codi, construeix el seu
robot i lliura el seu producte.** Tots els lliurables i tots els instruments
d'avaluació són individuals. És la conseqüència d'una ràtio petita: quan hi
ha material per a tothom, el treball en parella deixa de ser una necessitat
logística i passa a amagar qui no programa mai (l'*efecte passatger*).

- **Agrupament puntual, decisió del docent.** Si en algun moment convé
  ajuntar dues persones —material que falla, una absència llarga, un repte
  massa gros per a algú—, es fa **per a aquella sessió**, sense que això
  canviï el lliurable: cadascú documenta el seu al quadern. Quan es treballa
  en parella, els dos rols que val la pena separar són **qui escriu** i **qui
  verifica**, i s'intercanvien a mitja sessió.
- **Equips per al projecte final (SA9):** també **individual per defecte**.
  Amb grups petits, cada alumne/a defensa el seu projecte; si dos volen fer
  un repte més ambiciós junts, ha de quedar clar **qui ha fet què** al
  dossier i la defensa continua sent individual.

> ⚖️ **I la competència de cooperar?** El **CA5.3** («…i treballar
> cooperativament») és criteri oficial i no desapareix: el que canvia és
> **on** s'evidencia. En lloc del producte compartit, la cooperació es
> treballa i s'observa en:
>
> - la **revisió creuada de codi** (*code review*): abans de tancar un
>   producte, cadascú llegeix el codi d'un company i li retorna una millora
>   concreta i un dubte;
> - **l'ajuda documentada**: al quadern hi ha una línia de «qui m'ha ajudat /
>   a qui he ajudat i com» a cada sessió (és el que després alimenta la R5);
> - les **posades en comú** i la depuració a dues veus quan algú s'encalla;
> - la **mostra** de final de curs, que es prepara entre tots.
>
> Això és cooperació real i observable, i evita el problema clàssic del
> producte d'equip: que la nota de grup tapi qui no hi ha treballat.

## 4.4. Eines i entorns

- **Programació:** Arduino IDE (C/C++), editor Python de micro:bit / Thonny, MakeCode (transició).
- **Simulació:** **Tinkercad Circuits** i **Wokwi** (C++ i MicroPython) per a treball previ, aules nombroses o alumnat sense placa en un moment donat.
- **Documentació:** **Quadern tècnic (25 %):** al T1, les preguntes dels formularis de pràctica i el full resum en paper; al T2 i al T3, el quadern imprès, que es contesta a classe i es passa als formularis.
- **Gestió d'aula:** rúbriques compartides, llistes de verificació, exemples model.

> Els recursos concrets (lliçons, bancs de pràctiques, tutorials) són a `Recursos/Recursos_Professorat_Robotica_1Batx.xlsx`.

## 4.5. El quadern tècnic (*logbook*)

Element vertebrador de l'avaluació contínua. Per a cada pràctica/projecte, l'alumnat hi recull:
- Objectiu i esquema del circuit.
- **Pseudocodi o diagrama de flux** del repte (pas *Dissenyar* — vegeu §4.2 bis), abans del codi.
- Codi comentat i decisions de disseny.
- Proves realitzades, errors trobats i com s'han resolt.
- Conclusions i possibles millores.
- **Glossari personal:** 3 termes nous per SA, amb l'equivalent en **anglès** i una definició pròpia (a partir de `Classes/00_General/00_Glossari_tecnic.md`): la documentació real de la professió és en anglès, i el pont s'ha de construir des del primer dia.

**Dues entrades que tanquen el bucle metacognitiu** (el registre només ensenya si algú hi torna):
- **«Els meus 3 errors del trimestre»** (tancament de cada trimestre): rellegir els apunts DEPURA propis i triar els 3 errors més instructius — què va passar, com es va trobar, què faig diferent ara. És **repàs actiu** del propi material.
- **Pla de millora personal** després de cada prova trimestral (3 línies: què m'ha fallat · què practicaré · com ho comprovaré), que el docent recupera a l'inici de la SA següent (vegeu les proves de `Avaluació/`).

## 4.6. Perspectiva de gènere i coeducació

Principis (amb l'instrument que els fa operatius entre parèntesis):

- **Tothom programa, tothom munta, tothom documenta.** Amb treball individual (§4.3) desapareix d'arrel el biaix que la rotació de rols intentava corregir: ningú no pot quedar-se de «secretari/ària» mentre un altre programa. El que cal vigilar ara és **qui demana ajuda i a qui li'n demanen**: si sempre són els mateixos qui expliquen i els mateixos qui escolten, el biaix reapareix per la porta del costat. La línia d'ajuda del quadern ho fa visible.
- **Referents en enginyeria i tecnologia** lligats al contingut: un per SA, 1 minut dins l'activació de la S1 (`Classes/00_General/00_Referents_tecnologia.md`).
- **Reptes contextualitzats en àmbits diversos** (salut, sostenibilitat, accessibilitat) per ampliar l'interès.

Pautes de gestió d'aula:

1. **Repartiment del suport docent:** l'experiència prèvia amb Arduino/programació **no** es distribueix per gènere de manera neutra. Amb treball individual això es veu de seguida a la prova diagnòstica: reparteix-hi el teu temps a consciència en lloc de deixar que se l'emporti qui més crida. Si en algun moment ajuntes dues persones puntualment (§4.3), vigila que qui té menys experiència **escrigui**, no que miri.
2. **A les defenses orals:** cadascú defensa el que ha fet ell mateix; torn de preguntes moderat pel docent donant la primera paraula de manera repartida al llarg del trimestre.
3. **Observació:** el desequilibri de participació és un **indicador trimestral** del sistema (vegeu `06b_Avaluacio_programacio_i_practica_docent.md` §1) — es mesura, no s'intueix.
4. **Llenguatge i exemples:** enunciats i contextos sense marca de gènere implícita (el «vosaltres» genèric, exemples d'usuaris diversos als productes).

## 4.7. Sostenibilitat i ètica (ODS)

- Reutilització de components, gestió de residus electrònics, consum energètic dels sistemes.
- Reflexió sobre l'impacte social de l'automatització i la IA.

## 4.8. Espais

- **Aula taller / laboratori** amb llocs de treball, alimentació i emmagatzematge de kits.
- Aula amb dispositius per a programació i simulació.
- Espai obert per a proves de robòtica mòbil (circuits de terra per a SA7 i SA9).

## 4.9. Atenció a la diversitat (resum)

Es despleguen mesures universals, addicionals i intensives detallades a `05_Atencio_a_la_diversitat.md`: activitats multinivell, reptes d'ampliació, bastides (codi base, plantilles) i agrupament puntual de suport quan convingui.
