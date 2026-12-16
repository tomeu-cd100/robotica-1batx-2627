# 08 · Seqüenciació temporal anual

**Base de càlcul:** 2 h/setmana · ≈ 35 setmanes lectives · ≈ **70 h**.
Distribució en **3 trimestres** i **9 situacions d'aprenentatge (SA)**.

## Visió general

| Trim. | Setmanes aprox. | SA | Títol | Hores |
|---|---|---|---|---|
| **1r** | s1-s12 | SA1 | Què és un robot? Sistemes embeguts i mètode de projecte | 6 |
| | | SA2 | Sortides digitals i PWM (*Pulse Width Modulation*): dona vida als actuadors | 6 |
| | | SA3 † | Entrades i sensors: el robot percep | 8 |
| **2n** | s13-s24 | SA4 * | Moviment: servos, motors i ponts H | 6 |
| | | SA5 | micro:bit i MicroPython: un altre paradigma | 6 |
| | | SA6 † | Sistemes de control: llaç obert/tancat i màquines d'estats | 8 |
| **3r** | s25-s35 | SA7 ‡ | Robòtica mòbil: cinemàtica i trajectòries | 6 |
| | | SA8 ‡ | IoT i IA: el robot connectat i intel·ligent | 4 |
| | | SA9 † | Repte final integrador (opció competició) | 10 |
| | | | **Subtotal SA** | **60 h** |
| | | | **Sessió de marge: Prova SA1 i posada al dia** (entre SA1 i SA2) | **2 h** |
| | | | **Prova SA2-SA3 i retorn** (en acabar la SA3) | **2 h** |
| | | | **Sessió 0 de muntatge del rover** (abans de la SA7) | **2 h** |
| | | | **Marge (diagnòstic, imprevistos)** | **~4 h** |
| | | | **Total** | **70 h** |

> **\*** **Curs 2026-27: la SA4 ja s'ha comprimit a 6 h (3 sessions)** perquè el T2 comença l'11-01-2027 (vegeu el [calendari real](#calendari-real-del-curs-2026-27)): el motor DC s'ajunta amb el servo a la S1 i la sessió de producte passa a ser la S3. *Abans:* SA amb **4a sessió de producte comprimible**: les **8 h (4 sessions)** eren el còmput de referència; la S4 és la sessió de producte, però si el calendari real ho exigeix el **repte de la S3 pot fer de producte** i la S4 s'allibera (vegeu el pla de contingència).
>
> **SA2** compta 6 h (3 sessions) des del 18-10-2026: la seva antiga S1 repetia el `Blink` de la SA1. El que tenia de nou (LED extern, llei d'Ohm, multímetre) passa a la S1 del semàfor, i la Prova SA1 té la seva pròpia **sessió de marge** (vegeu a sota).
>
> **‡** **Curs 2026-27: la SA7 passa a 6 h (3 sessions) i la SA8 a 4 h (2 sessions)** (decisió del docent). A la SA7, la trajectòria i l'evita-obstacles es fan a la mateixa sessió, una hora cadascuna, i es manté el seguidor de línia amb el repte de pista. A la SA8, la telemetria i l'auditoria IoT es fan a la mateixa sessió i la d'IA es manté sencera.
>
> **†** SA la **darrera sessió de la qual és, sencera, la prova pràctica trimestral** (T1 a SA3 i T2 a SA6: la S4; T3 a SA9: la S5): el producte es tanca a la sessió anterior i la darrera sessió és la prova **individual**. Cap activitat de sessió no competeix amb la prova (vegeu «Marge i integració de l'avaluació»).
>
> **SA5** compta 6 h (3 sessions); la comparativa C++↔Python de la antiga 4a sessió es fa dins el tancament de la S3 i com a **+ampliació**.

## Calendari real del curs 2026-27

> 📅 **Actualitzat el 7-12-2026.** Del 7-12-2026 fins a les vacances de Nadal no hi ha classe de Robòtica: **el T2 comença el dilluns 11-01-2027**. L'horari és **dilluns 1 h + dimarts 1 h**. Cada «sessió de 2 h» de les guies és una setmana: **la 1a hora és el dilluns i la 2a hora, el dimarts**. Al quadern tècnic imprès, el davant del full és el dilluns i el darrere, el dimarts.

### 2n trimestre: 10 setmanes (11-01 → 16-03-2027), sense marge

El T2 ha d'acabar abans de Setmana Santa (22-03-2027). Hi ha **10 setmanes** i el pla anterior en demanava 11, així que **la SA4 passa a 3 sessions** (decisió del docent del 7-12-2026).

| Setmana | Dilluns (1a hora) | Dimarts (2a hora) | Sessió | Pràctiques |
|---|---|---|---|---|
| 1 | 11-01 | 12-01 | SA4 · S1 | ① servo + pas 0 · ② motor DC i pont H · taller A-B |
| 2 | 18-01 | 19-01 | SA4 · S2 | ③ ultrasons → braç · taller C-D (enviar la ②) i començar E |
| 3 | 25-01 | 26-01 | SA4 · S3 | ④ **producte:** el braç amb potenciòmetres · defensa d'1' |
| 4 | 01-02 | 02-02 | SA5 · S1 | ① selector d'articulació (MicroPython) |
| 5 ◊ | 08-02 | 09-02 | SA5 · S2 | ② inclinació · ③ el braç obeeix ordres |
| 6 | 15-02 | 16-02 | SA5 · S3 | ④ **producte:** el comandament per ràdio · C++ ↔ Python |
| 7 | 22-02 | 23-02 | SA6 · S1 | ① homing (llaç obert/tancat) |
| 8 | 01-03 | 02-03 | SA6 · S2 | ② pinça amb histèresi |
| 9 | 08-03 | 09-03 | SA6 · S3 | ③ **producte:** màquina d'estats + defensa de 2-3' |
| 10 | 15-03 | 16-03 | SA6 · S4 | **Prova pràctica T2**: Part A el dilluns i Part B el dimarts (45-50' cadascuna) |

> ◊ El 8 i el 9 de febrer són els dies de Carnaval. Si el centre hi fa festa de lliure disposició, es perd la setmana sencera: cal comprovar-ho al calendari del centre.

> ⚠️ **No hi ha cap setmana de marge.** Si es perd una hora (festiu del centre, sortida, vaga), l'ordre de retallada és: ① a la SA5 es retallen **el repte ⭐ i la defensa** (n'hi ha prou amb el comandament funcionant i la taula C++ ↔ Python); ② si es perd una sessió sencera, la **defensa de la SA6 es fa el mateix dia que la prova** (5' abans de repartir-la) i la S3 de la SA6 es queda només amb el producte; ③ si encara no hi cap, la **prova T2 es fa en dues hores reals després de Setmana Santa: Part A el dimarts 30-03-2027 i Part B el dilluns 05-04-2027** (o el dimarts 06-04, si el centre fa festa el dia 5). El dilluns 29-03 és festiu. Es comunica a l'alumnat amb temps. Les proves T1/T2 **no es retallen mai**.

### 3r trimestre (orientatiu)

Del **dimarts 30-03-2027** al final de curs (al voltant del 22-06-2027) hi ha unes **12 setmanes**, abans de descomptar els festius locals i les sortides. Són 12 dilluns i 13 dimarts: **25 h brutes**. El trimestre en necessita **22 h (11 sessions)**:

| Sessions | Què s'hi fa | Hores |
|---|---|---|
| 1 | Sessió 0: muntatge del rover | 2 |
| 3 | SA7 (S1 moviment · S2 trajectòria + evita-obstacles · S3 seguidor de línia + repte de pista) | 6 |
| 2 | SA8 (S1 telemetria + auditoria IoT · S2 IA) | 4 |
| 5 | SA9 (S1-S4 projecte · S5 prova T3) | 10 |

Queden unes **3 h de marge**, abans de descomptar festius. Cal fixar-ne les dates **abans de Setmana Santa**.

## Marge i integració de l'avaluació

Per garantir la **viabilitat real** del curs (2 h/setmana ≈ 70 h), s'apliquen dos criteris:

1. **Flexibilitat de ritme (marge ~4 h sobre el paper; curs 2026-27: cap al T2 i unes 3 h al T3, vegeu el calendari real):** la SA2, la SA4 i la SA5 queden en 3 sessions, i la Prova SA1 i la Prova SA2-SA3 tenen sessió pròpia, fora de les SA. Així hi ha marge per al **diagnòstic inicial** (SA1), festius i imprevistos sense alterar el còmput de referència.
2. **Proves pràctiques amb sessió pròpia dins de la SA (T1 i T2):** les proves (`Avaluació/Prova_practica_T1/T2/T3`) ocupen **una sessió sencera**, comptada **dins de les hores** de la SA de tancament del trimestre (8 h a SA3 i SA6, 10 h a SA9) — no s'hi barreja cap altra activitat:
   - **T1** → la **S4 de SA3 és, sencera, la prova** (individual). El producte de la SA3 (el tamagotchi) es tanca a la **S3** (el repte de la S3 és el producte).
   - **T2** → la **S4 de SA6 és, sencera, la prova** (individual). El producte es tanca a la **S3** i el **control proporcional passa a +ampliació** (ja ho era: el nucli avaluable és la histèresi). A la prova hi entra només com a **ampliació de nivell excel·lent (2 punts)**, i s'avisa l'alumnat. Amb l'horari de dilluns i dimarts, la prova té dues parts d'una hora: **Part A el dilluns, Part B el dimarts**.
   - **T3** → la **S5 de SA9 és, sencera, la prova** (individual, **per estacions rotatives**: la part de micro:bit es fa a la taula i la part de robot per torns a les pistes disponibles). El projecte es tanca a la **S4** (dossier + defensa oral; amb més de 6 equips, defenses esglaonades des de la S3, ja previstes a la guia). La prova és **independent del projecte**: avalua destreses individuals de SA7-SA8 i puntua només a la dimensió «Proves pràctiques» (20 %); el projecte puntua a «Projectes i productes» — cap evidència no compta dues vegades.

### Sessió de marge: Prova SA1 i posada al dia

Entre la SA1 i la SA2 hi ha una sessió de 2 h que **no pertany a cap SA**:

- **Primers 50': [Prova SA1](../Avaluació/Prova_SA1.md)** (individual, en paper, sense apunts, models A/B alternats per taules; correcció a [`Prova_SA1_solucionari.md`](../Avaluació/Prova_SA1_solucionari.md)).
- **Resta de la sessió: posada al dia de la SA1.** Qui la té pendent acaba la fitxa-pòster i la tasca de Classroom de la SA1. Qui ho té tot, recull i revisa el kit de la SA2 (LED, resistències de 220 Ω, mòdul RGB, piezo) perquè la S1 del semàfor comenci muntant.
- Si un imprevist es menja una sessió del 1r trimestre, la posada al dia és el primer que es retalla: la prova es fa igualment, i després s'enllaça directament amb la S1 de la SA2.

### Prova SA2-SA3 (en acabar la SA3)

**[Prova SA2-SA3](../Avaluació/Prova_SA2_SA3.md)** (individual, en paper, models A/B): es fa **en acabar la SA3** i ocupa **dues hores de classe** (un dilluns i un dimarts), fora de les hores de la SA: 60' de prova i la resta per al retorn amb la [correcció comentada](../Avaluació/Prova_SA2_SA3_correccio_comentada.md) i el pla de millora. La data la comunica el docent.

Dins de la dimensió «Proves pràctiques» (20 %) del 1r trimestre: **Prova SA1 20 % · Prova SA2-SA3 30 % · T1 50 %**.

> Vegeu la ponderació a `06_Avaluacio_criteris_qualificacio.md` (dimensió "Proves pràctiques", 20 %). **Per què així:** una prova individual de ~100' i una sessió de producte amb defensa **no caben en la mateixa sessió de 2 h**; fer-ho explícit evita descobrir-ho al desembre. El cost (1 sessió per trimestre) ja està comptat dins les hores de la SA.

## Pla de contingència temporal («curs mínim viable»)

El marge real és **més petit que les pèrdues habituals** d'un curs (festius que cauen en dia de classe, sortides, vagues, avaries): cal preveure **on es retalla** abans que passi, no improvisar-ho al març. Ordre oficial de retallada, **sense trencar la progressió**:

1. **No es retallen mai** SA1–SA3 (fonaments d'E/S: tot el curs s'hi recolza) ni SA9 (síntesi i pes avaluatiu del 3r trimestre).
2. **Primera retallada:** comprimir la **sessió de producte** de SA2 (S3) i/o SA4 (S4; **curs 2026-27: ja aplicada**, la SA4 té 3 sessions): el **repte de la sessió anterior fa de producte** (s'avalua amb les mateixes rúbriques) i la sessió de producte s'allibera — fins a 2 sessions recuperades. *Atenció:* les S4 de SA3 i SA6 **no es retallen** (són les proves T1/T2); si el calendari les desplaça, la prova es fa a la darrera sessió efectiva de la SA.
3. **Segona retallada (curs 2026-27: ja aplicada):** **SA8 de 6 h a 4 h** (fusionar S1+S2: telemetria + disseny IoT en una sessió; la sessió d'IA es manté — és el nucli del saber "IA aplicada al control").
4. **Tercera retallada (curs 2026-27: ja aplicada):** SA7 de 8 h a 6 h (fusionar la trajectòria i l'evita-obstacles en una sessió; el **seguidor de línia es manté**, perquè és el producte).
5. **Es mantenen sempre:** una **prova pràctica per trimestre** (amb la seva sessió, comptada dins la SA) i els **mini-checks individuals** (10', són el radar de l'avaluació).

**Senyal d'alerta per decidir a temps:** si en acabar el **1r trimestre no s'ha tancat la SA3**, activa la retallada 2 ja al gener (no esperis al maig); si la **prova T2 no s'ha pogut fer abans de Setmana Santa**, aplica el pla B del calendari real (dues hores del marge del T3).

## Fil conductor de robots i ús del marge

El curs aplica el **fil conductor de tres robots** (un robot real cada
trimestre, construït amb la talladora làser i la impressora 3D de l'aula;
el codi, el producte, l'avaluació i el robot físic són **individuals**: un robot per
alumne/a): vegeu
[`../Classes/00_General/00_Fil_conductor_robots.md`](../Classes/00_General/00_Fil_conductor_robots.md).
Cada sessió de fabricació del fil conductor **consumeix per endavant** una de
les retallades del pla de contingència anterior; cal deixar-ho explícit aquí
perquè no es descobreixi al març.

| Trimestre | Sessió de fabricació | Retallada del pla de contingència que s'hi gasta |
|---|---|---|
| 1r | S3 de SA2 | Primera retallada (S3 de SA2 comprimible: el repte de la S2 fa de producte) |
| 2n | **El braç MeArm com a fil conductor** de totes les pràctiques de SA4-SA6, amb **torns de taller** de 20-45' (des del 28-10-2026) | **Cap.** El temps surt d'escurçar el motor DC i de retirar les pràctiques alienes al braç (barrera, termòstat, llum de nit, dau…); la S4 de SA4 torna a ser sessió de producte i queda com a **marge real comprimible (~2 h)** (curs 2026-27: ja gastat, la SA4 té 3 sessions). *Contingència:* si el tall no és a punt a la s13, fabricació concentrada a la S4 de SA4 (gasta la primera retallada, com abans). |
| 3r | Sessió 0 del trimestre | Segona retallada (SA8 de 6 h a 4 h; les 2 h alliberades es traslladen a l'inici del T3, abans de començar SA7) |

> ⚠️ Amb el fil conductor en marxa, la **primera i la segona retallada** del
> pla de contingència queden **assignades per endavant** a la fabricació dels
> robots, no disponibles com a marge davant d'imprevistos: el marge efectiu
> real és **≈ 0 h** fins al març. La **tercera retallada** (SA7 de 8 h a 6 h)
> també està aplicada el curs 2026-27, i deixa unes 3 h de marge al T3.
>
> 🔧 **Actualització 24-10-2026 (torns de taller al T2):** el braç ja no es
> fabrica en una sessió; es munta articulació a articulació en **torns de
> taller** al llarg de SA4-SA6 (detall al
> [dossier del braç](../Classes/00_General/00_Projecte_T2_Brac.md#el-braç-es-construeix-al-llarg-de-tot-el-trimestre)).
> El marge d'~2 h que això alliberava a la S4 de SA4 es va gastar el
> 7-12-2026, quan la SA4 va passar a 3 sessions.
>
> 🦾 **Actualització 28-10-2026 (el braç, fil conductor del T2):** totes les
> pràctiques, reptes i la prova T2 de SA4-SA6 es fan **sobre el braç MeArm**
> (4 servos). El motor DC queda com a pràctica curta i les pràctiques que no
> eren del braç s'han reconvertit o retirat, i aquest temps passa als torns de
> taller (20-45'). Des del 7-12-2026 la SA4 té 6 h (3 sessions) i aquell marge
> ja està gastat. Detall al
> [dossier del braç](../Classes/00_General/00_Projecte_T2_Brac.md#el-braç-es-construeix-al-llarg-de-tot-el-trimestre)
> i al disseny `docs/superpowers/specs/2026-10-28-brac-MeArm-fil-conductor-T2-design.md`.
>
> 📐 **El 3r trimestre, a mida (curs 2026-27):** sessió 0 (2) + SA7 (6) +
> SA8 (4) + SA9 (10) = **22 h**, amb unes 3 h de marge abans de descomptar
> festius. El T3 és el trimestre amb més pèrdues previsibles (ponts de
> maig-juny, sortides, exàmens finals). Si encara falta temps, ordre de
> sacrifici: ① el «+ repte» de cada sessió de SA7 · ② reduir l'abast del
> projecte de SA9 a la **versió nucli**, mai les seves sessions.
>
> **Senyal d'alerta:** si en acabar el 1r trimestre no s'ha tancat la SA3 (el
> mateix senyal que activa la retallada 2 més amunt), el tamagotchi es
> reparteix a l'alumnat amb les carcasses **fetes pel docent**, en lloc d'esperar una
> sessió de fabricació addicional.

## Fil conductor i progressió

```
Trimestre 1 — FONAMENTS
  SA1 ─ Context, mètode, entorns, seguretat, diagnòstic inicial
  SA2 ─ Programació C/C++ + sortides (LED, PWM, so)
  SA3 ─ Programació C/C++ + entrades (polsadors, sensors analògics)
        ▼ (l'alumnat ja controla E/S amb Arduino)
Trimestre 2 — CONTROL I SENSORS
  SA4 ─ Actuadors de moviment (servos, motors DC, pont H)
  SA5 ─ micro:bit + MicroPython (nou paradigma, ràdio, sensors)
  SA6 ─ Sistemes de control (llaç obert/tancat, màquines d'estats)
        ▼ (l'alumnat controla moviment i realimentació)
Trimestre 3 — ROBÒTICA I INTEGRACIÓ
  SA7 ─ Robòtica mòbil (rover propi; 3dBot de reserva): seguir línia / evitar obstacles
  SA8 ─ IoT/IA: telemetria, dades, introducció a la IA
  SA9 ─ Repte final: projecte autònom + documentació + defensa
```

## Criteris de seqüenciació

1. **Maquinari concret → abstracció:** del component (SA2) al sistema autònom (SA9).
2. **Un llenguatge consolidat abans del segon:** C/C++ (SA2-SA4) abans de Python (SA5), i transferència posterior.
3. **Cada SA reutilitza i amplia l'anterior** (avaluació contínua i espiral).
4. **El projecte final (SA9) integra** electrònica + programació + control + robòtica + documentació.

## Connexions interdisciplinàries

- **Matemàtiques I:** funcions, proporcionalitat (mapatge de senyals), geometria (trajectòries), lògica.
- **Física:** electricitat, mecànica del moviment, sensors.
- **Tecnologia i Enginyeria I:** comparteix sabers; possibilitat de coordinació de projectes.
- **Treball de Recerca:** la SA9 pot llavorar un futur TR.

## Flexibilitat

- Si la matèria acaba sent de **3 h/setmana**, cada SA incorpora les activitats *"+ ampliació"*.
- Si es prioritza **Python-primer**, s'intercanvien SA5↔SA2/SA3 (cal adaptar el maquinari de les primeres setmanes a micro:bit).
