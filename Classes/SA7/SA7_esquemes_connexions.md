# SA7 · Esquemes i connexions

> 🧑‍🎓 **Quan toca?** El **Pas 1 (pins)** es fa **abans de tot** (sessió 0/1): sense els pins correctes cap sketch no mou res. Després: cinemàtica → Activitat 1 (S1) · ultrasons → Activitat 3 (S2) · sensors de línia → Activitat 4 (S3). La pista la prepara el docent.

> Els pins del teu **rover** ja els tens decidits: són a la taula de cablatge del **[dossier del rover](../00_General/00_Projecte_T3_Rover.md)**. Si treballes amb la **Imagina 3dBot** de reserva, que ja porta integrats els motors i (segons model) sensors, el punt crític és **saber a quins pins estan connectats**.

## Pas 1 · Identificar els pins
Consulta el dossier del rover (o el manual de la Imagina 3dBot, si fas servir la de reserva) i anota:

| Element | Pin (a omplir) |
|---|---|
| Motor esquerre — direcció | ____ |
| Motor esquerre — velocitat (PWM) | ____ |
| Motor dret — direcció | ____ |
| Motor dret — velocitat (PWM) | ____ |
| Sensor línia esquerre | ____ |
| Sensor línia dret | ____ |
| Ultrasons TRIG / ECHO | ____ / ____ |

> Aquests valors es posen al bloc `// === PINS (AJUSTAR) ===` de cada `.ino`.

## Cinemàtica diferencial (concepte)

![Cinemàtica diferencial: si les dues rodes van igual el robot va recte; si l'esquerra va més ràpida gira a la dreta; si la dreta va més ràpida gira a l'esquerra; amb sentits oposats gira sobre si mateix](img/sa7-cinematica-diferencial.svg)

## Sensors de línia (IR)
Es col·loquen **sota** el robot, mirant el terra. Detecten línia negra (poc reflex) vs fons blanc (molt reflex). Cal **calibrar** el llindar i l'alçada respecte al terra.

![Seguidor de línia: els sensors infrarojos sota el robot miren el terra; el fons blanc reflecteix molt (clar) i la línia negra poc (fosc), i comparant els dos sensors el robot corregeix la direcció](img/sa7-seguidor-linia.svg)

## Ultrasons (frontal)
Muntat al davant per mesurar la distància a obstacles (mateix principi que SA3/SA4: TRIG=sortida, ECHO=entrada).

## Pista de proves (a preparar per al docent)
- **Seguidor de línia:** cinta aïllant negra sobre superfície clara, amb corbes suaus.
- **Evita-obstacles:** recinte amb caixes/obstacles.
- Marcar **línia de sortida/arribada** per mesurar temps de volta.

## Si avui no hi ha robot (pla B) 🆘

El robot **no és simulable** sencer, però la **lògica sí**. A `Simulacions/Wokwi/SA7_robot_reactiu` hi ha un *sandbox* que reprodueix el cicle **percepció → decisió → acció** amb un ultrasons i tres LED (verd = via lliure, groc = a prop, vermell = atura): no mou rodes, però permet escriure i provar **exactament la mateixa estructura d'`if`** de l'evita-obstacles abans de tocar el robot, o el mateix dia que el maquinari falla.

Les altres vies, per ordre: **demo projectada** amb un sol robot per a tota l'aula · **vídeo** de les iteracions d'un alumne/a · traçar la lògica sobre el **diagrama de decisió** al quadern. Detall i estat de cada simulació: [`Simulacions/Wokwi/README.md`](../../Simulacions/Wokwi/README.md).
