# SA3 · Checklist docent — Entrades i sensors: el robot percep

**8 h (4 sessions; la S4 és, sencera, la prova pràctica T1 — el producte es tanca a la S3) · Arduino UNO + Keyestudio · Criteris CA1.1, CA2.1, CA2.2 · Rúbriques R1 (codi), R2 (circuit), R4 (quadern)**

> Eina d'acció d'una cara. Condensa la [`SA3_guia_docent.md`](SA3_guia_docent.md). Marca `[x]` a mesura que ho tinguis fet.
 **Quan s'usa:** imprimeix-lo en **preparar la SA** (§1) i tingues-lo **a taula a cada sessió** (§2–§4).

## 🧰 1. Logística prèvia (preparar abans de començar la SA)
- [ ] Material per alumne/a: Arduino UNO + USB, protoboard, cables
- [ ] Sensors: polsador, potenciòmetre, LDR + 10 kΩ, NTC + 10 kΩ, LED, piezo · **tamagotchi:** OLED KS0271 (SSD1306 0,96" I²C) + 3 polsadors per alumne/a
- [ ] **Multímetres** per al racó de mesura del divisor de tensió
- [ ] Sketches provats: `01_polsador_debounce` · `02_potenciometre_ldr` · `03_pantalla_oled` · `05_mascota` (esquelet del tamagotchi)
- [ ] **Llibreries Adafruit SSD1306 i Adafruit GFX** instal·lades als PC amb Arduino IDE (ni la ③ ni el tamagotchi compilen sense); als Chromebooks el Web Editor ja les té · **carcasses** del tamagotchi fetes (làser o 3D, S3 de la SA2)
- [ ] **Preparar la prova pràctica T1** ([`Avaluació/Prova_practica_T1.md`](../../Avaluació/Prova_practica_T1.md)) — ocupa la S4 sencera (individual; material per a cada alumne/a)
- [ ] Compartir rúbriques **R1 i R2** amb l'alumnat *abans* del producte

## ⏱️ 2. Moments (punts de control per sessió)

**Sessió 1 — Entrades digitals i monitor sèrie**
- [ ] Referent (1') Marie Van Brittan Brown · `01_polsador_debounce` (`INPUT_PULLUP`, *debounce*, Serial Monitor)
- [ ] Muntatge polsador pin 2 · comptar premudes al monitor
- ⚠️ *Clau:* amb `INPUT_PULLUP` → HIGH en repòs, LOW en prémer (lògica invertida)

**Sessió 2 — Entrades analògiques**
- [ ] `02_potenciometre_ldr` (`analogRead` 0–1023, `map()`, divisor de tensió LDR)
- [ ] **Racó de mesura:** comparar V mesurada amb `lectura/1023·5V`; tapar LDR i veure baixar les dues
- [ ] **Deures per a la S3:** nom i caràcter del tamagotchi (fitxa de personalitat)
- ⚠️ *Error:* divisor mal connectat (lectures 0 o 1023)

**Sessió 3 — Pantalla OLED + PRODUCTE: el tamagotchi**
- [ ] **Mini-check individual** a l'inici (10', no qualifica): `if/else` sobre lectura analògica (substitueix la graella d'activació)
- [ ] `03_pantalla_oled` (25'): text, barra i cara · dibuix a la memòria i enviament (`clearDisplay`/`display`)
- [ ] **Tamagotchi** (55'): fitxa de personalitat (nom, caràcter, botons i sensors) · muntatge a la carcassa · esquelet `05_mascota` (MENJAR fet; omplen JUGAR, DORMIR, llum, soroll i estats) · **defensa d'1' a peu de taula**
- [ ] Tancament: **full resum** per a la prova · formularis de la ③ i la ④ · **Entrega final** enviada
- ⚠️ *Error:* SDA/SCL intercanviats · Adafruit SSD1306 sense instal·lar · necessitats restades a cada volta del `loop()` · PIR sense els 30-60 s d'estabilització

**Sessió 4 — PROVA T1 (sessió sencera, individual)**
- [ ] Instruccions (5-10') · prova (**~80-85' reals**; el nucli està calibrat per a ~60') · recollida (10')
- [ ] Material consultable: full resum en paper i esquemes · el docent només resol incidències de material
- [ ] Recordar el **pla de millora personal** (3 línies al retorn; es reprèn a l'inici de SA4)
- [ ] **En acabar la SA:** Prova SA2-SA3 (60', en paper) i retorn, dues hores de classe

## 📊 3. Avaluació i evidències (a recollir)
- [ ] **Producte: la mascota** (S3) + fitxa de personalitat + defensa → [rúbrica del robot](../00_General/00_Projecte_T1_Mascota.md#rubrica-del-robot-producte-sa3), Projectes 45 %
- [ ] **Prova T1** (S4 sencera) → R1, R2, R4, Proves 20 %
- [ ] **Quadern tècnic** (pseudocodi, taula de lectures, codi de la funció) → **R4**, Quadern tècnic i pràctiques 25 %
- [ ] **Observació + depuració sèrie** (monitor, divisor de tensió) → R2
- [ ] Revisió creuada de codi (una millora concreta i un dubte) → **R5** + **exit tickets** + registre **0–10**

## 🪜 4. Atenció a la diversitat (previst per aquesta SA)
- [ ] **Bastida:** començar pel **polsador** (digital) abans de l'analògic · al tamagotchi, començar per la versió nucli · agrupament puntual de suport si cal
- [ ] **+ Ampliació:** un sensor o un estat més al tamagotchi · [reptes ⭐ SA3](../../Reptes/Reptes_SA3.md)
- [ ] **Representació múltiple:** esquema · **Serial Plotter** · Wokwi · codi comentat
- [ ] 🤖 **Llavor IA (2–3'):** un llindar (`if (llum < 300)`) és una **regla/classificador** → precursor de l'aprenentatge automàtic (SA8)
- [ ] **Rescat:** [targetes de rescat](../00_General/00_Targetes_rescat.md) 🟢🟡🔴 a qui s'encalli
