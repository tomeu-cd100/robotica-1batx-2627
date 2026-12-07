# SA4 · Moviment: servos, motors i ponts H

| | |
|---|---|
| **Trimestre** | 2n |
| **Durada** | 6 h (3 sessions; fins al curs 2025-26 eren 4: vegeu la nota de sota) |
| **Maquinari** | Arduino UNO + braç MeArm (4 servos), potenciòmetres, ultrasons; motor DC i driver/pont H (L298N o similar del kit) |
| **Llenguatge** | C/C++ |

## Vincle competencial
- **Competències específiques:** CE-R1, CE-R2, CE-R3 (principals).
- **Criteris d'avaluació:** CA1.1, CA2.1, CA3.1.
- **Competències clau:** STEM, CD.

## Sabers (Blocs C i E)
Actuadors de moviment: servomotor (PWM, llibreria `Servo`, rang segur), motor DC, **driver/pont H** (direcció i velocitat); alimentació externa; integració sensor → actuador; temporització no bloquejant (`millis()`). Muntatge mecànic d'un braç robòtic seguint documentació tècnica.

## Objectius d'aprenentatge
1. Controlar la posició d'un **servo** dins del seu rang segur i la velocitat/direcció d'un **motor DC**.
2. Comprendre per què cal un **driver** i una alimentació adequada.
3. Usar llibreries (`Servo.h`) i estructurar el control en funcions amb paràmetres.
4. Relacionar entrada (sensor/potenciòmetre) amb el moviment del braç (control).
5. Muntar i cablejar el braç MeArm seguint una guia tècnica.

## Repte/pregunta inicial
> *"Com controles l'angle exacte d'un braç robòtic sense que es trenqui ni cremi la placa?"*

## Seqüència de sessions

| Sessió | Activitats |
|---|---|
| **1** | Servo amb llibreria `Servo`: el servo de la base del braç controlat per potenciòmetre i pas 0 (servos centrats). A la 2a hora, motor DC + **pont H** (pràctica curta, fora del braç): gir endavant/enrere i velocitat amb PWM; alimentació externa i massa comuna. Taller: blocs A-B del MeArm. |
| **2** | Integració sensor→actuador: l'ultrasons de l'estació de recollida fa girar la base i obrir la pinça. **Primer cop** de l'HC-SR04 i d'una **funció que retorna un valor** (`mesuraDistancia()`), que fins al 3-11-2026 es feien a la SA3. **Bastida `millis()`** (dues articulacions alhora, prepara la màquina d'estats de la SA6). Taller: blocs C-D (pinça i calibratge) i començar el bloc E. |
| **3** | Producte: **el braç amb quatre potenciòmetres** (rang segur, zona morta, funcions amb paràmetres). Acabar el bloc E, cablatge definitiu, documentació i defensa. |

> 📅 **Curs 2026-27 (7-12-2026):** el T2 comença l'11-01-2027 i només té 10 setmanes fins a Setmana Santa. La SA4 passa de 4 a 3 sessions: el motor DC (ja era curt i fora del braç) s'ajunta amb el servo a la S1, i la sessió de producte (la S3) ja no és comprimible. Calendari amb dates a [`08_Sequenciacio_temporal_anual.md`](08_Sequenciacio_temporal_anual.md#calendari-real-del-curs-2026-27).

> 🤖 **Fil conductor de robots (des del 28-10-2026):** el braç MeArm és el
> **fil conductor de totes les pràctiques** de la SA
> ([`Classes/00_General/00_Fil_conductor_robots.md`](../Classes/00_General/00_Fil_conductor_robots.md)).
> Es munta en **torns de taller** de 25-55' a les sessions 1-3 (el temps
> surt d'haver escurçat el motor DC i retirat la barrera, el sensor de
> velocitat i els LED amb `millis()`), i la **sessió 3 n'és el producte** ([dossier](../Classes/00_General/00_Projecte_T2_Brac.md)).
> *Contingència:* si les peces no són tallades a l'inici del trimestre, les
> pràctiques es fan amb servos solts i el muntatge es concentra a la sessió 3.

## Producte
El braç MeArm muntat i controlat amb quatre potenciòmetres, dins dels seus angles límit, amb codi modular (funcions amb paràmetres).

## Avaluació
- Instruments: producte + quadern tècnic + observació de muntatge segur. El quadern tècnic són els **formularis de pràctica** de Classroom (Pràctiques 1-4, 33 punts cadascun), cadascun amb una pregunta de reflexió, més el **full imprès** de cada sessió (es manté al T2 i al T3). Cada pràctica té també una tasca **Foto** (sense nota) amb la foto de la pràctica funcionant. Tancament amb una **Entrega final** sense nota (autoavaluació + checklist).
- Rúbriques: **R1**, **R2**, **R3** (parcial: control).

## Atenció a la diversitat
- **Bastida:** esquema de connexió del pont H pas a pas; codi base de `Servo`.
- **+ Ampliació:** pinça proporcional a la distància; reptes del braç (botó de casa, dispensador, registre i replay).

## Recursos
Aprendiendo Arduino; Arduino Student Kit / CTC 101; Luis Llamas.
