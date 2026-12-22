# Audit des sources des paramètres

Généré le 2026-12-22 par `ppg-source-audit` sur `openfisca_tunisia/parameters`.

## Synthèse par sous-arbre

| Sous-arbre | Fichiers | Paramètres avec valeur | dont référencés | dont lien probant | dont sans rien |
| --- | ---: | ---: | ---: | ---: | ---: |
| `energie` | 9 | 9 | 2 | 0 | 7 |
| `fiscalite_indirecte` | 119 | 119 | 97 | 97 | 22 |
| `fiscalite_locale` | 73 | 73 | 73 | 73 | 0 |
| `fonction_publique` | 1258 | 28744 | 23294 | 0 | 5450 |
| `impot_revenu` | 87 | 87 | 76 | 58 | 11 |
| `impot_societes` | 10 | 10 | 10 | 0 | 0 |
| `marche_travail` | 213 | 1673 | 1673 | 1673 | 0 |
| `prelevements_sociaux` | 366 | 366 | 365 | 360 | 1 |
| `prestations` | 49 | 49 | 49 | 46 | 0 |
| `produits_subventionnes` | 48 | 48 | 47 | 39 | 1 |
| `retraite` | 285 | 285 | 282 | 282 | 3 |
| `sante` | 84 | 84 | 84 | 84 | 0 |
| `**Ensemble**` | 2601 | 31547 | 26052 | 2712 | 5495 |

Hôtes probants : `www.pist.tn`. Un paramètre est référencé s'il porte une référence propre ou en hérite d'un nœud de son fichier.

## Niveaux de référence

| Niveau | Fichiers | Paramètres avec valeur |
| --- | ---: | ---: |
| Porte un champ `reference` | 2320 | 26052 |
| Référence structurée | – | 26050 |
| … dont titre et lien | – | 2727 |
| … dont titre seul | – | 23323 |
| Référence en chaîne libre | – | 2 |
| Référence datée | – | 26047 |
| Référence globale (non datée) | – | 5 |
| Lien probant | 1252 | 2712 |
| Lien non probant | 4 | 4 |

## Textes cités

555 textes cités.
 14 introuvables dans le corpus ; 9012 valeurs datées avant la signature du texte (185 couples).
- `1979-2022` (2)
- `2015-1622` (6)
- `2015-1763` (1)
- `2015-1768` (25)
- `2019-454` (4)
- `2019-455` (1)
- `2022-580` (6)
- `2022-581` (6)
- `2022-650` (6)
- `2022-769` (4)
- `2022-79` (11)
- `2023-13` (1)
- `2023-529` (6)
- `2024-48` (11)

Dates de valeur non couvertes : 3067 paramètres dans 167 fichiers, dont 370 à valeur non nulle.

## Chargement

- non lu (sans extension YAML) : `prelevements_sociaux/cotisations_sociales/secteur_public/regimes_speciaux/gouvernement_deputes_gouverneurs/cotisations_employeur/retraite` (129 lignes)
- non lu (sans extension YAML) : `prelevements_sociaux/cotisations_sociales/secteur_public/regimes_speciaux/gouvernement_deputes_gouverneurs/cotisations_salarie/retraite` (112 lignes)
- nom non_ascii : `prelevements_sociaux/atmp/industries_chimiques/fabrication_produits_minéraux_divers.yaml`
- nom non_ascii : `prelevements_sociaux/atmp_avant_transfert/industries_chimiques/fabrication_produits_minéraux_divers.yaml`
