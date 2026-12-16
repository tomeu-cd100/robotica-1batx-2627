# SA7 · Robòtica mòbil: cinemàtica i trajectòries

| | |
|---|---|
| **Trimestre** | 3r |
| **Durada** | 6 h (3 sessions) + sessió 0 de muntatge (2 h) |
| **Maquinari** | **Rover propi** (Arduino UNO + L298N) + sensors de línia/distància; Imagina 3dBot de reserva |
| **Llenguatge** | C/C++ |

## Vincle competencial
- **Competències específiques:** CE-R4 (principal); CE-R3, CE-R1 (secundàries).
- **Criteris d'avaluació:** CA4.1, CA3.1, CA1.1.
- **Competències clau:** STEM, CD, CE.

## Sabers (Bloc F)
Robòtica mòbil; xassís i rodes; **cinemàtica diferencial**; algorismes de comportament (seguidor de línia, evita-obstacles); modelització i programació de **trajectòries**.

## Objectius d'aprenentatge
1. Programar el moviment d'un robot mòbil (endavant, gir, aturada) amb **control diferencial**.
2. Dissenyar i programar **trajectòries** (quadrat, recorregut definit).
3. Implementar un **comportament autònom** (seguir línia o evitar obstacles) amb sensors.
4. Provar, mesurar i **iterar** per millorar la fiabilitat.

## Repte/pregunta inicial
> *"Com fa un robot per girar exactament 90° i per no xocar mai?"*

> 🤖 **Fil conductor de robots**
> ([`Classes/00_General/00_Fil_conductor_robots.md`](../Classes/00_General/00_Fil_conductor_robots.md)):
> el trimestre s'obre amb una **sessió 0 (2 h)** de muntatge del rover propi
> (pla detallat al
> [dossier T3](../Classes/00_General/00_Projecte_T3_Rover.md), secció
> «Sessió 0 de muntatge»), abans de la sessió 1. La SA es fa amb el **rover
> propi**; la Imagina 3dBot queda de reserva.

## Seqüència de sessions

| Sessió | Activitats |
|---|---|
| **1** | «Flash de trasllat» de represa (5': la pinça automàtica de SA6 traduïda al domini del robot). Control bàsic dels motors del rover: funcions `endavant()`, `gira()`, `atura()`. Cinemàtica diferencial. |
| **2** | 1a hora, **trajectòria programada**: full de càlcul previ (perímetre de roda, velocitat, temps teòric del gir de 90° — connexió amb Matemàtiques I); recórrer un quadrat; comparació teòric↔calibrat. 2a hora, comportament reactiu: **evita-obstacles** (ultrasons). |
| **3** | **Seguidor de línia** (sensors IR) + **repte de pista**: completar un recorregut autònom. Proves, mesura d'errors i **iteració**. Documentació. |

## Producte
Robot mòbil que completa un repte autònom (seguir línia o evitar obstacles / recorregut) amb codi modular i registre d'iteracions de millora.

## Avaluació
- Instruments: demostració a la pista + quadern (proves i millores) + observació. El quadern tècnic són els **formularis de pràctica** de Classroom (Pràctiques 1-4, 33 punts cadascun), cadascun amb una pregunta de reflexió, més el **full imprès** de cada sessió. Cada pràctica té també una tasca **Foto** (sense nota) amb la foto de la pràctica funcionant. Tancament amb una **Entrega final** sense nota (autoavaluació + checklist).
- Rúbriques: **R1**, **R3** (robot/control), **R4**.

## Atenció a la diversitat
- **Bastida:** llibreria/funcions de moviment ja fetes per començar; circuit de prova simple.
- **+ Ampliació:** control proporcional del seguidor de línia; combinar dos comportaments; optimitzar el temps de volta.

## Recursos
Servei Educatiu Segrià; Arduino Project Hub; exemple Institut Lluís Companys (robòtica 1r Batx).
