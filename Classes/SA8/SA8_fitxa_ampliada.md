# SA8 · Fitxa ampliada (aprofundiment) — IoT i IA

> 📄 **Versió ampliada**: conté totes les activitats, rutines (revisió creuada, exit ticket, ODS…) i ampliacions. La fitxa que fa **tot l'alumnat** és la base: **[SA8_fitxa_alumnat.md](SA8_fitxa_alumnat.md)**.

> 🧑‍🎓 **Quan toca obrir-la?** És **opcional**: quan portis la **fitxa base al dia** i vulguis més (ampliacions, pensament computacional). Algunes rutines (revisió creuada, exit ticket) les activarà el **docent** a l'aula quan toqui.

> 🗺️ **Quan s'usa cada apartat:** les **Activitats 1–3** segueixen les mateixes sessions que la fitxa base (aquí amb més detall; la 2 va **després** de l'auditoria IoT) · **Si t'encalles** i **Pensament computacional**: durant el treball · **Vols més?**: amb el nucli al dia · **Exit ticket**: els últims 2' de cada sessió · **Diana**, **Revisió creuada** i **Quadern tècnic**: en tancar la SA · **Context real i ODS**: quan el docent l'activi.

**Nom:** ______________________  **Data:** __________

> Connectaràs dispositius (telemetria/IoT) i faràs que el sistema "reconegui" patrons (IA). Pensa també en l'**ètica de les dades**.

---

## Activitat 1 · Telemetria (S1, 1a hora)
0. **PREDIU** (abans d'executar): mirant [`01_telemetria_emissor.py`](codi/01_telemetria_emissor.py) i [`02_telemetria_receptor.py`](codi/02_telemetria_receptor.py), què creus que mostrarà la placa receptora? ____________________
1. Carrega [`01_telemetria_emissor.py`](codi/01_telemetria_emissor.py) i [`02_telemetria_receptor.py`](codi/02_telemetria_receptor.py) en **les teves dues plaques** (mateix `group` a totes dues, i **diferent del dels companys**: fes servir el teu número de llista) i **comprova** la predicció.
2. Quines magnituds envies? __________________ Cada quant? __________
3. Registra 5 lectures rebudes:

| # | Valor |
|---|---|
| 1 | |
| 2 | |
| 3 | |
| 4 | |
| 5 | |

4. **Repte:** envia dues magnituds etiquetades (`T:..`, `L:..`). **+ Repte:** alerta per llindar.

## Activitat 2 · Disseny IoT (S1, després de l'auditoria)
A la S1 has **auditat** un producte del mercat ([SA8_auditoria_iot.md](SA8_auditoria_iot.md)). Ara canvia de bàndol: dissenya un sistema IoT del teu entorn (hort, aula, casa...) **que passaria la teva pròpia auditoria**:

| Element | La teva proposta |
|---|---|
| Què mesura | |
| Com transmet les dades | |
| Qui les fa servir | |
| **Recull alguna dada personal?** (identifica una persona?) | |
| **Consentiment:** qui ho ha d'autoritzar? | |
| Un risc de privacitat/seguretat | |
| Una mesura per reduir-lo (minimitzar, xifrar, no conservar…) | |

## Activitat 3 · Introducció a la IA (S2)
1. Carrega [`03_ia_gestos.py`](codi/03_ia_gestos.py). Quins gestos classifica? ____________________
2. Quina diferència hi ha entre **regles fetes a mà** i **aprenentatge automàtic**? ____________
3. **De regles a ML real:** fes la pràctica [`SA8_practica_teachable_machine.md`](SA8_practica_teachable_machine.md) (entrena un classificador amb **exemples**). Quantes classes has fet servir i quants exemples per classe? __________
4. **Repte:** afegeix una classe nova (de gest o al teu model de Teachable Machine). Quina? __________
5. **Biaix:** el teu classificador s'ha provat només amb les **teves** dades. Amb qui podria fallar i per què? ______________________________________________
6. **Reflexió ètica:** un benefici i un risc de la IA:
   - Benefici: ______________________________________________________
   - Risc: __________________________________________________________
   - **Consentiment:** si el teu sistema mesurés una persona, com li demanaries permís? ______________________________________________

**Autoavaluació** (situa't; la nota és 0-10):
| Criteri | Nivell |
|---|---|
| El sistema connectat / classificador funciona (R1, R3) | ☐ Insuficient ☐ Suficient/Bé ☐ Notable ☐ Excel·lent |
| El disseny IoT considera riscos i privacitat (R3) | ☐ Insuficient ☐ Suficient/Bé ☐ Notable ☐ Excel·lent |
| La reflexió ètica és argumentada (R4) | ☐ Insuficient ☐ Suficient/Bé ☐ Notable ☐ Excel·lent |

---

## Ajuda entre iguals (cooperació)

El sistema és **teu**: tu escrius l'emissor i el receptor, tu fas l'auditoria i tu entrenes el classificador. La cooperació no és repartir-se la feina, sinó **fer avançar els altres**. Apunta a cada sessió qui t'ha ajudat i a qui has ajudat (és el mateix que va al quadern):

| | S1 | S2 |
|---|---|---|
| Qui m'ha ajudat i en què | | |
| A qui he ajudat i com | | |

---

## Si t'encalles

1. **Pista 1:** comprova que les dues plaques comparteixen el mateix `group` de ràdio.
2. **Pista 2:** mira les dades al port sèrie: arriben? estan ben etiquetades (`T:..`)?
3. **Pista 3:** aplica la **rutina DEPURA** i demana ajuda **explicant què ja has provat**.

> **DEPURA:** **D**escriu · **E**xamina (dades al sèrie) · **P**rova una hipòtesi cada cop · **U**bica · **R**epara · **A**punta-ho.

## Vols més?

- **Reptes ⭐:** [`Reptes/Reptes_SA8.md`](../../Reptes/Reptes_SA8.md) (estació meteo, alerta, gestos).
- **Simuladors:** micro:bit a **python.microbit.org**; telemetria ESP32 a `Simulacions/Wokwi/SA8_telemetria_esp32/`.

---

## Pensament computacional d'aquesta SA

Treballes amb **DADES** (recollir, etiquetar, transmetre) i amb **CLASSIFICACIÓ** (la IA per regles decideix una categoria a partir de valors). Quines dades necessita el teu classificador per encertar? ______________________

## Diana d'autoavaluació

Situa't (0-10):

| Criteri | Insuficient | Suficient/Bé | Notable | Excel·lent |
|---|---|---|---|---|
| Envio i registro dades entre dispositius (telemetria) | ☐ | ☐ | ☐ | ☐ |
| Explico l'arquitectura IoT i els seus riscos | ☐ | ☐ | ☐ | ☐ |
| Distingeixo regles fetes a mà i aprenentatge automàtic | ☐ | ☐ | ☐ | ☐ |

## Revisió creuada (2 estrelles i un desig — amb criteris)

Intercanvia el sistema IoT/IA amb un company o companya. **Primer mira'l amb criteris de les rúbriques R3 i R4** (marca ✓ o ✗):

| Criteri | ✓/✗ |
|---|---|
| Les **dades arriben i es veuen** (pantalla o port sèrie) — R3 | |
| Identifica un **risc de privacitat** amb una mesura concreta — R4 | |
| Sap dir **amb qui podria fallar** el seu classificador i per què (biaix) — R4 | |

Ara escriu el retorn — **les estrelles i el desig han de sortir de la taula**:
- ⭐ Una cosa ben feta: ______________________
- ⭐ Una altra cosa ben feta: ______________________
- 💡 Una millora (desig): ______________________

## Exit ticket (abans de marxar)

1. Una cosa que he après avui: ______________________
2. Una cosa que encara no tinc clara: ______________________
3. On ho faria servir al món real: ______________________

## Context real i ODS

L'IoT i la IA fan ciutats i entorns "intel·ligents", però plantegen reptes de dades. **ODS 11** (ciutats intel·ligents i sostenibles) i **ODS 13** (acció climàtica: telemetria ambiental). A més de l'ètica de dades que ja has reflexionat, com ajudaria el teu sistema el medi ambient? ______________________

---

## Quadern tècnic (SA8)
- **Què és la telemetria?** ____________________________________________
- **Per què les "bones dades" són clau per a la IA?** ___________________
- **Error trobat i solució:** ___________________________________________

### Ús d'assistents d'IA (honestedat) — només si n'has fet servir
> *La IA t'ha d'ajudar a APRENDRE, no a saltar-te l'aprenentatge. Declarar-ho no baixa nota; amagar-ho o no saber-ho explicar, sí. Abans de preguntar a la IA, aplica DEPURA.* (Vegeu `../00_IA_a_la_materia.md` §5.)
- **Eina i per a què:** ________________________________________________
- **Què li he demanat (literalment):** _________________________________
- **Què m'ha donat:** _________________________________________________
- **Què he canviat / entès jo** (sé explicar cada línia?): _____________
