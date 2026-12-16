# SA6 · Fitxa ampliada (aprofundiment) — Sistemes de control

> 📄 **Versió ampliada**: conté totes les activitats, rutines (revisió creuada, exit ticket, ODS…) i ampliacions. La fitxa que fa **tot l'alumnat** és la base: **[SA6_fitxa_alumnat.md](SA6_fitxa_alumnat.md)**.

> 🧑‍🎓 **Quan toca obrir-la?** És **opcional**: quan portis la **fitxa base al dia** i vulguis més (ampliacions, revisió creuada, pensament computacional). Algunes rutines (revisió creuada, exit ticket) les activarà el **docent** a l'aula quan toqui.

> 🗺️ **Quan s'usa cada apartat:** les **Activitats 1–3** segueixen les mateixes sessions que la fitxa base i la **4 (control proporcional)** és ampliació opcional (aquí amb més detall) · **Si t'encalles** i **Pensament computacional**: durant el treball · **Vols més?**: amb el nucli al dia · **Exit ticket**: els últims 2' de cada sessió · **Diana**, **Revisió creuada** i **Quadern tècnic**: en tancar la SA (abans de la prova T2 de la S4) · **Context real i ODS**: quan el docent l'activi.

**Nom:** ______________________  **Data:** __________

> Faràs que el **teu braç MeArm es controli sol**. Treballaràs llaç obert/tancat (homing), histèresi (la pinça automàtica), la màquina d'estats del braç i el moviment proporcional.

---

## Activitat 1 · Llaç obert vs llaç tancat (S1)
0. **PREDIU** (abans d'executar): mirant `01_llac_obert_vs_tancat.ino`, en quin dels dos modes la base trobarà el final de carrera encara que l'hagis muntat en un altre lloc? ____________________
1. Carrega `01_llac_obert_vs_tancat.ino`, prova els dos modes i **comprova** la predicció.
2. Completa el **diagrama de blocs** del llaç tancat:

```
[ Consigna ] → ( error ) → [ CONTROLADOR ] → [ ACTUADOR ] → [ PROCÉS ] → sortida
                  ↑________________ [ SENSOR ] ___________________|
```
3. Diferència principal entre llaç obert i tancat: ________________________
4. **Repte:** 3 exemples reals de cada tipus (almenys un de cada, d'un robot).

| Llaç obert | Llaç tancat |
|---|---|
| | |
| | |
| | |

## Activitat 2 · Pinça automàtica amb histèresi (S2)
1. Carrega `02_pinca_histeresi.ino`. Quins són els dos llindars?  Es tanca a ____ cm · S'obre a ____ cm
2. Què passaria **sense** histèresi (un sol llindar)? ____________________
3. **Repte:** modifica la finestra d'histèresi i descriu l'efecte: ______________

## Activitat 3 · La màquina d'estats del braç (S3)
1. Carrega `03_maquina_estats.ino`. Enumera els estats del braç: ____________________
2. Dibuixa el **diagrama d'estats** (estats i transicions):

```

```
3. **Repte:** afegeix un estat nou al braç (p. ex. CASA, que el porta a la posició de repòs a poc a poc). Quin? ____________

### 📐 La recepta: d'`if-else` infinits a màquina d'estats

Quan un programa ha de «recordar en quin punt està», la temptació és apilar `if-else` amb variables booleanes… i al tercer estat ja ningú no sap què passa:

```cpp
// AIXI NO: al tercer estat ja no se sap que passa
bool enMarxa = false;
bool acabat = false;
bool pausat = false;
if (enMarxa && !acabat && !pausat) { ... }
else if (!enMarxa && acabat) { ... }
else if (pausat && enMarxa) { ... }   // aquesta combinacio... pot passar?
```

La màquina d'estats ho substitueix per **una sola variable** que només pot valer un dels estats del teu **diagrama**. Plantilla (la mateixa que fa servir tot el codi de la SA6):

```cpp
// 1) Un estat per cada "casella" del teu diagrama (ni un mes)
enum Estat { ESPERA, FEINA, FET };
Estat estat = ESPERA;            // estat inicial

unsigned long tEstat = 0;        // quan hem entrat a l'estat actual

// 2) TOTS els canvis d'estat passen per aqui (i el cronometre es reinicia)
void canviaEstat(Estat nou) {
  estat = nou;
  tEstat = millis();
}

void loop() {
  // 3) Un unic switch: cada case = QUE FA l'estat + QUAN EN SURT
  switch (estat) {

    case ESPERA:
      // que fa: sortides de l'estat (LEDs, motor...)
      // quan en surt: una condicio observable (boto, sensor, temps)
      if (condicio) canviaEstat(FEINA);
      break;

    case FEINA:
      // transicio per temps SENSE delay(): el loop mai no es bloqueja
      if (millis() - tEstat > 3000) canviaEstat(FET);
      break;

    case FET:
      // ...i sempre alguna sortida cap a un altre estat!
      break;
  }
}
```

**Les 3 regles del patró** (si les segueixes, no et perds mai):
1. **Un `enum`, una variable**: l'estat és **un** i només un — mai booleans que es poden contradir.
2. **Cada `case` respon dues preguntes**: *què fa* el sistema en aquest estat i *quan i cap a on en surt*. Un estat sense sortida = sistema penjat (targeta de rescat T6.2).
3. **Cap `delay()` llarg**: les esperes es fan comparant `millis() - tEstat`, perquè el `loop()` ha de continuar llegint sensors i polsadors mentre «espera».

> ✏️ El `switch` és la **transcripció literal** del teu diagrama d'estats (activitat 3.2): cada casella un `case`, cada fletxa un `canviaEstat()`. Si al codi hi ha un `case` que no és al dibuix (o al revés), un dels dos menteix.

## Activitat 4 · Control proporcional (ampliació)
1. Carrega `04_control_proporcional.ino`. Què és l'**error**? ____________________
2. Com afecta la constant `K` al moviment de la base? ___________________________
3. **Repte:** compara el salt (`K = 1`) amb el moviment proporcional al Serial Plotter. Quin deixaria caure menys l'objecte? ______
4. **+ Repte:** aplica-ho a les **quatre** articulacions alhora. Arriben totes alhora? _________________________

**Autoavaluació** (situa't; la nota és 0-10):
| Criteri | Nivell |
|---|---|
| El codi de control funciona i està comentat (R1) | ☐ Insuficient ☐ Suficient/Bé ☐ Notable ☐ Excel·lent |
| El sistema de control és correcte i l'explico bé (R3) | ☐ Insuficient ☐ Suficient/Bé ☐ Notable ☐ Excel·lent |
| El diagrama de blocs i l'anàlisi són clars (R4) | ☐ Insuficient ☐ Suficient/Bé ☐ Notable ☐ Excel·lent |

---

## Treballes sol/a… però no aïllat/da

El muntatge, el codi i la defensa del sistema de control són **teus**. Això no vol dir treballar en silenci:

- apunta al quadern **qui t'ha ajudat i a qui has ajudat** (i com);
- abans de tancar el producte, fes la **revisió creuada de codi** de més avall.

> Si el professor t'ajunta puntualment amb algú (material que falla, un repte massa gros), repartiu-vos només dos papers: **qui escriu** i **qui verifica**, i intercanvieu-los a mitja sessió. Cadascú documenta el seu al quadern i defensa el seu producte.

---

## Si t'encalles

1. **Pista 1:** dibuixa el **diagrama de blocs** (consigna → error → controlador → actuador → procés → sensor) i situa on falla.
2. **Pista 2:** mira el **Serial Plotter**: la sortida segueix la consigna o oscil·la?
3. **Pista 3:** aplica la **rutina DEPURA** i demana ajuda **explicant què ja has provat**.

> **DEPURA:** **D**escriu · **E**xamina (Serial Plotter) · **P**rova una hipòtesi cada cop · **U**bica · **R**epara · **A**punta-ho.

## Vols més?

- **Reptes ⭐:** [`Reptes/Reptes_SA6.md`](../../Reptes/Reptes_SA6.md) (pinça amb LED d'estat, homing + seqüència segura, proporcional a les 4 articulacions).
- **Simulació interactiva (Wokwi):** la histèresi sense el braç, a [`SA6_esquemes_connexions.md`](SA6_esquemes_connexions.md).

---

## Pensament computacional d'aquesta SA

Treballes la **MÀQUINA D'ESTATS** (organitzar comportaments en estats i transicions) i el **BUCLE DE CONTROL** (mesurar → comparar → corregir). Quins estats té el teu sistema? ______________________

## Diana d'autoavaluació

Situa't (0-10):

| Criteri | Insuficient | Suficient/Bé | Notable | Excel·lent |
|---|---|---|---|---|
| Distingeixo llaç obert i llaç tancat | ☐ | ☐ | ☐ | ☐ |
| Implemento histèresi i una màquina d'estats | ☐ | ☐ | ☐ | ☐ |
| Explico el diagrama de blocs del meu control | ☐ | ☐ | ☐ | ☐ |

## Revisió creuada de codi

Llegeix el sistema de control d'un company (i ell/a llegirà el teu). **Primer mira'l amb criteris de les rúbriques R1 i R3** (marca ✓ o ✗):

| Criteri | ✓/✗ |
|---|---|
| Sap dir quina és la **consigna** i on es llegeix el **sensor** (llaç tancat) — R3 | |
| La **histèresi** evita el "clic-clic" (els dos llindars es veuen al codi) — R1 | |
| El **diagrama d'estats** coincideix amb el que fa el sistema de debò — R3 | |

Ara escriu-li el retorn — **ha de sortir de la taula**:
- Codi revisat de: ______________________
- 💡 Una millora concreta: ______________________
- ❓ Un dubte (què no has entès o li preguntaries): ______________________

## Exit ticket (abans de marxar)

1. Una cosa que he après avui: ______________________
2. Una cosa que encara no tinc clara: ______________________
3. On ho faria servir al món real: ______________________

## Context real i ODS

El control automàtic regula climatització, indústria i energia. **ODS 7** (energia: un bon control estalvia) i **ODS 11** (ciutats i edificis sostenibles). On milloraria l'eficiència un control en llaç tancat? ______________________

---

## Quadern tècnic (SA6)
- **Què és la realimentació en un sistema de control?** __________________
- **Per què serveix la histèresi?** _____________________________________
- **Avantatge d'una màquina d'estats:** _________________________________
- **Error trobat i solució:** ___________________________________________
