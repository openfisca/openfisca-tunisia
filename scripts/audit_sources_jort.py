"""Résolveur JORT de l'audit des sources (`ppg-source-audit` du socle socio-fiscal).

Branché par `socle.toml` (section `[audit_sources]`, clé `resolveur =
"scripts.audit_sources_jort:resoudre"`). L'audit lui-même — parcours de l'arbre, qualité des
références, textes cités, anomalies de chargement — est la commande générique du socle ; ce
module n'apporte que ce qui est tunisien : retrouver un texte cité dans le cache du JORT
(`jort_cache.db` du dépôt voisin `PDFs-legislation-tunisie`).

Contrat (docstring de `socle.audit_sources`) ::

    resoudre(identifiant: str, indices: dict) -> dict | None

`identifiant` vaut `AAAA-N` ; `indices` porte `types` (types cités normalisés) et `liens`
(liens des références qui citent le texte en premier). Retour : `None` si le texte est
introuvable, sinon `{"libelle", "date_signature"}`.

Le cache est cherché dans les dépôts voisins, ou désigné par la variable d'environnement
`JORT_CACHE_DB`. Absent, la première résolution échoue avec un message qui renvoie à
`--no-resolve` : un audit sans corpus ne doit pas déclarer tous les textes introuvables.

Usage :
    uv run --with-editable ~/projets/socle-socio-fiscal \\
        ppg-source-audit --parameters openfisca_tunisia/parameters --markdown reports/source_audit.md
"""

from __future__ import annotations

import os
import re
import sqlite3
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

# Le corpus du JORT est un dépôt voisin, hors de celui-ci. Il n'est pas toujours à la même
# place — un worktree déplace `ROOT` —, d'où cette recherche.
CANDIDATS_JORT = (
    ROOT.parent / "PDFs-legislation-tunisie" / "jort_cache.db",
    Path.home() / "projets" / "PDFs-legislation-tunisie" / "jort_cache.db",
)

JORT_PDF_RE = re.compile(r"(/jort/\d{4}/\d{4}F/[^/?#]+\.pdf)$", re.IGNORECASE)
RECTIFICATIF_RE = re.compile(r"\brectificatif\b", re.IGNORECASE)


def trouver_corpus_jort() -> Path | None:
    """Le cache désigné par `JORT_CACHE_DB`, sinon le premier candidat présent."""
    if os.environ.get("JORT_CACHE_DB"):
        return Path(os.environ["JORT_CACHE_DB"])
    for candidat in CANDIDATS_JORT:
        if candidat.exists():
            return candidat
    return None


def normaliser_type(valeur: str | None) -> str:
    """« Décret-Loi » → « decret loi » : sans accents, en minuscules, au singulier."""
    decompose = unicodedata.normalize("NFKD", valeur or "")
    sans_accent = "".join(c for c in decompose if not unicodedata.combining(c))
    mots = sans_accent.replace("‑", "-").replace("-", " ").lower().split()
    mots = [mot[:-1] if len(mot) > 3 and mot.endswith("s") else mot for mot in mots]
    return " ".join(mots)


def numeros_jort(loi: str) -> tuple[str, str]:
    """Le cache enregistre « 97-1832 » pour 1997 et « 2007-268 » pour 2007."""
    annee, suffixe = loi.split("-", 1)
    court = f"{int(annee) % 100:02d}-{suffixe}" if int(annee) < 2000 else loi
    return loi, court


class CorpusJort:
    """Accès mémorisé au cache JORT : une requête par texte, jamais deux."""

    REQUETE = """
        SELECT type, numero, titre, date_signature, date_publication,
               jort_annee, jort_numero, pages, pdf_fr
        FROM textes WHERE numero IN (?, ?) ORDER BY date_signature, recid
    """
    COLONNES = (
        "type numero titre date_signature date_publication "
        "jort_annee jort_numero pages pdf_fr"
    ).split()

    def __init__(self, chemin: Path) -> None:
        self.chemin = chemin
        self._cache: dict[str, list[dict]] = {}
        self._connexion = sqlite3.connect(f"file:{chemin}?mode=ro", uri=True)

    def enregistrements(self, loi: str) -> list[dict]:
        if loi not in self._cache:
            self._cache[loi] = [
                dict(zip(self.COLONNES, ligne))
                for ligne in self._connexion.execute(self.REQUETE, numeros_jort(loi))
            ]
        return self._cache[loi]


def type_concorde(attendu: str, effectif: str | None) -> bool:
    """Un « décret » cité admet un « décret gouvernemental », mais pas un
    « décret-loi » ; une « loi » admet une « loi organique », pas une circulaire."""
    reel = normaliser_type(effectif)
    return reel == attendu or reel.startswith(attendu + " ")


def est_rectificatif(enregistrement: dict) -> bool:
    """Le cache range un rectificatif sous le type et le numéro du texte qu'il
    corrige ; seule la mention « (rectificatif) » du titre l'en distingue."""
    return bool(
        RECTIFICATIF_RE.search(enregistrement.get("type") or "")
        or RECTIFICATIF_RE.search(enregistrement.get("titre") or "")
    )


def classer_enregistrements(loi: str, enregistrements: list[dict], indices: dict) -> list[dict]:
    """Les enregistrements qui peuvent être le texte cité, le meilleur en tête.

    Le type doit concorder avec le type cité — la circulaire n° 2009-20 n'est pas la
    loi n° 2009-20 — et un rectificatif passe toujours après le texte principal, qui
    porte les mêmes type, numéro et date de signature. Viennent ensuite la
    concordance du fascicule avec le lien de la référence, puis celle de l'année de
    signature avec l'année du numéro. Le tri est stable.
    """
    attendus = indices.get("types", set())
    if attendus:
        enregistrements = [
            e for e in enregistrements if any(type_concorde(a, e.get("type")) for a in attendus)
        ]
    fascicules = {p.lower() for p in indices.get("pdfs", set())}
    annee = loi.split("-", 1)[0]

    def cle(e: dict) -> tuple[bool, bool, bool]:
        ecart_pdf = bool(fascicules) and (e.get("pdf_fr") or "").lower() not in fascicules
        ecart_annee = not (e.get("date_signature") or "").startswith(annee)
        return est_rectificatif(e), ecart_pdf, ecart_annee

    return sorted(enregistrements, key=cle)


def chemin_fascicule(href: str | None) -> str | None:
    """`https://www.pist.tn/jort/2019/2019F/Jo0452019.pdf` → `/jort/2019/2019f/jo0452019.pdf`."""
    m = JORT_PDF_RE.search(href or "")
    return m.group(1).lower() if m else None


_corpus: CorpusJort | None = None


def corpus() -> CorpusJort:
    global _corpus
    if _corpus is None:
        chemin = trouver_corpus_jort()
        if chemin is None or not chemin.exists():
            raise FileNotFoundError(
                "Corpus JORT introuvable (jort_cache.db) : désignez-le par JORT_CACHE_DB, "
                "ou lancez ppg-source-audit avec --no-resolve."
            )
        _corpus = CorpusJort(chemin)
    return _corpus


def resoudre(identifiant: str, indices: dict) -> dict | None:
    """Le texte `identifiant` (`AAAA-N`) dans le cache du JORT, ou `None` s'il n'y est pas."""
    pdfs = {p for p in (chemin_fascicule(h) for h in indices.get("liens", ())) if p}
    classes = classer_enregistrements(
        identifiant,
        corpus().enregistrements(identifiant),
        {"types": set(indices.get("types", ())), "pdfs": pdfs},
    )
    if not classes:
        return None
    meilleur = classes[0]
    return {
        "libelle": f"JORT {meilleur['jort_annee']}/{meilleur['jort_numero']}",
        "date_signature": meilleur["date_signature"],
    }
