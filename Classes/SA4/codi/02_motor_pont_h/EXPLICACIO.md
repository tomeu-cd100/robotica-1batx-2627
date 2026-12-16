# Pràctica 2 · Motor DC i pont H: sentit, velocitat i funcions pròpies

<div class="cap-practica" markdown="1">

❓ **La pregunta:** Com fas girar un motor al revés?

🎯 **Avui aconseguiràs:** que un motor DC giri **endavant i enrere** i a diferents velocitats, amb un pont H. És una pràctica curta, fora del braç.

⏱️ 25' a la 2a hora de la Sessió 1 (el taller dels blocs C-D es fa a la Sessió 2)

📦 1 motor DC, el driver L298N, el portapiles (alimentació externa) i cables

</div>

## 🚀 Pas a pas

### Pas 1 · Munta el motor amb el pont H

Connecta el L298N: **ENA al 5**, **IN1 al 7** i **IN2 al 8**. El motor va a les sortides del L298N, i el driver s'alimenta amb el **portapiles**, no amb l'Arduino.

![Muntatge del motor DC amb el pont H L298N](../../img/sa4-tinkercad-motor-pont-h.png)

✅ **Comprova:** el GND del portapiles i el GND de l'Arduino estan **units** (massa comuna). Sense això, el motor no fa cas.

### Pas 2 · Carrega el codi

Prem **Copia**, enganxa'l a l'Arduino IDE (esborra el que hi hagués) i prem **→ Puja**.

<!-- codi-complet -->

✅ **Comprova:** el motor fa la coreografia del `loop()`: endavant, atura, enrere…

### Pas 3 · Entén el pont H

Canvia els `HIGH` i `LOW` d'`IN1` i `IN2` i mira què fa el motor (mai tots dos `HIGH`: el motor frena de cop i el driver pateix).

✍️ **Apunta-ho:** què fa el motor amb IN1=HIGH·IN2=LOW, amb IN1=LOW·IN2=HIGH i amb IN1=LOW·IN2=LOW?

✍️ **Apunta-ho:** com es regula la velocitat? Per quin pin?

✍️ **Apunta-ho:** per què cal un pont H (driver) per moure un motor? (Mira «Per què fem aquesta pràctica».)

### Pas 4 · Torn de taller: la pinça i el calibratge (blocs C-D)

> 🗓️ **Aquest pas es fa al taller de la Sessió 2.** A la Sessió 1 acabes al pas 3; envia el formulari quan tinguis els angles límit.

Munta la pinça (bloc C) i fes el **calibratge** del bloc D de la [guia de muntatge](../../../00_General/00_Muntatge_brac_MeArm.md): passos 9 (pinça), 10 (esquerre) i 11 (dret). Per trobar els angles, fes servir aquest programa d'**escombrada**: mou el servo del pin 11 de 0° a 180° a poc a poc i escriu l'angle al **Monitor sèrie** (9600). Per a l'esquerre canvia l'`11` pel `6`, i per al dret, pel `10`.

```cpp
#include <Servo.h>
Servo servo;

void setup() {
  servo.attach(11);          // pinca (esquerre = 6, dret = 10)
  Serial.begin(9600);
}

void loop() {
  for (int angle = 0; angle <= 180; angle = angle + 10) {
    servo.write(angle);
    Serial.println(angle);   // mira on la peca toca o esta a punt de tocar
    delay(800);
  }
}
```

✍️ **Apunta-ho:** angles límit (mínim i màxim) de la pinça (tancada i oberta), l'esquerre i el dret.

✅ **Comprova:** blocs C i D fets: la pinça s'obre i es tanca, i cap servo força el topall a cap dels seus angles límit.

### Pas 5 · Respon i envia

📤 [Obre la tasca «SA4 · Pràctica 2» a Classroom i envia el formulari](https://classroom.google.com/c/ODY4ODU4Njk0NTEy/a/ODI2ODM5NDk3NzA0/details)

📷 [Penja la foto de la teva pràctica funcionant a la tasca «Foto · SA4 · Pràctica 2»](https://classroom.google.com/c/ODY4ODU4Njk0NTEy/a/ODk5NDU2MTc2ODc5/details)

Hi trobaràs les mateixes preguntes ✍️ que has anat apuntant. Envia'l quan acabis el taller. Després: **[Pràctica 3 · Del sensor al braç](../03_ultrasons_brac/EXPLICACIO.md)**.

⭐ **Si acabes abans:** fes una **seqüència de moviments pròpia** amb les funcions `endavant(vel)`, `enrere(vel)` i `atura()` (per exemple, una maniobra d'aparcament) i explica-la a la pregunta opcional del formulari. Més reptes a **[Reptes de la SA4](../../../../Reptes/Reptes_SA4.md)**; quan el docent te'l validi, pinta l'estrella al [tauler de reptes](../../../00_General/00_Tauler_reptes.md).

<details markdown="1">
<summary>🧗 Si t'encalles</summary>

| Símptoma | Causa probable |
|---|---|
| El motor no gira | Falta la **massa comuna** (GND Arduino + GND piles + GND L298N units), o `ENA` sense senyal. |
| L'Arduino es reinicia quan el motor arrenca | Estàs alimentant el motor des del pin 5V de l'Arduino → pic de corrent. **Sempre** alimentació externa. |
| Gira sempre en el mateix sentit | `IN1`/`IN2` mal connectats o mal escrits: per canviar de sentit cal que s'**intercanviïn** (un HIGH, l'altre LOW). |
| La velocitat no canvia (tot o res) | `ENA` no és en un pin PWM (`~`), o el pontet (jumper) d'ENA del mòdul encara hi és posat. |

### L'esquelet

Si el repte de les funcions (`endavant`, `enrere`, `atura`) se't fa una muntanya, no et quedis en blanc: parteix d'aquest esquelet. Els pins, el `setup()` i un `loop()` que **ja crida les funcions en ordre** estan fets; tu només omples els `// TODO:` de dins de cada funció. Compila tal qual; el motor no es mourà fins que omplis les funcions.

<details markdown="1">
<summary>Desplega l'esquelet (còpia'l a un sketch nou)</summary>

```cpp
/*
  SA4 - moviment bastida (esquelet per comencar)

  El muntatge dificil ja esta fet: pins amb nom, pinMode() al setup()
  i un loop() que ja CRIDA les funcions de moviment en ordre.
  Tu nomes has d'OMPLIR els // TODO: de dins de cada funcio amb els
  digitalWrite() (sentit) i analogWrite() (velocitat) que calguin.

  Recorda (pont H L298N):
    - IN1 i IN2 decideixen el SENTIT de gir del motor.
    - ENA (pin PWM ~) regula la VELOCITAT amb analogWrite() (0..255).
    - Per anar ENDAVANT: un IN a HIGH i l'altre a LOW.
    - Per anar ENRERE: intercanvia HIGH i LOW.
    - Per ATURAR: els dos IN a LOW i analogWrite(ENA, 0).

  Circuit: ENA=5 (PWM), IN1=7, IN2=8. Motor amb alimentacio externa. MASSA COMUNA.
*/

const int ENA = 5;   // PWM: velocitat
const int IN1 = 7;   // direccio
const int IN2 = 8;   // direccio

void endavant(int velocitat) {   // velocitat 0..255
  // TODO: posa IN1 a HIGH i IN2 a LOW (sentit endavant)
  // TODO: aplica la velocitat amb analogWrite(ENA, velocitat)
}

void enrere(int velocitat) {     // velocitat 0..255
  // TODO: intercanvia els IN respecte a endavant() (sentit contrari)
  // TODO: aplica la velocitat amb analogWrite(ENA, velocitat)
}

void atura() {
  // TODO: posa IN1 i IN2 a LOW
  // TODO: analogWrite(ENA, 0) per aturar el motor
}

void setup() {
  pinMode(ENA, OUTPUT);
  pinMode(IN1, OUTPUT);
  pinMode(IN2, OUTPUT);
}

void loop() {
  endavant(200);  delay(2000);
  atura();        delay(1000);
  enrere(150);    delay(2000);
  atura();        delay(1000);
}
```

</details>

</details>

<details markdown="1">
<summary>🧠 Vols saber per què funciona?</summary>

### Per què fem aquesta pràctica

> 🦾 **El motor DC no és del braç.** El MeArm només porta servos, i aquesta
> pràctica es fa a la breadboard, al costat. És curta a propòsit: el pont H
> el faràs servir de debò al 3r trimestre, a les rodes del **rover**. La resta
> de la sessió és per al taller del braç.

La pregunta d'avui: *per què no puc connectar un motor directament a un pin?* Perquè un pin d'Arduino dona **molt poc corrent** — prou per a un LED, ridícul per a un motor. La solució és un **driver**: el pont H **L298N**, un amplificador de corrent que rep les ordres (fluixetes) de l'Arduino i mou el motor amb l'energia de les **piles**. D'aquí surten les dues regles de seguretat que sentiràs com un mantra: **massa comuna** (tots els GND units) i **mai alimentar el motor des del pin 5V**.

El pont H, a més, sap una cosa que cap pin sol sap fer: **invertir el sentit de gir**. Amb dos senyals (`IN1`/`IN2`) tries el sentit, i amb un tercer (`ENA`, per PWM — l'`analogWrite` de la SA2) la **velocitat**.

I pel costat de la programació, aquí les **funcions pròpies** deixen de ser un exercici i passen a ser l'eina de treball. Ja en vas escriure una amb paràmetres a la [SA2 (`color(r, g, b)`)](../../../SA2/codi/04_rgb/EXPLICACIO.md) i, al [tamagotchi de la SA3](../../../SA3/codi/05_mascota/EXPLICACIO.md), funcions com `cara()` o `so()` que organitzen el programa per feines; ara n'escriuràs **un joc sencer** que descriu tot el que el motor sap fer. En lloc de repetir tres línies cada cop que vols avançar, empaquetes el gest amb un nom — `endavant(200)` — i el `loop()` es llegeix com una frase. Això és l'**abstracció**, i és el múscul que farà llegibles tots els programes grans que vénen.

### Bloc 1 — Els tres fils de control

```cpp
const int ENA = 5;   // PWM: velocitat
const int IN1 = 7;   // direccio
const int IN2 = 8;   // direccio
```

Pensa en un cotxe: la palanca de canvi tria si vas endavant o marxa enrere, i l'accelerador decideix com de ràpid — dos comandaments separats que no es trepitgen. El L298N reparteix la feina igual: `IN1` i `IN2` són la palanca (el **sentit**: quina banda del pont H s'activa) i `ENA` és l'accelerador (la **velocitat**, per PWM — per això va a un pin `~`). Repartir les feines entre pins és el disseny del L298N, no una casualitat del codi.

### Bloc 2 — La teva primera funció amb paràmetre

```cpp
void endavant(int velocitat) {   // velocitat 0..255
  digitalWrite(IN1, HIGH);
  digitalWrite(IN2, LOW);
  analogWrite(ENA, velocitat);
}
```

*«Fes-me un cafè amb dos sucres.»* Qui t'ho demana no t'explica com funciona la cafetera: diu el nom del gest (*fer cafè*) i el detall que canvia cada vegada (*dos sucres*). Una **funció** és exactament això: un tros de programa amb nom propi. Aquesta es diu `endavant` i té un **paràmetre**: `velocitat`, el detall que li passes quan la crides (`endavant(200)` — "endavant, a 200"). Per dins: `IN1` a `HIGH` i `IN2` a `LOW` seleccionen el sentit, i `analogWrite(ENA, velocitat)` fixa la velocitat amb PWM (0 aturat, 255 màxim).

I un matís important: definir-la no la fa executar — com una recepta apuntada en un paper, tenir-la escrita no cuina res. Només queda **a punt** per quan algú la cridi.

### Bloc 3 — Invertir i aturar

```cpp
void enrere(int velocitat) {
  digitalWrite(IN1, LOW);
  digitalWrite(IN2, HIGH);
  analogWrite(ENA, velocitat);
}

void atura() {
  digitalWrite(IN1, LOW);
  digitalWrite(IN2, LOW);
  analogWrite(ENA, 0);
}
```

Posar la palanca del cotxe a la R: mateix motor, mateix accelerador, sentit contrari. `enrere()` és `endavant()` amb `IN1`/`IN2` **intercanviats** — tota la màgia del pont H és aquesta: canviar quin costat del pont condueix inverteix el corrent que travessa el motor, i el motor gira al revés. `atura()` posa els dos IN a `LOW` i la velocitat a 0: cap costat activat, motor parat. Fixa't que `atura()` no necessita paràmetre: aturar-se no té velocitats.

### Bloc 4 — El loop llegit com una frase

```cpp
void loop() {
  endavant(200);  delay(2000);
  atura();        delay(1000);
  enrere(150);    delay(2000);
  atura();        delay(1000);
}
```

Aquest és el premi de l'abstracció: el `loop()` ja no parla de pins, parla de **gestos**. *Endavant ràpid 2 segons, atura, enrere més lent 2 segons, atura.* Compara-ho amb com quedaria amb els `digitalWrite` escampats: el mateix comportament, però il·legible.

### On ho aplicaràs

- **Repte de la S1:** una seqüència de moviments pròpia amb les teves funcions (curta: després toca el taller del braç).
- **Al taller d'avui:** les funcions amb paràmetre tornen a sortir a la [pràctica del braç amb potenciòmetres](../04_brac_potenciometres/EXPLICACIO.md) (`llegeixAngle(pin, minim, maxim)`).
- **Al 3r trimestre:** dos motors amb pont H són les **rodes del rover** de la robòtica mòbil (SA7). Guarda les teves funcions.

</details>
