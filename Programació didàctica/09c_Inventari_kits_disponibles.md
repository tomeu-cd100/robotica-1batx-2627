# 09c · Inventari del maquinari disponible (dotació real del centre)

Aquest document deixa **constància del maquinari que el centre ja té** per a la matèria i **on s'utilitza cada element** dins de les SA. A diferència de `09b_Guia_compra_pressupost.md` (compra des de zero), aquí es documenta la **dotació real disponible** el curs 2026-2027.

> 📷 **Font:** fotografies dels kits desades a `Recursos/`:
> `arduino-starter-kit-espanol.jpg`, `sensors_bàsics.jpg`, `sensors_avançats.jpg`.

## Dotació per alumne

- **3 kits combinats per alumne** (hi ha tants kits com alumnes): Kit 1 (Arduino Starter Kit oficial) + Kit 2 (sensors bàsics Keyestudio) + Kit 3 (sensors avançats Keyestudio).
- **2 micro:bit (+ Micro:shield) per alumne**: comandament i pont del braç (SA5-SA6), emissor i receptor (SA8).
- **Placa/robot Imagina 3dBot** (reserva/pla B per a la SA7: la SA7 s'imparteix amb el **rover propi de cada alumne/a**, fil conductor de T3).
- **Alimentació i cables al centre:** piles AA + carregador, piles 9V (alim. UNO sense USB), cables **micro-USB** per als micro:bit.

> ✅ Amb aquesta dotació, **les 9 SA queden cobertes**. Les compres pendents són el **pont H L298N**, els servos i la ferreteria del braç MeArm i els consumibles del fil conductor de robots (vegeu «Compres del fil conductor de robots» al final del document).

---

## Kit 1 — Arduino Starter Kit oficial («El Libro de Proyectos de Arduino»)

És la **base de totes les SA d'Arduino**: aporta la placa, la breadboard i els components passius i bàsics.

**Contingut:**
- **Arduino UNO** + **breadboard** (protoboard) + **cable USB** + jocs de cables (dupont i rígids) + connector de **pila 9V**.
- **Pantalla LCD 16×2.**
- **1 servomotor** petit + **1 motor DC.**
- **Brunzidor piezo.**
- **LED** de diversos colors (vermell, groc, verd) + LED IR + filtres de color RGB.
- **Potenciòmetres**, **polsadors**.
- **Sensor de temperatura** (tipus TMP36).
- Components passius: **resistències, condensadors, díodes, transistors**, tires de capçaleres (pin headers).
- Base de fusta i llibre de projectes.

**On s'utilitza:**
| SA | Ús del Kit 1 |
|---|---|
| SA1 | UNO + LED + breadboard (primer Blink, lectura de codi). |
| SA2 | LED, PWM, brunzidor (sortides digitals i analògiques). |
| SA3 | Polsador, potenciòmetre, sensor de temperatura (entrades). |
| SA4 | Servomotor + motor DC (base del moviment; el pont H és a comprar). |
| SA6 | UNO + actuadors (LED/motor) per a sistemes de control. |

---

## Kit 2 — Sensors bàsics (Keyestudio · peces de robot mòbil + sensors)

Aporta els **sensors de percepció** i les **peces mecàniques** de robòtica mòbil.

**Contingut:**
- **2× motoreductor** (motor DC amb reductora) + **2× roda** (KS9008).
- **2× micro servo 180°** (KS0194).
- **Sensor de llum TEMT6000** (KS0098).
- **Sensor de temperatura LM35** (KS0022).
- **Sensor PIR** de moviment (KS0052).
- **Pantalla OLED** (KS0271).
- **Sensor de col·lisió / crash** (KS0021).
- **Tira LED adreçable WS2812B** (NeoPixel, ~30 LED).
- **Sensor d'humitat del terra** (KS0049).
- **Sensor d'ultrasons HC-SR04.**
- **Seguidor de línia** (KS0050).
- Cables I2C, de sensor i dupont.

**On s'utilitza:**
| SA | Ús del Kit 2 |
|---|---|
| SA2 | Tira NeoPixel WS2812B (sortida de llum avançada). |
| SA3 | TEMT6000 (llum), LM35 (temperatura), PIR, **pantalla OLED** (tamagotchi); HC-SR04 només al repte B. |
| SA4 | Micro servos, HC-SR04 (ultrasons) i motoreductor (moviment); el motoreductor fa de motor discret per a la lliçó del pont H. |
| SA6 | **Sensor de col·lisió KS0021** (homing) i HC-SR04 (histèresi de la pinça). |
| SA7 | Motoreductors, rodes, seguidor de línia i ultrasò → **reserva/pla B** si cal, davant el rover propi de cada alumne/a. |
| SA8 | Pantalla OLED per mostrar dades. |

> ℹ️ La SA7 s'imparteix amb el **rover propi de cada alumne/a** (fil conductor de T3); la **Imagina 3dBot** i les peces de robot d'aquest kit queden com a **material de reserva/pla B** (avaries) o per a una construcció alternativa a SA9.

---

## Kit 3 — Sensors avançats (Keyestudio)

Aporta **comunicació, actuadors i sensors avançats** per a control, IoT i IA.

**Contingut:**
- **Mòdul relé** (KS0011).
- **Comunicació IR:** emissor (KS0027) + receptor (KS0026) + **comandament IR**.
- **Brunzidor** (KS0019).
- **LED RGB** (KS0312) + **LEDs individuals** (blanc, groc, verd, vermell).
- **Sensor de so / micròfon** (KS0035).
- **Polsador** (KS0025).
- **IMU MPU6050** (giroscopi + acceleròmetre, KS0179).
- **Sensor de temperatura i humitat DHT11.**
- **Sensor de pressió baromètrica BMP280.**
- **Sensor de CO₂ CCS811** (SEN-CCS811B).
- **Bomba d'aigua** (amb tub).
- Cables de sensor i dupont.

**On s'utilitza:**
| SA | Ús del Kit 3 |
|---|---|
| SA2 | LED RGB, LEDs, brunzidor (sortides). |
| SA3 | Sensor de so, polsador, DHT11 (entrades). |
| SA8 | **MPU6050** (gestos/IA), BMP280, CCS811, DHT11 (telemetria); comunicació **IR** com a enllaç de curt abast. |
| SA9 | **Bomba d'aigua + relé** per a projectes de reg/domòtica; qualsevol sensor per al repte lliure. |

---

## Altre maquinari (no inclòs als 3 kits)

| Element | Quant. | On s'utilitza |
|---|---|---|
| **micro:bit V2 + Micro:shield** | 2 per alumne | **SA5** (MicroPython) i **SA8** (telemetria per ràdio). |
| **Imagina 3dBot** (xassís + motors + driver) | dotació de centre | **SA7**: reserva / pla B si el rover del fil conductor no arriba muntat a temps o pateix una avaria — vegeu [`../Classes/00_General/00_Projecte_T3_Rover.md`](../Classes/00_General/00_Projecte_T3_Rover.md). |
| **Piles AA + carregador** | centre | Alimentació externa de motors (SA4) i robots. |
| **Piles 9V** | centre | Alimentar la UNO sense cable USB (opcional). |
| **Cables micro-USB** | centre | Programació dels micro:bit (SA5/SA8). |
| **Talladora làser xTool S1** | fabricació dels 3 robots del fil conductor | Sessions de fabricació de T1/T2/T3 — vegeu [`../Classes/00_General/00_Fil_conductor_robots.md`](../Classes/00_General/00_Fil_conductor_robots.md). |
| **Impressora 3D Bambu Lab P2S Combo** | fabricació dels 3 robots del fil conductor | Peces auxiliars impreses (roda boja, suports, escaires) dels 3 robots. |

---

## Matriu resum: SA → material principal

| SA | Material principal | Procedència | Estat |
|---|---|---|---|
| **SA1** Introducció | UNO + LED + breadboard | Kit 1 | ✅ |
| **SA2** Sortides/PWM | LED/RGB, PWM, brunzidor, NeoPixel | Kit 1 + 2 + 3 | ✅ |
| **SA3** Sensors | polsador, potenciòmetre, LDR/TEMT6000, OLED, so, PIR (NTC/LM35, DHT11 i ultrasò, opcionals) | Kit 1 + 2 + 3 | ✅ (ric) |
| **SA4** Moviment | braç MeArm (servos, 4 potenciòmetres, ultrasons), motor DC, **pont H L298N** | Kit 1 + 2 + *compra* | 🟡 falten L298N i 2 MG90S/alumne |
| **SA5** micro:bit | 2 micro:bit (comandament + pont del braç) | micro:bit | ✅ |
| **SA6** Control | el braç + sensor de col·lisió KS0021 + ultrasons + 2 polsadors | Kit 1 + 2 | ✅ |
| **SA7** Robòtica mòbil | Rover del fil conductor (L298N + seguidor + ultrasò) + Imagina 3dBot com a reserva/pla B | Fil conductor (Kit 1 + 2 + compra) + Imagina 3dBot de reserva | ✅ |
| **SA8** IoT/IA | micro:bit ràdio + MPU6050 + sensors + OLED | micro:bit + Kit 2 + 3 | ✅ |
| **SA9** Projecte final | tot el material | Tots | ✅ |

---

## Compra pendent: pont H L298N (SA4)

| Element | Per a què | Acció | Quant. orient. | Cost |
|---|---|---|---|---|
| **Driver pont H L298N** (o L293D / motor shield) | SA4: ensenyar el **pont H** amb un motor discret a la breadboard (la Imagina 3dBot ja porta driver integrat); el rover del fil conductor de T3 en reutilitza un per alumne/a | **1r: revisar si n'hi ha al departament** (és habitual tenir-ne de cursos anteriors). Si no → **comprar.** | **×7** (5 alumnes + 2 de reserva) | ~2–3 €/u |

> 💡 No és bloquejant: el L298N **no s'usa fins a la SA4**, així que es pot començar el curs sense tenir-lo resolt. És el component **més barat** de tota la programació. La quantitat (×7) ja té en compte que el mateix L298N de SA4 es reutilitza al rover de SA7-SA9 (fil conductor T3): no calen unitats addicionals.

---

## Compres del braç MeArm (T2, des del 28-10-2026)

El braç MeArm és el fil conductor de **totes** les pràctiques de SA4-SA6
([dossier](../Classes/00_General/00_Projecte_T2_Brac.md)). El detall, amb preus
i quantitats per a 5 alumnes, és a
[`Recursos/Compra_brac_T2.xlsx`](../Recursos/Compra_brac_T2.xlsx): el full
**«Pla A (3 servos)»** és la base comuna i el full **«Pla B MeArm (extra)»**,
que ara és el pla per defecte, hi suma:

| Element | Per a què | Quant. (5 alumnes) |
|---|---|---|
| **Servo MG90S** | Laterals esquerre i dret del MeArm (aguanten el pes) | ×12 (2 per alumne + 2 de recanvi) |
| **Potenciòmetre 10 kΩ** | 4t eix del control manual (SA4) | ×5 |
| **Assortiment de cargols M3** (8-20 mm) + femelles | Muntatge del MeArm | ×1 |

> 🧑‍🏫 Si el prototip del MeArm falla abans de Nadal, el pla B és `brac.svg`
> (3 servos) i aquestes compres es redueixen al full «Pla A».

---

## Compres del fil conductor de robots

A més del L298N (secció anterior), la fabricació dels tres robots del fil
conductor ([`../Classes/00_General/00_Fil_conductor_robots.md`](../Classes/00_General/00_Fil_conductor_robots.md))
consumeix consumibles propis, no coberts pels 3 kits:

| Material | Quantitat orientativa |
|---|---|
| DM 3 mm | ~6 taulers per trimestre |
| Filament PLA | 1 bobina per curs |
| Portapiles 6×AA | ×6 |
| Cargols M3 + separadors | segons muntatge |
| Caniques de 16 mm (per a la roda boja del rover) | ×8 |
| Seguidor de línia KS0050 (el rover en porta 2 i el kit n'inclou 1) | ×5 |

**Total orientatiu per a un grup de 5: 60-90 €** (sense comptar-hi els seguidors de línia).

> ℹ️ El **pont H L298N** ja consta com a compra pendent a la secció
> anterior («Compra pendent: pont H L298N»), amb la quantitat ampliada
> a **×7** per cobrir també el seu ús al rover de SA7-SA9. La resta
> d'electrònica dels tres robots (Arduino UNO, sensors, servos, micro:bit...)
> surt dels **kits d'aula existents** i es **retorna al juny**.

---

*Document de constància de la dotació real. Complementa `09_Materials_recursos_per_unitat.md` (mapatge per unitat) i `09b_Guia_compra_pressupost.md` (compra des de zero). Llicència CC BY-SA 4.0.*
