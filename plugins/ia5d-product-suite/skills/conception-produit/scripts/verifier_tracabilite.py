#!/usr/bin/env python3
"""Vérifie la traçabilité entre les six documents de conception d'un projet.

Usage :
    python3 verifier_tracabilite.py --racine <projet> [--conception <dossier>]
                                    [--registre <DECISIONS.md>] [--phase 1]

Le script trouve seul le dossier de conception (un dossier dont le nom contient
« Conception_produit ») et le registre (00_Pilotage/DECISIONS.md). Il ne contrôle
que les documents présents : on peut le lancer dès le PRD, puis à chaque document.

Contrôles :
  Registre    chaque D-xxx cité existe au registre
  PRD         identifiants d'exigences uniques ; chaque exigence F- a sa phase
  App Flow    identifiants d'étapes uniques dans tout le dossier ; exigences citées
              existantes ; exigences de la phase couvertes ; renvois entre étapes
  UX/UI       chaque étape de l'App Flow figure dans le document
  Schéma      chaque table a sa source ; chaque étape et chaque exigence figure à
              l'inventaire des données ; les tables de l'inventaire existent
  Plan        chaque exigence de la phase, chaque étape et chaque table est dans un
              lot ; aucun lot ne dépend d'un lot placé après lui ; aucune durée en
              heures ou en jours-homme

Sortie : un compte rendu par contrôle et le total des défauts (code 1 s'il y en a).
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ID_EXIGENCE = re.compile(r"^(?:F-[A-Z]+-\d+|RM-\d+|Q-\d+|REQ-[A-Z]+-\d+)$")
ID_ETAPE = re.compile(r"^[A-Z]{2,6}-\d+$")
PREFIXES_NON_ETAPES = {"RM", "QO", "QT", "Q", "D", "A", "M", "REQ"}
PLAGE = re.compile(
    r"\b((?:[A-Z]+-)*[A-Z]+)-(\d+)\s*(?:à|a|–|—|-|to)\s*(?:\1-)?(\d+)\b"
)
JETON = re.compile(r"\b(?:[A-Z]+-)*[A-Z]+-\d+\b")
DECISION = re.compile(r"\bD-\d{3,4}\b")
DUREE = re.compile(
    r"\b\d+(?:[.,]\d+)?\s?(?:heures?|hours?|jours?[- ]hommes?|j/h|person[- ]days?|story[- ]points?)\b"
    r"|\b\d+(?:[.,]\d+)?\s?h\b(?!\s*\d)",
    re.IGNORECASE,
)


class Rapport:
    def __init__(self) -> None:
        self.defauts = 0
        self.lignes: list[str] = []

    def section(self, titre: str) -> None:
        self.lignes.append(f"\n== {titre}")

    def ok(self, texte: str) -> None:
        self.lignes.append(f"  ok      {texte}")

    def info(self, texte: str) -> None:
        self.lignes.append(f"  info    {texte}")

    def defaut(self, texte: str, elements: list[str] | set[str] | None = None) -> None:
        elements = sorted(elements or [], key=cle_tri)
        n = len(elements) if elements else 1
        self.defauts += n
        apercu = ""
        if elements:
            montres = ", ".join(elements[:25])
            suite = f" … (+{len(elements) - 25})" if len(elements) > 25 else ""
            apercu = f" : {montres}{suite}"
        self.lignes.append(f"  DÉFAUT  {texte} ({n}){apercu}")


def cle_tri(identifiant: str):
    morceaux = re.split(r"(\d+)", identifiant)
    return [int(m) if m.isdigit() else m for m in morceaux]


def lire(chemin: Path) -> str:
    return chemin.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


def references(texte: str) -> set[str]:
    """Identifiants cités, plages « X-01 à X-06 » développées."""
    trouves: set[str] = set()
    for m in PLAGE.finditer(texte):
        prefixe, debut, fin = m.group(1), m.group(2), m.group(3)
        a, b = int(debut), int(fin)
        if 0 <= b - a <= 200:
            largeur = len(debut)
            for i in range(a, b + 1):
                trouves.add(f"{prefixe}-{i:0{largeur}d}")
    trouves.update(JETON.findall(texte))
    return trouves


def cellules(ligne: str) -> list[str]:
    return [c.strip().strip("`* ") for c in ligne.strip().strip("|").split("|")]


def lignes_de_tableaux(texte: str):
    """Rend (entête, cellules) pour chaque ligne de données d'un tableau Markdown."""
    entete: list[str] | None = None
    precedente = ""
    for ligne in texte.split("\n"):
        if not ligne.lstrip().startswith("|"):
            entete = None
            precedente = ligne
            continue
        if re.match(r"^\s*\|[\s:|-]+\|\s*$", ligne):
            entete = cellules(precedente)
            continue
        if entete is not None:
            yield entete, cellules(ligne)
        precedente = ligne


def sans_historique(texte: str) -> str:
    """Retire la section « Historique » : une étape retirée y reste mentionnée."""
    m = re.search(r"^##\s+Historique\b", texte, re.MULTILINE)
    return texte[: m.start()] if m else texte


def trouver(dossier: Path, motif: str) -> Path | None:
    candidats = sorted(dossier.glob(motif))
    return candidats[0] if candidats else None


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("--racine", type=Path, default=Path.cwd())
    p.add_argument("--conception", type=Path)
    p.add_argument("--registre", type=Path)
    p.add_argument("--phase", default="1", help="phase couverte par le plan (défaut : 1)")
    args = p.parse_args()

    racine = args.racine.expanduser().resolve()
    conception = args.conception
    if conception is None:
        trouves = sorted(
            (d for d in racine.rglob("*Conception_produit*") if d.is_dir()),
            key=lambda d: (len(d.relative_to(racine).parts), str(d)),
        )
        conception = trouves[0] if trouves else racine
    conception = conception.expanduser().resolve()
    registre = args.registre or racine / "00_Pilotage" / "DECISIONS.md"

    r = Rapport()
    r.lignes.append(f"Dossier de conception : {conception}")

    prd = trouver(conception, "01_*.md")
    trd = trouver(conception, "02_*.md")
    flow = trouver(conception, "03_*")
    ux = trouver(conception, "04_*.md")
    schema = trouver(conception, "05_*.md")
    atelier_schema = trouver(conception, "05_*/")
    plan = trouver(conception, "06_*.md")
    flow_fichiers = sorted(f for f in flow.glob("*.md")) if flow and flow.is_dir() else []

    # Registre
    decisions: set[str] = set()
    r.section("Registre des décisions")
    if registre.exists():
        decisions = set(re.findall(r"^#{2,3}\s+(D-\d+)", lire(registre), re.MULTILINE))
        r.ok(f"{len(decisions)} décisions lues dans {registre.name}")
    else:
        r.info(f"registre absent ({registre}) : renvois aux décisions non contrôlés")

    documents = [d for d in (prd, trd, ux, schema, plan) if d] + flow_fichiers
    if decisions:
        citees: set[str] = set()
        for d in documents:
            citees |= set(DECISION.findall(lire(d)))
        absentes = citees - decisions
        if absentes:
            r.defaut("décisions citées absentes du registre", absentes)
        else:
            r.ok(f"{len(citees)} décisions citées, toutes au registre")

    # PRD
    exigences: dict[str, str] = {}
    phase_exigences: dict[str, str] = {}
    r.section("PRD")
    if prd:
        doublons: set[str] = set()
        for entete, c in lignes_de_tableaux(lire(prd)):
            if not c or not ID_EXIGENCE.match(c[0]):
                continue
            ident = c[0]
            if ident in exigences:
                doublons.add(ident)
            exigences[ident] = c[1] if len(c) > 1 else ""
            for nom, valeur in zip(entete, c):
                if nom.lower().rstrip(".") in ("ph", "phase"):
                    phase_exigences[ident] = valeur
        fonctionnelles = [e for e in exigences if e.startswith("F-")]
        r.ok(f"{len(exigences)} exigences ({len(fonctionnelles)} fonctionnelles) dans {prd.name}")
        if doublons:
            r.defaut("identifiants d'exigences en double", doublons)
        sans_colonne = [e for e in fonctionnelles if e not in phase_exigences]
        sans_phase = [e for e in fonctionnelles if e in phase_exigences and not phase_exigences[e]]
        if sans_phase:
            r.defaut("exigences fonctionnelles dont la phase est vide", sans_phase)
        if sans_colonne:
            r.info(f"{len(sans_colonne)} exigences dans un tableau sans colonne de phase, hors contrôle de couverture : "
                   + ", ".join(sorted(sans_colonne, key=cle_tri)[:10]))
    else:
        r.info("PRD absent")

    de_la_phase = {e for e in exigences if e.startswith("F-") and phase_exigences.get(e) == args.phase}
    if exigences:
        r.info(f"{len(de_la_phase)} exigences fonctionnelles de phase {args.phase}")

    # App Flow
    etapes: dict[str, str] = {}
    texte_flow = ""
    r.section("App Flow")
    if flow_fichiers:
        doublons = set()
        for f in flow_fichiers:
            texte = lire(f)
            texte_flow += sans_historique(texte) + "\n"
            for entete, c in lignes_de_tableaux(texte):
                if not entete or entete[0].upper() != "ID" or not c:
                    continue
                ident = c[0]
                if not ID_ETAPE.match(ident) or ident.split("-")[0] in PREFIXES_NON_ETAPES:
                    continue
                if ident in etapes and etapes[ident] != f.name:
                    doublons.add(ident)
                etapes[ident] = f.name
        r.ok(f"{len(etapes)} étapes dans {len(flow_fichiers)} fichiers")
        if doublons:
            r.defaut("identifiants d'étapes définis dans deux parcours", doublons)
        cites = references(texte_flow)
        prefixes_etapes = {e.split("-")[0] for e in etapes}
        renvois = {x for x in cites if x.split("-")[0] in prefixes_etapes and ID_ETAPE.match(x)}
        casses = renvois - set(etapes)
        if casses:
            r.defaut("renvois vers des étapes qui n'existent pas", casses)
        else:
            r.ok(f"{len(renvois)} étapes citées dans le dossier, toutes définies")
        if exigences:
            inconnues = {x for x in cites if ID_EXIGENCE.match(x) and x.startswith("F-")} - set(exigences)
            if inconnues:
                r.defaut("exigences citées absentes du PRD", inconnues)
            non_couvertes = de_la_phase - cites
            if non_couvertes:
                r.defaut(f"exigences de phase {args.phase} citées par aucune étape ni aucun parcours", non_couvertes)
            else:
                r.ok(f"chaque exigence de phase {args.phase} est citée dans l'App Flow")
    else:
        r.info("App Flow absent")

    # UX/UI
    r.section("UX/UI Design")
    if ux and etapes:
        cites_ux = references(lire(ux))
        manquantes = set(etapes) - cites_ux
        if manquantes:
            r.defaut("étapes absentes de l'inventaire des écrans et des étapes sans écran", manquantes)
        else:
            r.ok(f"les {len(etapes)} étapes figurent dans {ux.name}")
    else:
        r.info("UX/UI ou App Flow absent")

    # Backend Schema
    tables: set[str] = set()
    r.section("Backend Schema")
    if schema:
        texte = lire(schema)
        debut = re.search(r"^## 4\..*$", texte, re.MULTILINE)
        fin = re.search(r"^## 5\..*$", texte, re.MULTILINE)
        zone = texte[debut.start(): fin.start() if fin else len(texte)] if debut else texte
        fiches = re.split(r"^#### ", zone, flags=re.MULTILINE)[1:]
        sans_source = []
        for fiche in fiches:
            nom = fiche.split("\n", 1)[0].strip().strip("`")
            if not re.match(r"^[A-Za-z][A-Za-z0-9_]*$", nom):
                continue
            tables.add(nom)
            if not re.search(r"^Sources?\s*:", fiche, re.MULTILINE):
                sans_source.append(nom)
        r.ok(f"{len(tables)} tables décrites dans {schema.name}")
        if sans_source:
            r.defaut("tables sans ligne « Source : »", sans_source)
        inventaire = trouver(atelier_schema, "INVENTAIRE*.md") if atelier_schema else None
        if inventaire:
            texte_inv = lire(inventaire)
            cites_inv = references(texte_inv)
            if etapes:
                manquantes = set(etapes) - cites_inv
                if manquantes:
                    r.defaut("étapes absentes de l'inventaire des données", manquantes)
                else:
                    r.ok("chaque étape a sa ligne à l'inventaire des données")
            if exigences:
                manquantes = {e for e in exigences if e.startswith("F-")} - cites_inv
                if manquantes:
                    r.defaut("exigences fonctionnelles absentes de l'inventaire des données", manquantes)
                else:
                    r.ok("chaque exigence fonctionnelle a sa ligne à l'inventaire des données")
            mots = set(re.findall(r"\b[A-Z][a-z]+(?:[A-Z][a-z0-9]+)+\b", texte_inv))
            noms_inv = set(re.findall(r"`([A-Z]\w+)`", texte_inv))
            inconnues = {m for m in mots & noms_inv if m not in tables and m not in texte}
            if inconnues:
                r.defaut("tables de l'inventaire absentes du schéma", inconnues)
        else:
            r.info("inventaire des données introuvable (05_*/INVENTAIRE*.md)")
    else:
        r.info("schéma absent")

    # Plan d'implémentation
    r.section("Implementation Plan")
    if plan:
        texte = lire(plan)
        cites_plan = references(texte)
        cites_plan |= set(re.findall(r"`([A-Za-z]\w+)`", texte))
        lots = list(re.finditer(r"^###\s+Lot\s+(\d+)\b.*$", texte, re.MULTILINE))
        r.ok(f"{len(lots)} lots")
        if de_la_phase:
            manquantes = de_la_phase - cites_plan
            if manquantes:
                r.defaut(f"exigences de phase {args.phase} dans aucun lot", manquantes)
            else:
                r.ok(f"les {len(de_la_phase)} exigences de phase {args.phase} sont dans un lot")
        if etapes:
            manquantes = set(etapes) - cites_plan
            if manquantes:
                r.defaut("étapes de l'App Flow dans aucun lot", manquantes)
            else:
                r.ok(f"les {len(etapes)} étapes sont dans un lot")
        if tables:
            manquantes = tables - cites_plan
            if manquantes:
                r.defaut("tables du schéma dans aucun lot", manquantes)
            else:
                r.ok(f"les {len(tables)} tables sont dans un lot")
        ordre_faux = []
        for i, m in enumerate(lots):
            numero = int(m.group(1))
            corps = texte[m.end(): lots[i + 1].start() if i + 1 < len(lots) else len(texte)]
            dep = re.search(r"D[ée]pend de\**\s*:?\**\s*:?(.*)", corps)
            if not dep:
                continue
            ligne = re.sub(r"\([^)]*\)", "", dep.group(1))
            for n in re.findall(r"\b(\d+)\b", ligne):
                if int(n) >= numero:
                    ordre_faux.append(f"lot {numero} → lot {n}")
        if ordre_faux:
            r.defaut("lots qui dépendent d'un lot placé après eux", ordre_faux)
        elif lots:
            r.ok("aucun lot ne dépend d'un lot placé après lui")
        durees = sorted({m.group(0).strip() for m in DUREE.finditer(texte)})
        if durees:
            r.defaut("durées chiffrées en heures ou en jours-homme", durees)
        else:
            r.ok("aucune estimation en heures")
    else:
        r.info("plan absent")

    r.lignes.append("\n== Ce que ce script ne vérifie pas")
    r.lignes.append("  Le sens des exigences et des étapes, la justesse des critères, la cohérence des")
    r.lignes.append("  règles entre documents, la validité du schéma Prisma (prisma validate), le rendu des")
    r.lignes.append("  écrans et la complétude des passages d'état : ils relèvent de la relecture et des")
    r.lignes.append("  contrôles propres à chaque document.")
    r.lignes.append(f"\nTotal des défauts : {r.defauts}")
    print("\n".join(r.lignes))
    return 1 if r.defauts else 0


if __name__ == "__main__":
    sys.exit(main())
