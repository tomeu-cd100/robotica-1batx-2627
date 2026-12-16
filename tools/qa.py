#!/usr/bin/env python3
"""QA automàtic del material i del web generat.

Comprova (i falla amb exit != 0 si troba res):
  1. Enllaços i imatges locals del web generat (web/**/*.html) que apunten
     a fitxers inexistents.
  2. Cobertura de cada SA: que hi hagi guia docent, fitxa base, fitxa
     ampliada, checklists, README, esquemes/connexions (SA1-SA8) i el
     repte + solucionari corresponent (SA1-SA8).
  3. Coherència horària: la taula de `08_Sequenciacio_temporal_anual.md`
     ha de sumar les hores del subtotal declarat.
  4. Sintaxi de tots els `.py` d'alumnat (py_compile; no s'executen).
  5. Quadern tècnic: les sessions de `web/_generador/quadern_sessions.py`
     quadren amb el quadre d'hores (doc 08) i amb els títols de sessió de
     les guies docents; avisa si falten els PDF generats.
  6. Ordre de l'itinerari: cap pàgina de SA sense clau a DOC_ORDRE_CLAUS.
  7. PII: cap adreça de correu als fitxers versionats .md/.js/.py/.html
     (allowlist per als correus de coautoria; el del docent només avisa).
  8. PDF committats: capçalera %PDF-, mida > 1 KB, ≥ 1 pàgina real i marca
     de sincronia amb la font (.md editat sense regenerar el PDF = error).
  9. Mojibake: cap seqüència «Ã», «â€», «Â·» als .md versionats.
 10. Sintaxi dels `.py` del solucionari (Reptes/**), com el punt 4.
 11. Enllaços externs (OPT-IN amb QA_ENLLACOS_EXTERNS=1: depèn de la xarxa;
     mai no bloqueja el CI — els caiguts surten com a avís).
 13. Pàgines de pràctica: cada sketch d'alumnat té la seva EXPLICACIO.md
     (pàgina de pràctica a la web) i no queda cap sketch *_BASTIDA solt.
 14. Projectes trimestrals: cada projecte de generar.PROJECTES té la seva
     portada a Classes/00_General i la portada enllaça el seu dossier.
 18. Format «passos autònoms»: les pràctiques de PRACTIQUES_NOU_FORMAT i les
     portades de SA_NOU_FORMAT segueixen docs/plantilles/ (capçalera, passos,
     últim pas «Respon i envia» amb Classroom, teoria plegada, fites 🚩, entrega final).
 15. Codi incrustat als solucionaris: cada desplegable «Desplega el codi
     complet (<code>fitxer</code>…)» ha de ser una còpia exacta del fitxer
     de Classes/Solucionari/codi/ (si el sketch canvia, cal actualitzar
     el bloc del .md).

Abans de res (punt 0) comprova que els paquets del generador (markdown,
pygments) estan instal·lats: sense ells els punts 6 i 8 petarien a mig camí.

Ús:  py tools/qa.py          (cal haver generat el web abans per al punt 1;
                              si web/ no té HTML, el punt 1 s'omet amb avís)
"""
from __future__ import annotations

import html.parser
import importlib.util
import os
import py_compile
import re
import subprocess
import sys
import urllib.parse
from pathlib import Path

# Consola Windows amb cp1252: força UTF-8 per no petar amb accents/fletxes.
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

ARREL = Path(__file__).resolve().parent.parent
WEB = ARREL / "web"
errors: list[str] = []
avisos: list[str] = []


# --- 1 · Enllaços locals del web generat -----------------------------------
class Enllacos(html.parser.HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.refs: list[str] = []

    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        for at in ("href", "src"):
            v = d.get(at)
            if v:
                self.refs.append(v)


def comprova_enllacos_web() -> None:
    pagines = sorted(WEB.rglob("*.html"))
    if not pagines:
        avisos.append("web/ sense HTML: link-check omès (genera el web abans).")
        return
    trencats = 0
    for pag in pagines:
        p = Enllacos()
        p.feed(pag.read_text(encoding="utf-8", errors="replace"))
        for ref in p.refs:
            if ref.startswith(("http:", "https:", "mailto:", "data:", "#", "javascript:")):
                continue
            ruta = urllib.parse.unquote(ref.split("#", 1)[0].split("?", 1)[0])
            if not ruta:
                continue
            desti = (WEB / ruta) if ruta.startswith("/") else (pag.parent / ruta)
            try:
                desti = desti.resolve()
            except OSError:
                pass
            if not desti.exists():
                # Els PDF es generen amb generar_pdf.py: a CI corre sempre
                # abans del QA (error si falta); en local web/pdf/ pot estar
                # desactualitzat i només avisa.
                if "pdf/" in ref and not os.environ.get("CI"):
                    avisos.append(f"[pdf local desactualitzat] {pag.relative_to(WEB)} → {ref}")
                    continue
                errors.append(f"[enllaç] {pag.relative_to(WEB)} → {ref}")
                trencats += 1
    print(f"1) Enllaços del web: {len(pagines)} pàgines, {trencats} referències trencades.")


# --- 1b · Àncores dels .md (les que el generador degrada en silenci) --------
def comprova_ancores_md() -> None:
    """Enllaços `document.md#ancora` de la font que apunten a un títol que no
    existeix al document destí.

    Cal comprovar-ho **sobre els .md**, no sobre el web: el generador
    (`saneja_ancores()`) repara o degrada aquestes àncores en publicar, de
    manera que el check d'enllaços del web mai no en veurà cap de trencada —
    però a GitHub, que és superfície de lectura pública, continuen sent
    enllaços morts."""
    def slug(titol: str) -> str:
        """Slug a l'estil GitHub: minúscules, fora la puntuació, espais a '-'."""
        s = titol.strip().lower()
        s = re.sub(r"[`*_\[\]()]", "", s)
        s = re.sub(r"[^\w\s\-·]", "", s, flags=re.U).strip()
        return re.sub(r"[\s·]+", "-", s)

    def sense_accents(s: str) -> str:
        import unicodedata
        return "".join(c for c in unicodedata.normalize("NFD", s)
                       if unicodedata.category(c) != "Mn")

    mds = [p for p in ARREL.rglob("*.md")
           if not any(x in p.parts for x in (".git", "web", "node_modules"))]
    titols: dict[Path, set[str]] = {}
    for p in mds:
        vistos: set[str] = set()
        dins_codi = False
        for linia in p.read_text(encoding="utf-8", errors="replace").splitlines():
            if linia.lstrip().startswith("```"):
                dins_codi = not dins_codi
            elif not dins_codi and linia.startswith("#"):
                s = slug(linia.lstrip("#"))
                # Es guarden les dues variants: la de GitHub (conserva els
                # accents) i la del generador del web (slugify els treu). Les
                # dues són escriptures legítimes a la font.
                vistos.add(s)
                vistos.add(sense_accents(s))
                # GitHub conserva un guió inicial quan el títol comença amb
                # emoji («## 🆘 Pla B» → «#-pla-b»); el nostre slug l'elimina.
                if s.startswith("-"):
                    vistos.add(s.lstrip("-"))
                    vistos.add(sense_accents(s).lstrip("-"))
        titols[p.resolve()] = vistos

    morts = 0
    patro = re.compile(r"\]\(([^)\s]+\.md)#([^)\s]+)\)")
    for p in mds:
        for rel, frag in patro.findall(p.read_text(encoding="utf-8", errors="replace")):
            desti = (p.parent / urllib.parse.unquote(rel)).resolve()
            if desti not in titols:
                continue          # destí inexistent: ja ho diu un altre check
            if urllib.parse.unquote(frag).lower() in titols[desti]:
                continue
            errors.append(f"[àncora] {p.relative_to(ARREL)} → {rel}#{frag} "
                          f"(el títol no existeix al destí)")
            morts += 1
    print(f"1b) Àncores dels .md: {len(mds)} documents, {morts} àncores mortes.")


# --- 2 · Cobertura de cada SA ------------------------------------------------
def comprova_cobertura_sa() -> None:
    fallats = 0
    for n in range(1, 10):
        sa = f"SA{n}"
        base = ARREL / "Classes" / sa
        esperats = [
            base / "README.md",
            base / f"{sa}_guia_docent.md",
            base / f"{sa}_fitxa_alumnat.md",
            base / f"{sa}_fitxa_ampliada.md",
            base / f"{sa}_checklist_docent.md",
            base / f"{sa}_checklist_alumnat.md",
            base / f"{sa}_questionari_conceptes.md",  # retrieval (pas «Consolida»)
            base / f"{sa}_exemple_resolt.md",          # model «jo ho faig»
        ]
        if n <= 8:
            esq = base / f"{sa}_esquemes_connexions.md"
            con = base / f"{sa}_connexions.md"
            if not esq.exists() and not con.exists():
                errors.append(f"[cobertura] {sa}: falta esquemes/connexions")
                fallats += 1
            esperats.append(ARREL / "Reptes" / f"Reptes_{sa}.md")
            sol = ARREL / "Reptes" / "Solucionari" / sa
            if not sol.is_dir():
                errors.append(f"[cobertura] {sa}: falta Reptes/Solucionari/{sa}/")
                fallats += 1
        for f in esperats:
            if not f.exists():
                errors.append(f"[cobertura] {sa}: falta {f.relative_to(ARREL)}")
                fallats += 1
    print(f"2) Cobertura SA1-SA9: {fallats} mancances.")


# --- 3 · Coherència horària --------------------------------------------------
def comprova_hores() -> None:
    doc = (ARREL / "Programació didàctica" / "08_Sequenciacio_temporal_anual.md")
    text = doc.read_text(encoding="utf-8")
    hores = [int(m.group(2)) for m in re.finditer(r"\|\s*SA(\d)\s*[*†‡]?\s*\|[^|]+\|\s*(\d+)\s*\|", text)]
    m = re.search(r"Subtotal SA\*\*\s*\|\s*\*\*(\d+)\s*h", text)
    if len(hores) != 9 or not m:
        errors.append(f"[hores] no s'ha pogut llegir la taula del doc 08 (files SA: {len(hores)})")
    else:
        suma, declarat = sum(hores), int(m.group(1))
        if suma != declarat:
            errors.append(f"[hores] la taula suma {suma} h però declara {declarat} h")
        # El total del curs ha de quadrar: subtotal de SA + sessions fora de SA
        # (proves en paper, sessió 0 del rover) + marge.
        extres = [int(h) for h in re.findall(
            r"^\|\s*\|\s*\|\s*\|\s*\*\*(?!Subtotal|Total)[^|]+\|\s*\*\*~?(\d+)\s*h\*\*", text, re.M)]
        tot = re.search(r"\*\*Total\*\*\s*\|\s*\*\*(\d+)\s*h", text)
        if not tot or declarat + sum(extres) != int(tot.group(1)):
            errors.append(f"[hores] el total no quadra: {declarat} h de SA + {extres} "
                          f"≠ {tot.group(1) if tot else '?'} h")
        print(f"3) Hores: {hores} → suma {suma} h (declarat {declarat} h).")


# --- 4 · Sintaxi dels .py d'alumnat ------------------------------------------
def comprova_python() -> None:
    fitxers = sorted((ARREL / "Classes").rglob("codi/**/*.py")) + \
              sorted((ARREL / "Classes").rglob("codi/*.py"))
    fallats = 0
    for f in sorted(set(fitxers)):
        try:
            py_compile.compile(str(f), doraise=True)
        except py_compile.PyCompileError as e:
            errors.append(f"[python] {f.relative_to(ARREL)}: {e.msg.splitlines()[0]}")
            fallats += 1
    print(f"4) Python d'alumnat: {len(set(fitxers))} fitxers, {fallats} amb errors de sintaxi.")


# --- 5 · Quadern tècnic: sincronitzat amb guies i quadre d'hores -------------
def comprova_quadern() -> None:
    sys.path.insert(0, str(ARREL / "web" / "_generador"))
    import quadern_sessions as q

    doc = (ARREL / "Programació didàctica" / "08_Sequenciacio_temporal_anual.md")
    text = doc.read_text(encoding="utf-8")
    hores = {f"SA{m.group(1)}": int(m.group(2)) for m in
             re.finditer(r"\|\s*SA(\d)\s*[*†‡]?\s*\|[^|]+\|\s*(\d+)\s*\|", text)}
    fallats = 0
    for t, sessions in q.SESSIONS.items():
        per_sa: dict[str, int] = {}
        for s in sessions:
            if not s.get("muntatge"):
                per_sa[s["sa"]] = per_sa.get(s["sa"], 0) + 1
        # Sessió 0 de muntatge (fora de cap SA): única, la primera del trimestre,
        # amb fila pròpia al doc 08 i el títol i les hores del dossier del rover.
        muntatge = [s for s in sessions if s.get("muntatge")]
        if t == 3 and not muntatge:
            errors.append("[quadern] T3: falta la sessió 0 de muntatge del rover")
            fallats += 1
        if muntatge:
            if muntatge != sessions[:1]:
                errors.append(f"[quadern] T{t}: la sessió 0 ha de ser exactament la primera")
                fallats += 1
            s = muntatge[0]
            fila = re.search(rf"\|\s*\*\*{re.escape(s['titol'])}[^|]*\|\s*\*\*(\d+) h\*\*", text)
            if not fila or int(fila.group(1)) != 2 * len(muntatge):
                errors.append(f"[quadern] «{s['titol']}»: el doc 08 no la declara amb 2 h")
                fallats += 1
            dossier = (ARREL / "Classes" / "00_General" /
                       "00_Projecte_T3_Rover.md").read_text(encoding="utf-8")
            if not re.search(rf"^## {re.escape(s['titol'])} \(2 h\)$", dossier, re.M):
                errors.append(f"[quadern] «{s['titol']}»: el títol no coincideix amb el dossier del rover")
                fallats += 1
        for sa, n in per_sa.items():
            if hores.get(sa) != n * 2:
                errors.append(f"[quadern] {sa}: {n} sessions ({n*2} h) però el "
                              f"doc 08 en declara {hores.get(sa)} h")
                fallats += 1
        if [s for s in sessions if s.get("prova")] != sessions[-1:]:
            errors.append(f"[quadern] T{t}: la sessió de prova ha de ser exactament l'última")
            fallats += 1
        # Títols coherents amb les guies docents (SA9 usa fases, no capçaleres SESSIÓ).
        for s in sessions:
            if s["sa"] == "SA9" or s.get("muntatge"):
                continue
            guia = (ARREL / "Classes" / s["sa"] /
                    f"{s['sa']}_guia_docent.md").read_text(encoding="utf-8")
            cap = re.search(rf"^## SESSIÓ {s['s']} \(2 h\) — (.+)$", guia, re.M)
            if not cap or cap.group(1).strip() != s["titol"]:
                errors.append(f"[quadern] {s['sa']} S{s['s']}: títol «{s['titol']}» "
                              f"no coincideix amb la guia docent")
                fallats += 1
    for t in q.SESSIONS:
        pdf = ARREL / "Classes" / "00_General" / "pdf" / f"Quadern_tecnic_T{t}.pdf"
        if not pdf.exists():
            avisos.append(f"[quadern] falta {pdf.relative_to(ARREL)} "
                          f"(genera'l amb generar_quadern_tecnic.py)")
    total = sum(len(s) for s in q.SESSIONS.values())
    print(f"5) Quadern tècnic: {total} sessions, {fallats} incoherències.")


# --- 6 · Ordre de l'itinerari: cap pàgina sense clau a DOC_ORDRE_CLAUS -------
def comprova_ordre_itinerari() -> None:
    """Cada pàgina d'una SA ha de tenir una clau a DOC_ORDRE_CLAUS; si no,
    cau al calaix de sastre del final de l'itinerari sense avisar. Reutilitza
    la llista real de generar.py per no desincronitzar-se."""
    classes = WEB / "classes"
    sa_dirs = sorted(d for d in classes.glob("sa*") if d.is_dir()) if classes.exists() else []
    if not sa_dirs:
        avisos.append("web/classes sense SA: check d'ordre omès (genera el web abans).")
        return
    sys.path.insert(0, str(ARREL / "web" / "_generador"))
    import generar as g
    claus = [k for k in g.DOC_ORDRE_CLAUS if k != "__codi__"]
    sense_clau = 0
    for d in sa_dirs:
        for pag in sorted(d.rglob("*.html")):
            rel = pag.relative_to(d)
            nom = pag.name.lower()
            # Salta portada i pàgines de codi (ordre propi via __codi__).
            if nom in ("index.html", "codi.html") or "codi" in rel.parts:
                continue
            ruta = str(rel).lower().replace(os.sep, "/")
            if not any(c in ruta for c in claus):
                errors.append(f"[ordre] {pag.relative_to(WEB)}: cap clau a "
                              f"DOC_ORDRE_CLAUS (cauria al final de l'itinerari; "
                              f"afegeix-ne una a generar.py)")
                sense_clau += 1
    print(f"6) Ordre itinerari: {len(sa_dirs)} SA, {sense_clau} pàgines sense clau d'ordre.")


# --- 7 · PII: cap adreça de correu als fitxers versionats --------------------
def fitxers_versionats(*patrons: str) -> list[Path]:
    """Fitxers sota control de versions que casen amb els patrons donats.
    core.quotepath=false + -z: rutes amb accents senceres, separades per NUL."""
    try:
        sortida = subprocess.run(
            ["git", "-c", "core.quotepath=false", "ls-files", "-z", "--", *patrons],
            cwd=ARREL, capture_output=True, check=True).stdout
    except (OSError, subprocess.CalledProcessError):
        avisos.append("git ls-files no disponible: checks sobre fitxers versionats omesos.")
        return []
    return [ARREL / p for p in sortida.decode("utf-8").split("\0") if p]


CORREU_RE = re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+")
CORREUS_PERMESOS = {"noreply@anthropic.com"}  # coautoria dels commits
# Partit en dos perquè aquest mateix fitxer no dispari el check.
CORREU_DOCENT = "tomeu@" + "conselldecent.com"


def comprova_pii() -> None:
    fitxers = fitxers_versionats("*.md", "*.js", "*.py", "*.html")
    fallats = 0
    for f in fitxers:
        if not f.exists():
            continue
        for num, linia in enumerate(
                f.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
            for m in CORREU_RE.finditer(linia):
                correu = m.group(0).rstrip(".")
                if correu in CORREUS_PERMESOS:
                    continue
                on = f"{f.relative_to(ARREL)}:{num}"
                if correu == CORREU_DOCENT:
                    avisos.append(f"[pii] {on}: correu del docent ({correu})")
                else:
                    errors.append(f"[pii] {on}: adreça de correu «{correu}»")
                    fallats += 1
    print(f"7) PII (correus): {len(fitxers)} fitxers, {fallats} adreces no permeses.")


# --- 8 · PDF committats: validesa forta + sincronia amb la font ---------------
def comprova_pdfs() -> None:
    sys.path.insert(0, str(ARREL / "web" / "_generador"))
    from generador.pdfutil import hash_font, llegeix_marca, num_pagines

    fitxers = fitxers_versionats("*.pdf")
    fallats = 0
    for f in fitxers:
        if not f.exists():
            errors.append(f"[pdf] {f.relative_to(ARREL)}: versionat però absent del disc")
            fallats += 1
            continue
        with f.open("rb") as fh:
            capçalera = fh.read(5)
        mida = f.stat().st_size
        if capçalera != b"%PDF-":
            errors.append(f"[pdf] {f.relative_to(ARREL)}: no comença per %PDF-")
            fallats += 1
        elif mida <= 1024:
            errors.append(f"[pdf] {f.relative_to(ARREL)}: només {mida} B (≤ 1 KB)")
            fallats += 1
        elif num_pagines(f) < 1:
            errors.append(f"[pdf] {f.relative_to(ARREL)}: 0 pàgines (render "
                          f"truncat de Chrome? regenera'l)")
            fallats += 1

    # Sincronia font ↔ PDF: cada full imprimible i quadern porta una marca
    # amb el hash de la seva font. Si la font ha canviat sense regenerar el
    # PDF, error; si el PDF encara no té marca (anterior al sistema), avís.
    import generar_fulls_imprimibles as gfi

    parelles: list[tuple[Path, Path]] = []
    for rel, _ in gfi.TARGETS:
        md = ARREL / "Classes" / rel
        parelles.append((md, md.parent / "pdf" / (md.stem + ".pdf")))
    for rel in gfi.RAW_HTML:
        src = ARREL / "Classes" / rel
        parelles.append((src, ARREL / "Classes" / "00_General" / "pdf" /
                         (src.stem + ".pdf")))
    quadern_py = ARREL / "web" / "_generador" / "quadern_sessions.py"
    for pdf in sorted((ARREL / "Classes" / "00_General" / "pdf")
                      .glob("Quadern_tecnic_T*.pdf")):
        parelles.append((quadern_py, pdf))

    desfasats = 0
    for font, pdf in parelles:
        if not font.exists() or not pdf.exists():
            continue  # l'absència ja l'informen altres checks
        marca = llegeix_marca(pdf)
        if marca is None:
            avisos.append(f"[pdf-sync] {pdf.relative_to(ARREL)}: sense marca de "
                          f"sincronia (regenera'l per activar-la)")
        elif marca != hash_font(font.read_text(encoding="utf-8")):
            errors.append(f"[pdf-sync] {pdf.relative_to(ARREL)}: la font "
                          f"{font.relative_to(ARREL)} ha canviat després de "
                          f"generar el PDF (regenera'l)")
            desfasats += 1
    print(f"8) PDF versionats: {len(fitxers)} fitxers, {fallats} invàlids, "
          f"{desfasats} desfasats de la font.")


# --- 9 · Mojibake als .md versionats ------------------------------------------
SEQ_MOJIBAKE = ("Ã", "â€", "Â·")  # «Ã», «â€», «Â·»


def comprova_mojibake() -> None:
    fitxers = fitxers_versionats("*.md")
    fallats = 0
    for f in fitxers:
        if not f.exists():
            continue
        for num, linia in enumerate(
                f.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
            seqs = [s for s in SEQ_MOJIBAKE if s in linia]
            if seqs:
                errors.append(f"[mojibake] {f.relative_to(ARREL)}:{num}: "
                              f"conté {', '.join('«' + s + '»' for s in seqs)}")
                fallats += 1
    print(f"9) Mojibake: {len(fitxers)} .md, {fallats} línies sospitoses.")


# --- 10 · Sintaxi dels .py del solucionari (Reptes/**) ------------------------
def comprova_python_reptes() -> None:
    fitxers = sorted((ARREL / "Reptes").rglob("*.py"))
    fallats = 0
    for f in fitxers:
        try:
            py_compile.compile(str(f), doraise=True)
        except py_compile.PyCompileError as e:
            errors.append(f"[python-reptes] {f.relative_to(ARREL)}: {e.msg.splitlines()[0]}")
            fallats += 1
    print(f"10) Python del solucionari: {len(fitxers)} fitxers, {fallats} amb errors de sintaxi.")


# --- 12 · Bloc «Què has d'entregar» de cada SA -------------------------------
def comprova_lliurables() -> None:
    """El README de cada SA té el bloc «📦 Què has d'entregar» sincronitzat
    amb les sessions reals de quadern_sessions.py (files S-n, fila de prova,
    files ⭐ sempre, 📓 fora de SA2-SA3 i 🤖 a SA2-SA9)."""
    sys.path.insert(0, str(ARREL / "web" / "_generador"))
    import quadern_sessions as q

    sessions_sa: dict[str, int] = {}
    prova_sa: dict[str, int] = {}
    for sessions in q.SESSIONS.values():
        for s in sessions:
            sessions_sa[s["sa"]] = sessions_sa.get(s["sa"], 0) + 1
            if s.get("prova"):
                prova_sa[s["sa"]] = s["s"]

    fallats = 0
    for n in range(1, 10):
        sa = f"SA{n}"
        text = (ARREL / "Classes" / sa / "README.md").read_text(encoding="utf-8")
        m = re.search(r"^## 📦 Què has d'entregar\n(.*?)(?=^## |\Z)",
                      text, re.M | re.S)
        if not m:
            errors.append(f"[lliurables] {sa}: falta el bloc «📦 Què has d'entregar» al README")
            fallats += 1
            continue
        bloc = m.group(1)
        files_s = re.findall(r"^\|\s*S(\d+)\s*\|", bloc, re.M)
        if len(files_s) != sessions_sa.get(sa, 0):
            errors.append(f"[lliurables] {sa}: {len(files_s)} files de sessió "
                          f"però la SA té {sessions_sa.get(sa, 0)} sessions")
            fallats += 1
        if sa in prova_sa:
            fila = re.search(rf"^\|\s*S{prova_sa[sa]}\s*\|(.*)$", bloc, re.M)
            if not fila or "Prova pràctica" not in fila.group(1):
                errors.append(f"[lliurables] {sa}: la fila S{prova_sa[sa]} "
                              f"ha de contenir «Prova pràctica»")
                fallats += 1
        # SA2-SA3: el quadern són els formularis, sense fila 📓. Des de la SA4 el
        # quadern imprès del T2/T3 es manté (decisió del docent, 3-11-2026).
        quadern_paper = te_quadern_paper(n)
        for icona, cal in (("⭐", True), ("📓", quadern_paper), ("🤖", n >= 2)):
            te = bool(re.search(rf"^\|\s*{icona}\s*\|", bloc, re.M))
            if cal and not te:
                errors.append(f"[lliurables] {sa}: falta la fila {icona}")
                fallats += 1
            elif not cal and te:
                errors.append(f"[lliurables] {sa}: la fila {icona} no hi va (🤖 no a SA1; 📓 no a SA2-SA3)")
                fallats += 1
    print(f"12) Lliurables per SA: 9 README, {fallats} incoherències.")


# --- 13 · Pàgines de pràctica: cada sketch d'alumnat té la seva explicació ---
def comprova_explicacions() -> None:
    """Cada sketch d'alumnat (Classes/SAn/codi) ha de tenir l'explicació que
    el generador converteix en pàgina de pràctica: EXPLICACIO.md dins de la
    carpeta del sketch, o <nom>_EXPLICACIO.md al costat si és un fitxer solt.
    També vigila que no reapareguin sketches *_BASTIDA: les bastides viuen
    fusionades a la secció «Si t'encalles» de la pràctica base."""
    total = 0
    fallats = 0
    for sa_dir in sorted((ARREL / "Classes").glob("SA*")):
        codi = sa_dir / "codi"
        if not codi.exists():
            continue
        for f in sorted(codi.rglob("*")):
            if f.suffix.lower() not in {".ino", ".py"} or "__pycache__" in f.parts:
                continue
            rel = f.relative_to(ARREL)
            if "_BASTIDA" in f.stem:
                errors.append(f"[explicacions] {rel}: sketch _BASTIDA solt "
                              f"(fusiona'l a la secció «Si t'encalles» de la pràctica base)")
                fallats += 1
                continue
            if f.parent == codi:                      # fitxer solt (micro:bit)
                expl = f.with_name(f.stem + "_EXPLICACIO.md")
            elif f.stem == f.parent.name:             # fitxer principal del sketch
                expl = f.parent / "EXPLICACIO.md"
            else:
                continue                              # fitxer auxiliar (.h, etc.)
            total += 1
            if not expl.exists():
                errors.append(f"[explicacions] {rel}: falta {expl.name} "
                              f"(pàgina de pràctica sense explicació)")
                fallats += 1
    # Pont cap als reptes: cada pàgina de pràctica ha d'enllaçar el document
    # de reptes de la seva SA (si en té), perquè qui acaba abans tingui camí
    # natural cap al repte ⭐ (bloc «Has acabat abans?»).
    sense_pont = 0
    explicacions = sorted((ARREL / "Classes").glob("SA*/codi/**/*EXPLICACIO*.md"))
    for expl in explicacions:
        sa = expl.relative_to(ARREL / "Classes").parts[0]
        if not (ARREL / "Reptes" / f"Reptes_{sa}.md").exists():
            continue
        if f"Reptes_{sa}.md" not in expl.read_text(encoding="utf-8"):
            errors.append(f"[explicacions] {expl.relative_to(ARREL)}: sense "
                          f"enllaç a Reptes_{sa}.md (falta el bloc «Has acabat abans?»)")
            sense_pont += 1
    print(f"13) Pàgines de pràctica: {total} sketches, {fallats} sense explicació, "
          f"{sense_pont} sense pont als reptes.")


# --- 16 · Katas: un kata d'escriptura per sketch (SA2-SA8) -------------------
# SA amb els katas arxivats a docs/arxiu/ (fora de l'itinerari): el contracte
# no s'hi aplica. SA2 i SA3: 18-10-2026, l'alumnat no hi arribava (SA simplificades).
# SA4-SA6: 14-11-2026, el docent els treu del T2 i els guarda per a alumnat avançat.
KATAS_ARXIVATS = {2, 3, 4, 5, 6, 7, 8}   # SA7-SA8: 14-11-2026, com el T2


def comprova_katas() -> None:
    """Cada SA amb sketches donats (SA2-SA8) ha de tenir SAn_katas.md amb un
    kata per sketch (matching per id literal), i cada pàgina de pràctica ha
    de dur el ganxo «Kata primer» perquè l'alumnat escrigui abans de llegir.
    A més, cada SA ha de tenir SAn_katas_solucions.md (vista docent) amb la
    solució de cada kata, enllaçat des de la guia docent.
    Vegeu docs/superpowers/specs/2026-08-01-katas-programacio-design.md."""
    GANXO = "✍️ **Kata primer!**"
    sense_fitxer = 0
    sense_kata = 0
    sense_ganxo = 0
    total = 0
    sense_checklist = 0
    sense_fitxa_alumnat = 0
    sense_fitxer_sol = 0
    sense_solucio = 0
    sense_enllac_guia = 0
    sense_marca_minicheck = 0
    # Sessió del mini-check de cada SA: aquell dia el mini-check substitueix
    # el kata (00_Mini_checks_individuals.md és la font de veritat).
    minichecks = ARREL / "Classes" / "00_General" / "00_Mini_checks_individuals.md"
    sessio_minicheck: dict[int, int] = {}
    if not minichecks.exists():
        errors.append("[katas] falta Classes/00_General/00_Mini_checks_individuals.md "
                      "(sense ell no es pot vigilar la marca 🔁 dels katas)")
    if minichecks.exists():
        for sa_n, ses_n in re.findall(
                r"^## SA(\d) · Mini-check \(inici de la Sessió (\d)",
                minichecks.read_text(encoding="utf-8"), flags=re.M):
            sessio_minicheck[int(sa_n)] = int(ses_n)
    for n in range(2, 9):
        sa_dir = ARREL / "Classes" / f"SA{n}"
        codi = sa_dir / "codi"
        if not codi.exists():
            continue
        if n in KATAS_ARXIVATS:
            # Arxivats: el ganxo NO hi ha de ser (enllaçaria un fitxer mogut).
            for expl in sorted(codi.rglob("*EXPLICACIO*.md")):
                if GANXO in expl.read_text(encoding="utf-8"):
                    errors.append(f"[katas] {expl.relative_to(ARREL)}: duu el ganxo "
                                  f"«Kata primer» però els katas de SA{n} són arxivats")
            continue
        katas = sa_dir / f"SA{n}_katas.md"
        existeix = katas.exists()
        if not existeix:
            errors.append(f"[katas] falta Classes/SA{n}/SA{n}_katas.md")
            sense_fitxer += 1
            text = ""
        else:
            text = katas.read_text(encoding="utf-8")
        solucions = sa_dir / f"SA{n}_katas_solucions.md"
        sol_existeix = solucions.exists()
        if not sol_existeix:
            errors.append(f"[katas] falta Classes/SA{n}/SA{n}_katas_solucions.md")
            sense_fitxer_sol += 1
            sol_text = ""
        else:
            sol_text = solucions.read_text(encoding="utf-8")
        for f in sorted(codi.rglob("*")):
            if f.suffix.lower() not in {".ino", ".py"} or "__pycache__" in f.parts:
                continue
            if f.parent == codi:                      # fitxer solt (micro:bit)
                sketch_id = f.stem
            elif f.stem == f.parent.name:             # fitxer principal del sketch
                sketch_id = f.parent.name
            else:
                continue                              # fitxer auxiliar (.h, etc.)
            total += 1
            if existeix and f"`{sketch_id}`" not in text:
                errors.append(f"[katas] SA{n}_katas.md: falta el kata de "
                              f"`{sketch_id}`")
                sense_kata += 1
            if sol_existeix and f"`{sketch_id}`" not in sol_text:
                errors.append(f"[katas] SA{n}_katas_solucions.md: falta la "
                              f"solució de `{sketch_id}`")
                sense_solucio += 1
        for expl in sorted(codi.rglob("*EXPLICACIO*.md")):
            expl_text = expl.read_text(encoding="utf-8")
            ganxo_linia = next((l for l in expl_text.splitlines() if GANXO in l), None)
            if ganxo_linia is None:
                errors.append(f"[katas] {expl.relative_to(ARREL)}: sense el "
                              f"ganxo «Kata primer»")
                sense_ganxo += 1
            elif f"SA{n}_katas.md" not in ganxo_linia:
                errors.append(f"[katas] {expl.relative_to(ARREL)}: el ganxo «Kata "
                              f"primer» no enllaça SA{n}_katas.md")
                sense_ganxo += 1
        # (d) la checklist docent ha d'enllaçar SAn_katas.md, i la fitxa
        # d'alumnat ha de citar la rutina del kata, perquè el ritual no
        # depengui únicament que el docent el recordi.
        checklist = sa_dir / f"SA{n}_checklist_docent.md"
        if not checklist.exists() or f"SA{n}_katas.md" not in checklist.read_text(encoding="utf-8"):
            errors.append(f"[katas] SA{n}_checklist_docent.md: sense enllaç a "
                           f"SA{n}_katas.md")
            sense_checklist += 1
        fitxa_alumnat = sa_dir / f"SA{n}_fitxa_alumnat.md"
        if not fitxa_alumnat.exists() or "kata" not in fitxa_alumnat.read_text(encoding="utf-8").lower():
            errors.append(f"[katas] SA{n}_fitxa_alumnat.md: no esmenta el kata")
            sense_fitxa_alumnat += 1
        # (f) el kata que cau el dia del mini-check ha de dur la marca 🔁: el
        # mini-check el substitueix (mateix múscul), i el fitxer de katas el
        # llegeix també l'alumnat pel seu compte.
        if existeix and n in sessio_minicheck:
            ses = sessio_minicheck[n]
            for bloc in re.split(r"^## (?=Kata)", text, flags=re.M)[1:]:
                cap = bloc.splitlines()[0]
                # «Sessió 3» però també «Sessions 2-3»: cal mirar TOTS els
                # números del rang, no només el primer.
                m_ses = re.search(r"Sessi(?:ó|ons)\s+([0-9](?:\s*-\s*[0-9])?)", cap)
                if not m_ses or str(ses) not in re.findall(r"[0-9]", m_ses.group(1)):
                    continue
                # La marca ha de ser a la capçalera del kata (abans del primer
                # camp en negreta), no perduda enmig de les pistes.
                cos = re.split(r"^\*\*", bloc, maxsplit=1, flags=re.M)[0]
                if "🔁" not in cos:
                    kata_id = re.search(r"`([^`]+)`", cap)
                    errors.append(
                        f"[katas] SA{n}_katas.md: el kata "
                        f"`{kata_id.group(1) if kata_id else cap.strip()}` cau el dia "
                        f"del mini-check (S{ses}) i no duu la marca 🔁 de substitució")
                    sense_marca_minicheck += 1

        # (e) la guia docent ha d'enllaçar les solucions dels katas, perquè el
        # docent les tingui a mà per a la posada en comú.
        guia = sa_dir / f"SA{n}_guia_docent.md"
        if not guia.exists() or f"SA{n}_katas_solucions.md" not in guia.read_text(encoding="utf-8"):
            errors.append(f"[katas] SA{n}_guia_docent.md: sense enllaç a "
                          f"SA{n}_katas_solucions.md")
            sense_enllac_guia += 1
    print(f"16) Katas: {total} sketches SA2-SA8, {sense_fitxer} SA sense fitxer, "
          f"{sense_kata} sense kata, {sense_ganxo} explicacions sense ganxo, "
          f"{sense_checklist} checklists sense enllaç, "
          f"{sense_fitxa_alumnat} fitxes sense esment; solucions: "
          f"{sense_fitxer_sol} SA sense fitxer, {sense_solucio} katas sense "
          f"solució, {sense_enllac_guia} guies sense enllaç; "
          f"{sense_marca_minicheck} katas del dia del mini-check sense marca 🔁.")


# --- 17 · El quadern tècnic s'avalua sempre amb la mateixa rúbrica ---------
def comprova_rubrica_quadern() -> None:
    """Al mapa d'avaluació de cada guia docent, la fila del quadern tècnic ha
    d'anar amb R4 (documentació): és el que diuen les fitxes d'alumnat, les
    checklists i el pla de recuperació del doc 06. SA2-SA4 havien quedat amb
    R1 (codi), i el mateix instrument no pot dependre de la SA."""
    dolentes = 0
    revisades = 0
    for n in range(1, 10):
        guia = ARREL / "Classes" / f"SA{n}" / f"SA{n}_guia_docent.md"
        if not guia.exists():
            continue
        for linia in guia.read_text(encoding="utf-8").splitlines():
            if not re.match(r"\|\s*\*{0,2}Quadern", linia):
                continue
            revisades += 1
            # La columna de rúbrica és la que cita R1-R5 (algunes guies duen
            # una columna extra d'obligatorietat al final).
            cel = [c.strip() for c in linia.split("|") if c.strip()]
            rubrica = next((c for c in reversed(cel) if re.search(r"\bR[1-5]\b", c)), "")
            if "R4" not in rubrica:
                errors.append(f"[rúbriques] SA{n}_guia_docent.md: el quadern tècnic "
                              f"s'avalua amb «{rubrica or '(cap rúbrica)'}» i no amb R4")
                dolentes += 1
    print(f"17) Rúbrica del quadern: {revisades} files revisades, {dolentes} sense R4.")


# --- 14 · Projectes trimestrals: portada present i enllaçant el dossier -----
def comprova_projectes_trimestrals() -> None:
    """Cada projecte trimestral (generar.PROJECTES) ha de tenir portada a
    Classes/00_General i la portada ha d'enllaçar el seu dossier (si no, la
    secció del web queda sense pàgina d'entrada o sense camí cap al dossier)."""
    sys.path.insert(0, str(ARREL / "web" / "_generador"))
    import generar as g

    base = ARREL / "Classes" / "00_General"
    fallats = 0
    for pr in g.PROJECTES:
        portada = base / pr["portada"]
        if not portada.exists():
            errors.append(f"[projectes] falta la portada {pr['portada']}")
            fallats += 1
            continue
        text = portada.read_text(encoding="utf-8")
        if pr["dossier"] not in text:
            errors.append(f"[projectes] {pr['portada']} no enllaça el dossier {pr['dossier']}")
            fallats += 1
    print(f"14) Projectes trimestrals: {len(g.PROJECTES)} portades, {fallats} incoherències.")


# --- 15 · Codi incrustat als solucionaris sincronitzat amb el fitxer font ----
RE_CODI_INCRUSTAT = re.compile(
    r"<summary>Desplega el codi complet \(<code>([^<]+)</code>[^<]*</summary>\s*"
    r"\n```\w*\n(.*?)\n```", re.S)


def comprova_codi_incrustat() -> None:
    """Els solucionaris incrusten el codi complet dels robots trimestrals en
    un <details> perquè es pugui llegir sense sortir de la pàgina. El fitxer
    de veritat és el de Classes/Solucionari/codi/ (el compila el CI): si els
    dos divergeixen, la web ensenyaria un codi que no és el provat."""
    base_codi = ARREL / "Classes" / "Solucionari" / "codi"
    total = 0
    fallats = 0
    # La guia del MeArm també incrusta el codi de referència del braç
    mds = sorted((ARREL / "Classes" / "Solucionari").glob("*.md")) + \
        [ARREL / "Classes" / "00_General" / "00_Muntatge_brac_MeArm.md"]
    for md in mds:
        text = md.read_text(encoding="utf-8")
        for m in RE_CODI_INCRUSTAT.finditer(text):
            nom, bloc = m.group(1).strip(), m.group(2)
            total += 1
            # Els .ino viuen a la seva carpeta; els .py, solts a codi/
            font = base_codi / Path(nom).stem / nom
            if not font.exists():
                font = base_codi / nom
            if not font.exists():
                errors.append(f"[codi-incrustat] {md.relative_to(ARREL)}: el "
                              f"desplegable diu «{nom}» però no existeix "
                              f"{font.relative_to(ARREL)}")
                fallats += 1
                continue
            if bloc.rstrip() != font.read_text(encoding="utf-8").rstrip():
                errors.append(f"[codi-incrustat] {md.relative_to(ARREL)}: el "
                              f"bloc del desplegable no coincideix amb "
                              f"{font.relative_to(ARREL)} (copia-hi el fitxer "
                              f"sencer actualitzat)")
                fallats += 1
    print(f"15) Codi incrustat: {total} desplegables, {fallats} desincronitzats.")


# --- 11 · Enllaços externs (OPT-IN: QA_ENLLACOS_EXTERNS=1) ---------------------
RE_URL_EXTERN = re.compile(r"https?://[^\s)\"'<>\]]+")
DOMINIS_IGNORATS = (
    # el web propi i serveis que responen 4xx/redireccions a robots sense sessió
    "classroom.google.com", "docs.google.com", "drive.google.com",
    "github.com/tomeu-cd100",
)


def comprova_enllacos_externs() -> None:
    """Valida (HEAD/GET) els enllaços externs dels .md versionats. Només
    s'executa amb QA_ENLLACOS_EXTERNS=1: depèn de la xarxa (lent i volàtil,
    la del centre bloqueja dominis), així que mai no bloqueja el CI de push.
    Els problemes surten com a AVÍS, no com a error."""
    if os.environ.get("QA_ENLLACOS_EXTERNS") != "1":
        print("11) Enllaços externs: omès (activa'l amb QA_ENLLACOS_EXTERNS=1).")
        return
    import urllib.error
    import urllib.request

    urls: dict[str, Path] = {}
    for f in fitxers_versionats("*.md"):
        if not f.exists():
            continue
        for m in RE_URL_EXTERN.finditer(f.read_text(encoding="utf-8", errors="replace")):
            url = m.group(0).rstrip(".,;:!?")
            if not any(d in url for d in DOMINIS_IGNORATS):
                urls.setdefault(url, f)
    caiguts = 0
    for url, origen in sorted(urls.items()):
        peticio = urllib.request.Request(
            url, method="HEAD", headers={"User-Agent": "Mozilla/5.0 (qa-curs)"})
        try:
            with urllib.request.urlopen(peticio, timeout=10) as resp:
                codi = resp.status
        except urllib.error.HTTPError as e:
            # Alguns servidors rebutgen HEAD: reintenta amb GET abans d'avisar.
            if e.code in (403, 405):
                try:
                    peticio = urllib.request.Request(
                        url, headers={"User-Agent": "Mozilla/5.0 (qa-curs)"})
                    with urllib.request.urlopen(peticio, timeout=10) as resp:
                        codi = resp.status
                except Exception as e2:
                    codi = getattr(e2, "code", str(e2))
            else:
                codi = e.code
        except Exception as e:
            codi = str(e)
        if codi != 200:
            avisos.append(f"[extern] {url} → {codi} (a {origen.relative_to(ARREL)})")
            caiguts += 1
    print(f"11) Enllaços externs: {len(urls)} URL úniques, {caiguts} amb problemes (avís).")


def comprova_dependencies() -> None:
    """Els checks 6 i 8 importen mòduls del generador (generar.py,
    generar_fulls_imprimibles.py) que depenen de paquets externs. Sense ells,
    el QA petava amb un ModuleNotFoundError a mig camí: millor fallar aquí,
    d'hora i amb la instrucció d'instal·lació."""
    falten = [p for p in ("markdown", "pygments") if importlib.util.find_spec(p) is None]
    if falten:
        print("0) Dependències del generador: FALTA " + " i ".join(falten) + ".")
        print("   El QA les necessita (checks 6 i 8 importen el generador).")
        print("   Instal·la-les amb:")
        print("     py -m pip install -r web/_generador/requirements.txt")
        sys.exit(2)
    print("0) Dependències del generador (markdown, pygments): instal·lades.")


# --- 18 · Format «passos autònoms» (spec 2026-11-03-passos-autonoms) ---
# Només s'apliquen a les pràctiques i SA ja migrades al format nou; la resta
# conserva el format antic fins que la toqui el seu pla.
# SA sense quadern imprès (el quadern són els formularis de pràctica). A les
# SA4-SA9 es manté el quadern imprès del T2/T3: la fila 📓 hi és obligatòria.
SA_SENSE_QUADERN_PAPER: set[int] = {2, 3}


def te_quadern_paper(n: int) -> bool:
    """La SA n porta full de quadern en paper (fila 📓 a «Què has d'entregar»)?"""
    return n not in SA_SENSE_QUADERN_PAPER


PRACTIQUES_NOU_FORMAT: set[str] = {
    "Classes/SA2/codi/03_fade_pwm/EXPLICACIO.md",
    "Classes/SA2/codi/04_rgb/EXPLICACIO.md",
    "Classes/SA2/codi/05_panell_senyalitzacio/EXPLICACIO.md",
    "Classes/SA3/codi/01_polsador_debounce/EXPLICACIO.md",
    "Classes/SA3/codi/02_potenciometre_ldr/EXPLICACIO.md",
    "Classes/SA3/codi/03_pantalla_oled/EXPLICACIO.md",
    "Classes/SA3/codi/05_mascota/EXPLICACIO.md",
    "Classes/SA4/codi/01_servo_potenciometre/EXPLICACIO.md",
    "Classes/SA4/codi/02_motor_pont_h/EXPLICACIO.md",
    "Classes/SA4/codi/03_ultrasons_brac/EXPLICACIO.md",
    "Classes/SA4/codi/04_brac_potenciometres/EXPLICACIO.md",
    "Classes/SA5/codi/01_selector_articulacio_EXPLICACIO.md",
    "Classes/SA5/codi/02_inclinacio_EXPLICACIO.md",
    "Classes/SA5/codi/03_radio_comandament_EXPLICACIO.md",
    "Classes/SA5/codi/04_brac_ordres/EXPLICACIO.md",
    "Classes/SA6/codi/01_llac_obert_vs_tancat/EXPLICACIO.md",
    "Classes/SA6/codi/02_pinca_histeresi/EXPLICACIO.md",
    "Classes/SA6/codi/03_maquina_estats/EXPLICACIO.md",
    "Classes/SA7/codi/01_moviment_basic/EXPLICACIO.md",
    "Classes/SA7/codi/02_trajectoria_quadrat/EXPLICACIO.md",
    "Classes/SA7/codi/03_evita_obstacles/EXPLICACIO.md",
    "Classes/SA7/codi/04_seguidor_linia/EXPLICACIO.md",
    "Classes/SA8/codi/01_telemetria_emissor_EXPLICACIO.md",
    "Classes/SA8/codi/02_telemetria_receptor_EXPLICACIO.md",
    "Classes/SA8/SA8_auditoria_iot.md",
    "Classes/SA8/codi/03_ia_gestos_EXPLICACIO.md",
    "Classes/SA8/SA8_practica_teachable_machine.md",
    "Classes/SA9/SA9_practica_1_idear.md",
    "Classes/SA9/SA9_practica_2_prototipar.md",
    "Classes/SA9/SA9_practica_3_provar.md",
    "Classes/SA9/SA9_practica_4_comunicar.md",
}
SA_NOU_FORMAT: set[int] = {2, 3, 4, 5, 6, 7, 8, 9}

_PAS_MD_RE = re.compile(r"^### (Pas \d+.*)$", re.M)
_FI_SECCIO_MD_RE = re.compile(r"^(## |### |<details)", re.M)


def errors_format_practica(text: str) -> list[str]:
    """Errors de format d'una EXPLICACIO.md en passos autònoms (buida = bé)."""
    errs: list[str] = []
    cap = re.search(r'<div class="cap-practica"[^>]*>(.*?)</div>', text, re.S)
    if not cap:
        errs.append('falta la capçalera <div class="cap-practica">')
    else:
        for emoji in ("🎯", "⏱️", "📦"):
            if emoji not in cap.group(1):
                errs.append(f"a la capçalera hi falta la línia {emoji}")
    passos = list(_PAS_MD_RE.finditer(text))
    if len(passos) < 2:
        errs.append("calen almenys 2 passos «### Pas N · …»")
    if passos:
        ultim = passos[-1]
        fi = _FI_SECCIO_MD_RE.search(text, ultim.end())
        seccio = text[ultim.end():fi.start() if fi else len(text)]
        if "Respon i envia" not in ultim.group(1):
            errs.append("l'últim pas ha de ser «Respon i envia»")
        if "classroom.google.com" not in seccio:
            errs.append("l'últim pas no enllaça cap tasca de Classroom")
    if re.search(r"^## .*🧠", text, re.M):
        errs.append("la teoria (🧠) ha d'anar plegada dins d'un <details>, no com a «## »")
    if not re.search(r"^✍️", text, re.M):
        errs.append("cap paràgraf ✍️ (què han d'apuntar al formulari)")
    return errs


def errors_format_portada(text: str) -> list[str]:
    """Errors de format del README d'una SA en ruta de pràctiques."""
    errs: list[str] = []
    if "🏁 Entrega final" not in text:
        errs.append("falta el bloc «🏁 Entrega final»")
    if "🚩" not in text:
        errs.append("falten les fites 🚩 de final de sessió")
    if "No premis «Envia»" in text:
        errs.append("encara diu «No premis «Envia»» (format antic de formulari únic)")
    return errs


def comprova_format_passos() -> None:
    fallats = 0
    for rel in sorted(PRACTIQUES_NOU_FORMAT):
        for e in errors_format_practica((ARREL / rel).read_text(encoding="utf-8")):
            errors.append(f"[passos] {rel}: {e}")
            fallats += 1
    for n in sorted(SA_NOU_FORMAT):
        rel = f"Classes/SA{n}/README.md"
        for e in errors_format_portada((ARREL / rel).read_text(encoding="utf-8")):
            errors.append(f"[passos] {rel}: {e}")
            fallats += 1
    print(f"18) Format de passos: {len(PRACTIQUES_NOU_FORMAT)} pràctiques i "
          f"{len(SA_NOU_FORMAT)} portades en format nou, {fallats} problemes.")


def main() -> int:
    comprova_dependencies()
    comprova_enllacos_web()
    comprova_ancores_md()
    comprova_cobertura_sa()
    comprova_hores()
    comprova_python()
    comprova_quadern()
    comprova_ordre_itinerari()
    comprova_pii()
    comprova_pdfs()
    comprova_mojibake()
    comprova_python_reptes()
    comprova_enllacos_externs()
    comprova_lliurables()
    comprova_explicacions()
    comprova_projectes_trimestrals()
    comprova_codi_incrustat()
    comprova_katas()
    comprova_rubrica_quadern()
    comprova_format_passos()
    for a in avisos:
        print(f"⚠️  {a}")
    if errors:
        print(f"\n❌ QA: {len(errors)} problemes:")
        for e in errors:
            print("   " + e)
        return 1
    print("\n✅ QA net.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
