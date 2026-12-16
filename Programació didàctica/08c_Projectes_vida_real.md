# 08c · Projectes de la vida real (model mixt: producte per SA + gran integrador)

**Enfocament pedagògic (ja desplegat als reptes de SA1–SA8).** Cada SA es planteja com un **producte real autònom** que l'alumnat pot reconèixer en el món que l'envolta (un braç robòtic, un cotxe teledirigit, una barrera de pàrquing…), mantenint la progressió tècnica actual i culminant amb **SA9 com a gran projecte integrador**. Vegeu l'estat d'implementació al final del document.

> **Model triat:** *mixt*. Cada SA acaba amb un **producte físic petit però complet** (no un exercici aïllat), i SA9 demana sintetitzar-ho tot. No s'imposa un únic artefacte de trimestre: cada SA és vàlida per si mateixa, però la seqüència està pensada perquè els subsistemes encaixin si un equip vol acumular-los cap al projecte final.

---

## Per què aquest canvi

Els reptes actuals (`Reptes/`) **ja tenen context realista** (far costaner, semàfor, sensor d'aparcament, braç dispensador, robot repartidor…), però es viuen com a **exercicis tancats**. Aquesta proposta:

- Dona a cada SA un **marc de producte** (qui l'usaria, quin problema resol, quin és el lliurable funcional).
- **Reaprofita** els reptes A/B/C existents com a variants del mateix producte.
- Fa **explícita la connexió** entre el producte de cada SA i el projecte final de SA9.
- **No altera** hores, rúbriques ni seqüència tècnica: és una capa de sentit, no una reestructuració.

---

## Mapa de productes per trimestre

### 1r TRIMESTRE — Arduino: del senyal a la percepció
Productes sense moviment mecànic (es reserva per al 2n trimestre). **Fil:** *un dispositiu que informa i percep.*

| SA | Producte real de la SA | Reptes que s'hi reaprofiten | Qui ho usa / problema real |
|----|------------------------|------------------------------|-----------------------------|
| **SA1** | **Balisa de senyalització** (far, llum de bici o emissor Morse) | Far costaner · Llum de bici · Morse | Senyalització marítima, seguretat viària, comunicació d'emergència |
| **SA2** | **Panell de senyalització programable** (semàfor + indicador) | Semàfor · Llum d'ambient · Indicador de nivell | Regulació de trànsit, indicadors industrials de nivell |
| **SA3** | **El tamagotchi**: mascota electrònica amb sensors i pantalla OLED (o llum automàtica) | Llum nocturna · Sensor d'aparcament · Instrument interactiu | Estalvi energètic, ajuda a l'aparcament, domòtica |

> **Producte estrella opcional del trimestre:** *peatge/barrera intel·ligent (sense moviment)* — el panell de SA2 mostra l'estat i el sensor de SA3 detecta el vehicle. El motor que obre la barrera arriba a SA4.

---

### 2n TRIMESTRE — Moviment i control: el **braç robòtic**
**Fil:** *una màquina que es mou amb precisió i decideix sola.* Producte estrella del trimestre: un **braç robòtic** controlable i intel·ligent.

| SA | Producte real de la SA | Reptes que s'hi reaprofiten | Qui ho usa / problema real |
|----|------------------------|------------------------------|-----------------------------|
| **SA4** | **El braç MeArm amb potenciòmetres** (muntat, cablejat, amb angles límit) | Botó de casa · Braç dispensador · Registre i replay | Robòtica industrial, *pick and place*, accessibilitat |
| **SA5** | **Comandament micro:bit del braç** (inclinació + ràdio + pont) | Selector per ràdio · Comandament fi · Comandament complet amb gravació | Grues, telemanipulació, cirurgia a distància |
| **SA6** | **Control intel·ligent del braç** (homing, histèresi, màquina d'estats + proporcional) | Pinça amb LED d'estat · Homing i seqüència segura · Proporcional a 4 articulacions | Robòtica de precisió, seguretat industrial, cobots |

> **Integració del trimestre (des del 28-10-2026):** el braç MeArm és el **fil conductor de totes les pràctiques** de SA4-SA6: es munta a la SA4, es teledirigeix amb la micro:bit a la SA5 i es controla sol (homing, pinça automàtica, màquina d'estats) a la SA6. La barrera, el ventilador, el termòstat i les apps micro:bit soltes s'han retirat.

> ⚙️ **Nota tècnica — comandament del braç (important).** El micro:bit **no pot moure directament un servo connectat a l'Arduino**: cal un **pont de comunicació**. Dues vies:
> - **Via recomanada (100% Arduino):** el braç es controla amb un **potenciòmetre o joystick connectat al mateix Arduino** (SA3 + SA4). Senzill, sense pont, i suficient per a l'objectiu d'aprenentatge. El micro:bit (SA5) es treballa com a **producte propi independent** (comptapassos, joc/ràdio) sense haver-lo d'acoblar al braç.
> - **Via avançada (micro:bit → Arduino):** un micro:bit **emissor** envia per **ràdio** a un segon micro:bit **receptor** connectat a l'Arduino per **sèrie/pins**; l'Arduino interpreta el missatge i mou el servo. És un repte d'ampliació d'equips ràpids; **requereix maquinari extra** (2n micro:bit + cablejat) **no previst al pressupost base**.
>
> Conclusió: la **continuïtat SA4↔SA5↔SA6 és pedagògica** (mateixa família de productes), no obliga a acoblar físicament les tres plataformes. L'acoblament real és **opcional i avançat**.
>
> 🔄 **Actualització 24-10-2026:** amb el fil conductor de robots, la **via avançada és ara el pla per defecte** del braç. El maquinari ja hi és (hi ha 2 micro:bit per alumne/a), i el braç es queda tot el trimestre amb l'Arduino: una micro:bit **pont** reenvia per cable (P1 → D0) les ordres del comandament. Així la màquina d'estats de la SA6 es programa en el mateix C++ que s'ensenya. La via 100% Arduino (potenciòmetres per cable) queda com a **contingència** si el pont falla. Detall i cablatge al [dossier del braç](../Classes/00_General/00_Projecte_T2_Brac.md).

---

### 3r TRIMESTRE — Robot autònom i connectat: el **cotxe que es torna intel·ligent**
**Fil:** *un vehicle que es condueix sol i es connecta.* Producte estrella: un **cotxe/robot mòbil** que evoluciona de teledirigit a autònom, i SA9 com a síntesi lliure.

| SA | Producte real de la SA | Reptes que s'hi reaprofiten | Qui ho usa / problema real |
|----|------------------------|------------------------------|-----------------------------|
| **SA7** | **Robot mòbil autònom** (evita obstacles o segueix línia) | Explorador · Seguidor de línia · Repartidor | Vehicle autònom, logística, AGV de magatzem |
| **SA8** | **Robot connectat (IoT) i amb IA** (telemetria + gestos) | Estació meteo · Sistema d'alerta · Control per gestos | Cotxe connectat, ciutat intel·ligent, assistència |
| **SA9** | **Projecte final lliure** (cada alumne/a proposa el seu robot) | — (lliure, ja existeix) | El que cadascú vulgui resoldre |

> **Integració del trimestre:** el **cotxe de SA7** rep **telecomandament i telemetria de SA8** (ràdio/WiFi) i pot **reaccionar a gestos**. SA9 permet combinar-ho tot o triar un repte propi (opció competició WRO/RoboCup/FTC o Treball de Recerca).

---

## SA9 com a gran integrador

SA9 ja és un projecte obert; aquesta proposta només hi afegeix un **catàleg de productes de referència** perquè l'alumnat sàpiga què pot reaprofitar:

- **Braç robòtic classificador** (SA4 + SA6 + visió/sensor de SA3 + IA de gestos de SA8).
- **Cotxe autònom de repartiment** (SA7 + SA8 + senyalització de SA2).
- **Estació domòtica completa** (SA3 sensors + SA6 control + SA8 IoT).
- **Proposta lliure** de cada alumne/a (manté l'esperit obert actual).

---

## Llavors de Treball de Recerca (per presentar al T2)

L'alumnat de 1r de Batxillerat **tria el TR durant aquest curs**: la matèria és una pedrera natural de temes experimentals i mesurables. Cada SA deixa 1-2 **preguntes investigables** obertes; el docent les presenta breument **al segon trimestre** (quan comença la tria) i les té a mà quan un alumne/a busca tema.

**Format mínim d'un TR experimental:** pregunta concreta → hipòtesi → experiment amb variables controlades i **mesures repetides** → anàlisi → conclusions. Tot el que hi ha sota compleix aquest format amb material del centre.

| SA d'origen | Pregunta investigable (exemples) |
|---|---|
| SA2 | Eficiència lumínica: quina relació real hi ha entre el *duty cycle* del PWM i la lluminositat percebuda/mesurada d'un LED? (mesura amb LDR calibrada) |
| SA3 | Quin sensor de distància és més fiable (ultrasons vs IR) segons material, angle i llum ambient? Estudi comparatiu amb estadística bàsica |
| SA4 | Corba real d'un servo econòmic: velocitat i precisió d'angle sota càrregues diferents |
| SA5 | Comparativa de consum energètic del mateix programa en C++ (Arduino) i MicroPython (micro:bit): quant «costa» la comoditat d'un llenguatge interpretat? |
| SA6 | Histèresi òptima d'un termòstat domèstic: quin parell de llindars minimitza commutacions sense sacrificar confort? (simulació + prototip) |
| SA7 | Efecte de la superfície i del nivell de bateria en la precisió d'odometria per temps d'un robot diferencial |
| SA8 | Biaix d'un classificador entrenat amb Teachable Machine: com canvia l'encert segons qui (o què) apareix als exemples d'entrenament? |
| SA9 | Estudi d'usabilitat del propi producte final amb usuaris reals (metodologia d'observació + iteració documentada) |

> Connexió amb `05_Atencio_a_la_diversitat.md` §5.4 (via d'aprofundiment per a alumnat d'altes capacitats o molt motivat) i amb les competicions (WRO, RoboCup Junior) com a marc alternatiu de TR.

---

## Estat d'implementació sobre el material actual

Aquest marc **ja està aplicat** al material (no és una proposta pendent):

| Element | Estat |
|---------|-------|
| Reptes (`Reptes/`) | ✅ **Fet a totes les SA1–SA8**: cada repte porta l'encapçalament "Producte real / Client / Lliurable / Món real". El codi i les ampliacions no s'han tocat. |
| `Reptes/README.md` | ✅ Inclou el fil de productes per trimestre i remet a aquest document. |
| Seqüenciació (`08`) | ✅ Sense canvis d'hores ni de rúbriques: aquest document n'és el complement (capa de sentit). |
| Fitxes d'alumnat | ◻️ Opcional i no fet: es podria afegir una línia de context "Aquest producte serveix per a…". Sense canvis tècnics. |
| Guies docents | ◻️ Opcional i no fet: es podria afegir una nota d'integració de trimestre (com encadenar productes). |
| Material físic | Per al braç de SA4 calen **4 servos i l'estructura del MeArm** per alumne/a (vegeu `09c_Inventari_kits_disponibles.md`); per al cotxe, el rover propi de la SA7 (la Imagina 3dBot queda de reserva). |

---

## Decisions que resten obertes

1. **Material del braç (SA4):** quants servos per alumne/a i si es comparteix una estructura impresa en 3D comuna.
2. **Avaluació:** afegir o no un criteri de "producte funcional" a les rúbriques, o mantenir R1-R5 tal com estan.
3. **Fitxes i guies docents:** decidir si s'incorpora la línia de context i la nota d'integració de trimestre (millores opcionals, vegeu taula anterior).

> **On som:** el reframing de productes està desplegat als reptes de totes les SA. El que queda és **decisió de centre** (material del braç) i **opcional** (context a fitxes/guies, criteri de rúbrica).
