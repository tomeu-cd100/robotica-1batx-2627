# Reptes SA7 · Robòtica mòbil (el teu rover)

> 🧑‍🎓 **Quan toca fer-ne un?** És l'**ampliació ⭐** de la SA: comença'l quan tinguis el **nucli al dia** (les activitats de la fitxa). Tria'n **UN**, ensenya'l al docent perquè el validi i pinta l'estrella al [tauler de reptes](../Classes/00_General/00_Tauler_reptes.md).

**Tria UN dels tres reptes.** Tots fan que un **robot mòbil es desplaci de forma autònoma** amb una lògica pròpia. Mateix requisit mínim, ampliacions graduades.

> ⚠️ **Important:** cal **ajustar els pins** dels motors al codi segons el manual de la placa (bloc marcat als `.ino`).
> **Continguts SA7:** moviment bàsic, trajectòries, evitar obstacles (ultrasons), seguidor de línia (IR). · **Codi base:** `Classes/SA7/codi/`.

> 🌟 **Format "producte real" — producte estrella del 3r trimestre:** construïu un **cotxe/robot autònom**. Cada repte n'és una capacitat (ruta, exploració, seguiment). A SA8 hi afegireu **telecomandament i telemetria (IoT/IA)**. *(Vegeu `Programació didàctica/08c_Projectes_vida_real.md`.)*

---

## 📦 Repte A · Robot repartidor (trajectòria programada)

**Context.** Un robot de magatzem que ha de seguir un **recorregut conegut** (anar, girar, tornar) per portar una càrrega d'un punt a un altre.

> *Client: operador logístic · Lliurable: robot repartidor de ruta programada · Món real: AGV de magatzem i logística automatitzada.*

**Què treballa.** Moviment bàsic (endavant, gir, parar), seqüència de trajectòria, funcions de moviment.

**Requisit mínim.**
- El robot fa una **trajectòria definida** (mínim: anar recte, girar i parar) amb **funcions** de moviment (`endavant()`, `gira()`...).
- Codi comentat amb els pins dels motors ajustats.

**Ampliacions graduades.**
1. *(bàsica)* Completa un **quadrat** (o circuit tancat) tornant al punt inicial.
2. *(notable)* **Calibra** els temps de gir perquè els angles siguin precisos.
3. *(⭐⭐⭐)* Encadena una **ruta amb diverses parades** i senyalitza-les amb un LED/so.

    **Fites** (valida-les en ordre):
    1. Un **tram únic** (recte + parada + senyal) funciona de manera fiable i repetible.
    2. La ruta és **dades, no codi duplicat**: una taula/llista de trams (distància o temps, gir) que el programa recorre.
    3. Una ruta de 4+ trams es completa **3 cops seguits** amb un error final de menys de ~20 cm.


---

## 🧭 Repte B · Robot explorador (evita obstacles)

**Context.** Un robot que **explora** un espai sense xocar, canviant de rumb quan detecta un obstacle.

> *Client: agència d'exploració · Lliurable: robot explorador evita-obstacles · Món real: rovers, robots d'inspecció i neteja autònoma.*

**Què treballa.** Ultrasons + lògica de navegació (decisió segons distància).

**Requisit mínim.**
- El robot avança i, en **detectar un obstacle** a prop, **s'atura i canvia de direcció** per continuar.
- Codi comentat.

**Ampliacions graduades.**
1. *(bàsica)* Encapsula la mesura i la maniobra en **funcions**.
2. *(notable)* **Estratègia** de navegació: mira a banda i banda i tria el costat més lliure.
3. *(⭐⭐⭐)* Combina amb un **mode de cerca** (explora fins a trobar pas) sense quedar encallat.

    **Fites** (valida-les en ordre):
    1. L'evita-obstacles bàsic ja és **fiable** (10 obstacles seguits sense xocar).
    2. El robot **detecta que està encallat** (p. ex. gira X cops seguits o la distància no canvia) i ho senyalitza.
    3. Estratègia de sortida provada: **2 minuts en un recinte tancat** sense quedar aturat ni entrar en bucle.


---

## 🏁 Repte C · Seguidor de línia

**Context.** Un robot de competició que **segueix una línia** pintada al terra el més de pressa i estable possible.

> *Client: equip de competició de robòtica · Lliurable: robot seguidor de línia · Món real: competicions (WRO/RoboCup) i guiatge industrial per línia.*

**Què treballa.** Sensors infrarojos (IR), lògica de seguiment, ajust de velocitat.

**Requisit mínim.**
- El robot **segueix una línia** amb els sensors IR (corregeix quan se'n surt).
- Codi comentat.

**Ampliacions graduades.**
1. *(bàsica)* Afegeix un **cronòmetre** del recorregut (Monitor Sèrie).
2. *(notable)* Suavitza les correccions per anar **més ràpid sense sortir-se**.
3. *(⭐⭐⭐)* Implementa un **control proporcional** (gir ∝ desviació) — pont amb la SA6.

    **Fites** (valida-les en ordre):
    1. La **desviació** respecte de la línia es llegeix i es mostra **amb signe** (esquerra negativa, dreta positiva).
    2. La correcció `gir = Kp * desviacio` s'aplica als dos motors amb `constrain` i corregeix en la **direcció correcta**.
    3. El robot segueix la línia **sense zig-zag exagerat**; documenta al quadern els `Kp` provats (petit = lent, gran = oscil·la).


---

## 🎨 Fes-lo teu (tria abans de començar)

> El repte fixa **què** ha de fer el robot; **el context el poses tu**. Tria i anota-ho al quadern:
> - **A:** dibuixa **el plànol del teu recorregut de repartiment** (quins «carrers», quantes parades) abans de programar-lo.
> - **B:** posa **nom i escenari a la missió** d'exploració (cova, magatzem, Mart…) i decideix què senyalitza el robot quan troba algú/alguna cosa.
> - **C:** dissenya **la teva pista**: quants revolts, quin traçat posa a prova el teu seguidor.

## Material necessari
- El teu **rover** (UNO + L298N + 2 motoreductors; la Imagina 3dBot queda de reserva) · sensor d'ultrasons (repte B) · mòdul de sensors IR (repte C) · piles/bateria · cinta/circuit de línia (repte C) · taula de cablatge del dossier per als **pins**.

## Per on començar (mètode de projecte + PRIMM)
1. **Analitzar:** quin comportament vull i quins sensors el guien?
2. **Dissenyar (Predir):** descompon el moviment en funcions; predigues els temps de gir.
3. **Prototipar:** parteix de `Classes/SA7/codi/` (`01_moviment_basic`, `02_trajectoria_quadrat`, `03_evita_obstacles`, `04_seguidor_linia`) i **ajusta els pins**.
4. **Provar:** prova en un espai segur i ampli; calibra temps/llindars.
5. **Millorar:** afegeix estratègia, cronòmetre o control proporcional.

## Com s'avalua
| Rúbrica | Per què |
|---|---|
| **R1** (codi) | Funcions de moviment, lògica de navegació/seguiment. |
| **R3** (projecte) | Robot autònom, integració sensors+motors, fiabilitat. |
| **R5** (actitud) | Iteració, gestió de l'error, cooperació en proves. |

## Producte / entrega
- Codi `.ino` comentat (amb pins ajustats) + quadern tècnic amb el procés de calibratge i un vídeo/registre de la prova.

---

## Orientació docent
- **Errors freqüents:** **pins dels motors** no ajustats al manual; sentit de gir invertit; temps de gir sense calibrar; sensors IR sense ajustar al contrast del terra; bateria baixa (comportament erràtic).
- **Diferenciació:** el mínim és moviment autònom amb funcions; trajectòries precises, estratègies i control proporcional escalen.
- **Gestió d'aula:** reservar **espai de proves**; treballar per torns si hi ha pocs robots; el repte C necessita un circuit de línia preparat. Seguretat: robots a terra, no a la taula.
- **Vincle avaluació:** R1 + R3 + R5; el repte C connecta amb el control proporcional (SA6) i prepara el projecte (SA9).

---

## 🤖 Cap al robot del trimestre

El robot d'aquesta SA és el **TEU rover** ([dossier](../Classes/00_General/00_Projecte_T3_Rover.md) · [fil conductor](../Classes/00_General/00_Fil_conductor_robots.md)): aquest trimestre s'obre amb el rover autònom de dos pisos que heu muntat vosaltres mateixos a la sessió 0.

- **Repte A (robot repartidor)**, **repte B (robot explorador)** i **repte C (seguidor de línia)** → les tres capacitats es proven directament sobre el vostre rover, no sobre la Imagina 3dBot.

El bloc `// === PINS (AJUSTAR) ===` dels `.ino` de SA7 ja es va fixar a la sessió 0 amb la taula de cablatge del dossier del rover: no el torneu a tocar en tot el trimestre.
