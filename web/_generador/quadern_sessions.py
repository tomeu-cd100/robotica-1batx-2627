# -*- coding: utf-8 -*-
"""Dades del quadern tècnic imprimible: una entrada per sessió lectiva.

Font única per a `generar_quadern_tecnic.py`. Cada sessió porta el títol
CANÒNIC de la guia docent (capçalera «## SESSIÓ n (2 h) — …»; SA9 usa les
fases de la taula «Seqüència de sessions», i la sessió 0 del T3 el del dossier
del rover) — `tools/qa.py` comprova que no es desincronitzin. Els camps `avui` i `vocab` estan curats a mà des de les
guies i fitxes, en llenguatge d'alumne.

La darrera sessió de cada trimestre és la prova pràctica (`"prova": True`).

T2 (7-12-2026): el curs 2026-27 el T2 comença l'11-01-2027 (dilluns 1 h +
dimarts 1 h, 10 setmanes) i la SA4 passa a 3 sessions. Cada full porta les
preguntes ✍️ de la pràctica del dia i les dates previstes.

T3 (16-12-2026): 11 sessions (22 h): la sessió 0 de muntatge del rover
(`"muntatge": True`, fora de cap SA), SA7 en 3 sessions, SA8 en 2 i SA9 en 5.
"""

def _s(sa, s, titol, avui, vocab, prova=False, practiques="", dates=None,
       davant=(), darrere=(), muntatge=False):
    """Una sessió. Des del T2 (7-12-2026) els fulls porten preguntes:
    `davant` (1a hora, dilluns) i `darrere` (2a hora, dimarts) són llistes de
    preguntes fetes amb L/T/D; `dates` són les dates previstes (dl, dt)."""
    return {"sa": sa, "s": s, "titol": titol, "avui": avui, "vocab": vocab,
            "prova": prova, "muntatge": muntatge, "practiques": practiques, "dates": dates,
            "davant": list(davant), "darrere": list(darrere)}


# Preguntes dels fulls (les ✍️ «Apunta-ho» de cada pràctica, en paper):
def L(text, linies=2):
    """Pregunta amb `linies` ratlles de resposta."""
    return {"tipus": "linies", "text": text, "linies": linies}


def T(text, capcalera, files):
    """Taula per omplir: les cel·les buides ("") són les que omple l'alumne."""
    return {"tipus": "taula", "text": text, "capcalera": capcalera, "files": files}


def D(text, alt_mm):
    """Caixa amb quadrícula de punts per dibuixar (esquema, diagrama…)."""
    return {"tipus": "dibuix", "text": text, "alt": alt_mm}

SESSIONS = {
    1: [
        _s("SA1", 1, "Què és un robot?",
           "Descobrir robots amagats a casa · Classificar en entrada-procés-sortida · Conèixer el mètode de projecte",
           "sistema embegut · entrada · procés · sortida · sensor · actuador"),
        _s("SA1", 2, "Arquitectura i seguretat",
           "Reconèixer les parts de la placa Arduino · Distingir digital d'analògic · Muntar amb seguretat",
           "microcontrolador · pin digital · pin analògic (A0-A5) · PWM (~) · 5V/GND"),
        _s("SA1", 3, "El primer programa",
           "Predir i llegir el codi Blink · Fer parpellejar un LED · Modificar el temps i crear un repte",
           "setup() · loop() · pinMode · digitalWrite · delay() · PRIMM"),
        # La Prova SA1 és a la sessió de marge entre SA1 i SA2 (doc 08): sense full.
        _s("SA2", 1, "Estructures de control: el semàfor",
           "Muntar LED amb resistència i mesurar-hi tensions · Programar un semàfor de 3 LED · Afegir una fase nocturna",
           "resistència 220 Ω · multímetre · if · switch · seqüència · delay()"),
        _s("SA2", 2, "PWM: intensitat i color",
           "Regular la intensitat d'un LED · Fer un efecte fade · Barrejar colors amb un LED RGB",
           "PWM · analogWrite (0-255) · map() · LED RGB · pins ~"),
        _s("SA2", 3, "Producte: panell de senyalització",
           "Integrar RGB i piezo · Programar estats amb color i so · Defensar el teu panell",
           "LED RGB · piezo · estat · funció"),
        _s("SA3", 1, "Entrades digitals i monitor sèrie",
           "Llegir un polsador · Comptar premudes al monitor sèrie · Fer un LED mode toggle",
           "INPUT_PULLUP · digitalRead · antirebot (debounce) · Serial Monitor · toggle"),
        _s("SA3", 2, "Entrades analògiques",
           "Llegir potenciòmetre i LDR (0-1023) · Reescalar amb map() · Fer un llum automàtic",
           "analogRead · conversió A/D · map() · divisor de tensió · llindar"),
        _s("SA3", 3, "Pantalla OLED + PRODUCTE: el tamagotchi",
           "Dibuixar text, barres i una cara a la pantalla OLED · Tancar el tamagotchi: necessitats, botons, sensors i estats",
           "OLED · Adafruit SSD1306 · setCursor() · print() · display() · millis() · necessitat · estat"),
        _s("SA3", 4, "PROVA PRÀCTICA T1 (individual)",
           "Muntar i programar tot sol la llum de seguretat intel·ligent · Documentar el procés",
           "sensor→actuador · llindar · funció · INPUT_PULLUP · quadern tècnic",
           prova=True),
    ],
    2: [
        _s("SA4", 1, "El servomotor i el motor DC (la base del braç)",
           "Controlar l'angle d'un servo amb un potenciòmetre i centrar els 4 servos del braç (pas 0) · "
           "Fer girar un motor endavant i enrere amb un pont H",
           "Servo.h · attach() · write(angle) · map() · pas 0 · pont H (L298N) · IN1/IN2 · ENA · massa comuna",
           practiques="① El servo amb potenciòmetre (dilluns) · ② Motor DC i pont H, passos 1-3 (dimarts)",
           dates=("11-01", "12-01"),
           davant=[
               L("PREDIU: què farà el servo de la base en girar el potenciòmetre? On apuntarà amb el "
                 "potenciòmetre al 0 i al 1023?", 2),
               D("Esquema: servo de la base (senyal al pin 9, 5V, GND) i potenciòmetre (pota del mig a A0)", 38),
               L("Rang d'angles de write(): de ______ a ______ graus. Quina funció reescala 0-1023 → 0-180?", 1),
               L("Com sap un servo on s'ha d'aturar? Quin és el concepte nou més important d'avui?", 2),
               T("Pas 0 del taller: marca-ho quan estigui fet (un servo cada vegada, amb write(90))",
                 ["Servo", "A 90°", "Etiquetat"],
                 [["Base", "", ""], ["Esquerre", "", ""], ["Dret", "", ""], ["Pinça", "", ""]]),
           ],
           darrere=[
               T("Pont H: canvia IN1 i IN2 i apunta què fa el motor (mai tots dos HIGH!)",
                 ["IN1", "IN2", "Què fa el motor"],
                 [["HIGH", "LOW", ""], ["LOW", "HIGH", ""], ["LOW", "LOW", ""]]),
               L("Com es regula la velocitat del motor? Per quin pin?", 1),
               L("Per què cal un pont H (driver) per moure un motor? Per què han d'estar units el GND de "
                 "les piles i el de l'Arduino?", 2),
           ]),
        _s("SA4", 2, "Del sensor al braç (+ pinça)",
           "Fer que el braç reaccioni a un objecte amb l'ultrasons · Muntar i calibrar la pinça (blocs C-D) "
           "i començar l'estructura central (bloc E)",
           "ultrasons · mesuraDistancia() · return · percepció→acció · llindar · calibratge · angles límit",
           practiques="③ Del sensor al braç · taller de la ② (blocs C-D) i bloc E",
           dates=("18-01", "19-01"),
           davant=[
               L("PREDIU: mirant només el loop(), què farà el braç amb la mà a 10 cm? I a 30 cm?", 2),
               D("Esquema: servos de la base (9) i la pinça (11) amb el portapiles; ultrasons TRIG al 7 i "
                 "ECHO al 8. Marca la massa comuna", 42),
               T("Mesura-ho amb el Serial Plotter obert",
                 ["Objecte a", "Distància mesurada", "Què fa el braç"],
                 [["5 cm", "", ""], ["15 cm (llindar)", "", ""], ["30 cm", "", ""]]),
               L("Com sap el braç a quina distància és un objecte? (pensa en el ratpenat)", 2),
           ],
           darrere=[
               L("Què és la massa comuna i per què és important?", 2),
               L("Què fa el braç quan l'objecte és just a 15 cm? Per què?", 2),
               T("Taller C-D: angles límit del calibratge (Pràctica 2 · passa'ls al formulari)",
                 ["Servo", "Mínim (°)", "Màxim (°)"],
                 [["Pinça (tancada / oberta)", "", ""], ["Esquerre", "", ""], ["Dret", "", ""]]),
           ]),
        _s("SA4", 3, "Producte: el braç amb potenciòmetres",
           "Controlar les 4 articulacions dins del seu rang segur · Acabar el muntatge i el cablatge · "
           "Defensar el braç en 1 minut",
           "rang segur · angles límit · zona morta · funcions amb paràmetres · cablatge · defensa",
           practiques="④ El braç amb potenciòmetres + Entrega final",
           dates=("25-01", "26-01"),
           davant=[
               L("Pseudocodi del control d'UNA articulació (3-5 línies): què llegeixes, com ho converteixes "
                 "i què fas amb el servo", 4),
               T("Cablatge definitiu i angles límit (posa'ls a les constants _MIN i _MAX)",
                 ["Articulació", "Pin servo", "Potenciòmetre", "Mínim (°)", "Màxim (°)"],
                 [["Base", "", "", "", ""], ["Esquerre", "", "", "", ""],
                  ["Dret", "", "", "", ""], ["Pinça", "", "", "", ""]]),
               L("Com has trobat els angles límit i com saps que cap servo no força el topall?", 2),
           ],
           darrere=[
               L("Zona morta triada: ______ °. Què passa amb ZONA_MORTA = 0? Per què has triat aquest valor?", 2),
               L("Defensa d'1 minut: com funciona el braç i UNA decisió tècnica justificada", 3),
           ]),
        _s("SA5", 1, "Primers passos amb MicroPython",
           "Escriure el primer programa en Python · Fer un selector d'articulació amb pantalla i botons",
           "from microbit import * · display.show() · llista · índex · indentació · was_pressed()",
           practiques="① El selector d'articulació",
           dates=("01-02", "02-02"),
           davant=[
               L("PREDIU: quina lletra surt en engegar? I si prems B cinc vegades?", 2),
               L("Diferència entre display.show() i display.scroll()", 2),
               L("Per què ARTICULACIONS[0] és \"B\" i no \"E\"?", 2),
               L("Per què el programa fa servir was_pressed() i no is_pressed()?", 2),
           ],
           darrere=[
               L("Per què la indentació és important en Python? Què la substitueix a C++?", 2),
               L("Com tries una articulació amb només dos botons? Explica-ho amb les teves paraules", 2),
           ]),
        _s("SA5", 2, "La inclinació com a gest",
           "Llegir l'acceleròmetre i triar un llindar (dilluns) · Fer que el braç obeeixi ordres de text "
           "pel Monitor sèrie (dimarts)",
           "acceleròmetre · get_x()/get_y() · llindar · Serial · ordre · protocol d'ordres",
           practiques="② La inclinació com a gest (dilluns) · ③ El braç obeeix ordres (dimarts)",
           dates=("08-02", "09-02"),
           davant=[
               L("PREDIU: quant valdran x i y amb la placa plana sobre la taula? I de cantell?", 2),
               T("Valors de l'acceleròmetre",
                 ["Posició de la placa", "x", "y"],
                 [["Plana", "", ""], ["Inclinada a la dreta", "", ""], ["Inclinada endavant", "", ""]]),
               L("Llindar triat: ______. Per què no és 0?", 2),
               L("Com converteixes un gest de la mà en una ordre? Quin és el concepte nou més important?", 2),
           ],
           darrere=[
               L("PREDIU: si escrius B+ deu vegades, quants graus es mou la base? I amb b+ (minúscula)? I amb X?", 2),
               T("Dona-li ordres pel Monitor sèrie",
                 ["Ordre", "Què fa el braç"],
                 [["B+", ""], ["B-", ""], ["P", ""], ["", ""]]),
               L("Què és el protocol d'ordres i per què ha de ser el mateix a la micro:bit i a l'Arduino?", 2),
           ]),
        _s("SA5", 3, "Ràdio: el comandament del braç",
           "Moure el braç per ràdio amb el comandament i el pont cap a l'Arduino · Comparar C++ i Python",
           "radio.on() · radio.config(group) · send() · receive() · pont P1→D0 · protocol d'ordres",
           practiques="④ Ràdio: el comandament del braç + Entrega final",
           dates=("15-02", "16-02"),
           davant=[
               L("Pseudocodi del comandament (3-5 línies)", 4),
               L("PREDIU: la teva placa té GRUP = 10 i la del company GRUP = 12. Què passa quan inclines la teva?", 2),
               L("Què han de compartir les dues plaques per «sentir-se»? I què ha de ser diferent del dels companys?", 2),
               L("Instrucció que envia: ____________________   ·   Instrucció que rep: ____________________", 1),
               D("Esquema del pont: la micro:bit que rep (P1) → D0 de l'Arduino del braç, amb GND comú", 28),
           ],
           darrere=[
               T("El mateix protocol, dos llenguatges: completa la columna de Python",
                 ["Aspecte", "Arduino (C/C++)", "micro:bit (Python)"],
                 [["Estructura", "setup() / loop()", ""], ["Final d'instrucció", ";", ""],
                  ["Blocs de codi", "{ }", ""], ["Declarar una variable", "int aBase = 90;", ""],
                  ["Comparar un text", "if (ordre == \"B+\")", ""], ["Mostrar un valor", "Serial.println(x)", ""]]),
           ]),
        _s("SA6", 1, "Llaç obert, llaç tancat i homing",
           "Distingir llaç obert de llaç tancat · Fer el homing del braç amb un final de carrera",
           "consigna · realimentació · llaç obert/tancat · final de carrera · homing · diagrama de blocs",
           practiques="① El homing del braç · taller: sensor de col·lisió a la base",
           dates=("22-02", "23-02"),
           davant=[
               L("PREDIU: si has muntat el final de carrera a 30°, en quin mode la base l'acabarà tocant? I si fos a 15°?", 2),
               L("Zero real de la teva base (a quants graus ha tocat en mode tancat): ______ °", 1),
               L("Diferència principal entre llaç obert i llaç tancat", 2),
               D("Diagrama de blocs del teu braç: consigna → comparador (error) → controlador → actuador → "
                 "sistema, i el sensor que realimenta", 50),
           ],
           darrere=[
               T("El teu braç com a sistema de control",
                 ["Bloc", "Al meu braç és…"],
                 [["Consigna", ""], ["Controlador", ""], ["Actuador", ""], ["Sensor", ""]]),
               L("Què és la realimentació en un sistema de control? Com sap el braç on és quan s'engega?", 2),
           ]),
        _s("SA6", 2, "Histèresi: la pinça automàtica",
           "Fer una pinça que no faci «clic-clic» · Entendre per què calen dos llindars · Deixar els angles "
           "límit definitius",
           "control tot/res · histèresi · dos llindars · memòria (estat) · Serial Plotter · angles límit",
           practiques="② La pinça automàtica · taller: angles límit i cablatge",
           dates=("01-03", "02-03"),
           davant=[
               L("PREDIU: acostes la mà de 20 cm a 3 cm i després l'allunyes. A quina distància es tanca la "
                 "pinça? A quina s'obre? I amb la mà quieta a 8 cm?", 3),
               L("Llindars del codi: es tanca a ______ cm  ·  s'obre a ______ cm", 1),
               D("Dibuixa el cicle d'histèresi: distància (eix X) → pinça oberta/tancada (eix Y), amb els "
                 "dos llindars i fletxes", 45),
               L("Què passaria sense histèresi (amb un sol llindar)? Què has vist en treure-la?", 2),
           ],
           darrere=[
               L("Per què serveix la histèresi? Posa un exemple de la vida real (termòstat, nevera…)", 2),
               T("Taller: angles límit definitius de cada servo",
                 ["Servo", "Mínim (°)", "Màxim (°)"],
                 [["Base", "", ""], ["Esquerre", "", ""], ["Dret", "", ""], ["Pinça", "", ""]]),
           ]),
        _s("SA6", 3, "Màquina d'estats del braç + tancament del producte",
           "Organitzar el braç en estats (repòs, manual, replay, emergència) · Programar sense bloquejar · "
           "El comandament mana · Defensa de 2-3'",
           "enum · switch · estats · transicions · millis() · emergència",
           practiques="③ La màquina d'estats del braç + Entrega final",
           dates=("08-03", "09-03"),
           davant=[
               D("Diagrama d'estats: REPÒS, MANUAL, REPLAY i EMERGÈNCIA (un cercle per estat) i les fletxes "
                 "amb el que les provoca", 58),
               L("Una línia per fletxa: ESTAT → ESTAT quan …", 4),
               L("PREDIU: toques el sensor de col·lisió a mig replay. Què fa el braç? I si el deixes anar "
                 "però no prems A?", 2),
           ],
           darrere=[
               L("Per què la comprovació de l'emergència va abans del switch i no dins d'un case?", 2),
               T("Producte: el comandament mana",
                 ["Ordre", "Quin canvi d'estat fa"],
                 [["A", ""], ["R", ""], ["G", ""]]),
               L("Defensa de 2-3': UNA decisió tècnica justificada (per què aquests llindars? per què aquests estats?)", 2),
           ]),
        _s("SA6", 4, "PROVA PRÀCTICA T2 (individual)",
           "Dilluns, Part A: la pinça amb histèresi · Dimarts, Part B: el comandament de micro:bit, en solitari",
           "histèresi · màquina d'estats · micro:bit · quadern consultable",
           prova=True, dates=("15-03", "16-03")),
    ],
    3: [
        _s("Rover", 0, "Sessió 0 de muntatge",
           "Muntar el xassís, els motors i la roda boja · Cablejar el L298N i els sensors · Fer el test de fum",
           "xassís · motoreductor · roda boja · pont H (L298N) · massa comuna · test de fum",
           muntatge=True),
        _s("SA7", 1, "Moviment i cinemàtica diferencial",
           "Ajustar els pins del robot · Programar endavant, gir i aturada · Entendre per què gira",
           "cinemàtica diferencial · velocitat de roda · gir · calibratge"),
        _s("SA7", 2, "Trajectòries i evitar obstacles",
           "1a hora: recórrer un quadrat i calibrar el gir de 90° · 2a hora: programar el robot amb "
           "ultrasons perquè percebi, decideixi i actuï",
           "trajectòria · control per temps · error de trajectòria · ultrasons · llaç tancat · "
           "percepció-decisió-acció"),
        _s("SA7", 3, "Seguidor de línia + repte de pista",
           "Calibrar els sensors IR · Completar la pista de manera autònoma · Mesurar temps i iterar",
           "sensors IR · seguidor de línia · llindar · correcció proporcional · iteració"),
        _s("SA8", 1, "Telemetria i IoT: el robot que informa",
           "1a hora: enviar dades per ràdio, rebre-les i registrar-les · 2a hora: auditar les dades i els "
           "riscos d'un producte IoT i defensar l'informe",
           "telemetria · ràdio · group · port sèrie · IoT · dispositiu-xarxa-núvol-app · privacitat · RGPD"),
        _s("SA8", 2, "Introducció a la IA: de les regles a l'aprenentatge",
           "Classificar gestos amb regles · Entrenar un model amb exemples · Reflexionar sobre el biaix",
           "regles · aprenentatge automàtic (ML) · classificador · entrenament · biaix"),
        _s("SA9", 1, "Projecte: idear",
           "Triar el meu repte i els requisits · Fer l'esbós i el taulell (etiquetes PLA/MAQ/PROG/DOC)",
           "repte · requisits mínims · esbós · planificació àgil · etiquetes · kanban"),
        _s("SA9", 2, "Projecte: prototipar",
           "Muntar el prototip mínim viable · Escriure el primer codi partint de l'esquelet",
           "prototip mínim viable (MVP) · esquelet de codi · codi modular · integració"),
        _s("SA9", 3, "Projecte: provar i millorar",
           "Provar el sistema · Registrar els errors · Iterar la millora i avançar el dossier",
           "proves sistemàtiques · registre d'errors · iteració · code review · DEPURA"),
        _s("SA9", 4, "Projecte: comunicar (defensa) i tancament del curs",
           "Tancar el dossier tècnic · Defensar el projecte a la mostra amb demostració · Coavaluar · "
           "Escriure la RETROSPECTIVA DE CURS (última entrada del quadern)",
           "dossier tècnic · defensa oral · mostra · coavaluació · retrospectiva de curs"),
        _s("SA9", 5, "PROVA PRÀCTICA T3 (individual)",
           "Demostrar tot sol el robot a la pista (per torns) · Fer la part de micro:bit a la taula · "
           "Desmuntar i retornar el material als kits (15' finals)",
           "recorregut · obstacle · telemetria · estacions rotatives · desmuntatge · quadern consultable",
           prova=True),
    ],
}

# Prova pràctica de cada trimestre (Avaluació/Prova_practica_Tn.md).
PROVES = {
    1: {"titol": "Llum de seguretat intel·ligent",
        "material": "Arduino UNO · protoboard · LDR + 10 kΩ · LED + 220 Ω · polsador · brunzidor · cables",
        "reflexio_final": False},
    2: {"titol": "La pinça intel·ligent + el comandament del braç",
        "material": "Arduino UNO · el teu braç MeArm (o un servo solt fent de pinça) · ultrasons HC-SR04 · "
                    "LED + 220 Ω · 2 micro:bit",
        "lliurament": "Deixa-hi el diagrama de blocs de la pinça (Part A) i la taula d'una ordre "
                      "enviada/rebuda (Part B)",
        "reflexio_final": False},
    3: {"titol": "Robot autònom + sistema connectat",
        "material": "Robot mòbil (el rover del curs, o Imagina 3dBot) · pista de proves · micro:bit",
        "reflexio_final": True},
}

# Situacions d'aprenentatge de cada trimestre (per a portada i índex).
SA_TRIMESTRE = {
    1: [("SA1", "Què és un robot?"), ("SA2", "Sortides digitals i PWM"),
        ("SA3", "Entrades i sensors")],
    2: [("SA4", "Moviment: servos, motors i ponts H"), ("SA5", "micro:bit i MicroPython"),
        ("SA6", "Sistemes de control")],
    3: [("SA7", "Robòtica mòbil"), ("SA8", "IoT i IA"),
        ("SA9", "Repte final integrador")],
}
