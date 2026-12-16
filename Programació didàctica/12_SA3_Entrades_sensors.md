# SA3 · Entrades i sensors: el robot percep

| | |
|---|---|
| **Trimestre** | 1r |
| **Durada** | 8 h (4 sessions) |
| **Maquinari** | Arduino UNO + Keyestudio (polsador, potenciòmetre, sensor de llum, pantalla OLED, micròfon, PIR) |
| **Llenguatge** | C/C++ |

## Vincle competencial
- **Competències específiques:** CE-R1, CE-R2 (principals); CE-R3 (secundària).
- **Criteris d'avaluació:** CA1.1, CA2.1, CA2.2.
- **Competències clau:** STEM, CD.

## Sabers (Blocs B i C)
Entrades digitals (`digitalRead`, *pull-up*, *debounce*); entrades analògiques (`analogRead`, conversió A/D); funcions definides per l'usuari; comunicació sèrie i Serial Plotter; sensors de la gamma Keyestudio.

## Objectius d'aprenentatge
1. Llegir entrades digitals i analògiques i interpretar-ne els valors.
2. Aplicar **funcions** per modularitzar el codi.
3. Usar el **monitor/traçador sèrie** per depurar i visualitzar dades.
4. Relacionar lectura de sensor amb una acció de sortida (percepció→acció).

## Repte/pregunta inicial
> *"Com sap un robot que hi ha un obstacle o que s'ha fet de nit?"*

## Seqüència de sessions

| Sessió | Activitats |
|---|---|
| **1** | Polsador amb *pull-up* intern; `digitalRead`; **debounce**. Comptador de premudes (Serial Monitor). |
| **2** | Entrades analògiques: potenciòmetre i **LDR**. `analogRead` (0-1023), `map()`. Llum automàtic (LDR→LED). |
| **3** | **Pantalla OLED** KS0271 (Adafruit SSD1306): text, barres i una cara. **Producte: el tamagotchi** del fil conductor (necessitats que baixen amb `millis()` i amb els sensors, 3 botons amb antirebot, estats contenta/trista/malalta que no moren mai + fitxa de personalitat) amb mini-defensa. |
| **4** | **Prova pràctica T1** (individual, sessió sencera — vegeu `Avaluació/Prova_practica_T1.md`). |

## Producte
**El tamagotchi** (fil conductor, `Classes/00_General/00_Projecte_T1_Mascota.md`): la carcassa en forma d'ou de la SA2 amb pantalla OLED, 3 botons i sensors; una mascota virtual amb necessitats (gana, son, felicitat) que es cuida, i la seva fitxa de personalitat. Cada sensor fa **llegir → comparar amb un llindar → decidir**. **Es tanca a la S3**; la S4 és la prova T1 individual. *(Decisions: 18-10-2026, la mascota reactiva substitueix l'alarma d'aparcament; 3-11-2026, el tamagotchi substitueix la mascota reactiva i els **ultrasons passen a la SA4**.)*

## Avaluació
- Instruments: producte (S3) + quadern tècnic + **prova pràctica T1** (S4, individual) + **Prova SA2-SA3** (60', individual, en paper; es fa en acabar la SA, fora de les seves hores, i amb el retorn ocupa dues hores de classe). A la dimensió «Proves pràctiques» del trimestre: Prova SA1 20 % · Prova SA2-SA3 30 % · T1 50 %. El quadern tècnic són els **formularis de pràctica** de Classroom (Pràctiques 1-4, 33 punts cadascun), cadascun amb una pregunta de reflexió; no cal quadern imprès. A la prova T1 es pot consultar un **full resum en paper** que l'alumnat omple al final de la Pràctica 4. Tancament amb una **Entrega final** sense nota (autoavaluació + checklist).
- Rúbriques: rúbrica del robot del dossier del tamagotchi (producte); R1, R2, R4 (prova).

## Atenció a la diversitat
- **Bastida:** simulació prèvia a Wokwi/Tinkercad; funció model proporcionada.
- **+ Ampliació:** calibratge del sensor; llindars configurables; combinar dos sensors.

## Recursos
Aprendiendo Arduino; Luis Llamas; Todotecnología; Wokwi.
