# Backlog — audit des sources (`ppg-source-audit`)

Reports de la branche `audit-sources-socle` (0.181.2).

## Questions ouvertes

1. **Fichiers sans extension, non chargés** :
   `prelevements_sociaux/cotisations_sociales/secteur_public/regimes_speciaux/gouvernement_deputes_gouverneurs/cotisations_{employeur,salarie}/retraite`.
   Ce sont des **oublis** (les `index.yaml` voisins les déclarent dans `order` ; l'éditeur de
   paramètres en a modifié un sous ce nom), non des vestiges. Mais les ajouter n'est pas sûr :
   - `cotisations_employeur/retraite` est mal formé : clés `metadata` en double (`short_label`,
     `label_en`, `reference`, `notes` répétés), entrée `2008-07-01` non listée, `notes` au format
     de référence, description « salariales » pour la part employeur ;
   - `cotisations_salarie/retraite` recoupe `regimes_speciaux/deputes/retenue.yaml`, avec des
     paliers 2019-06-01 / 2020-01-01 (loi 2019-37) que la documentation de `deputes` écarte
     expressément pour les députés (palier 2023-03-13 à la place).
   Options : (a) renommer en `.yaml` après remise en forme et arbitrage des paliers (ajout de
   paramètres : version mineure) ; (b) supprimer comme doublons de `deputes` (perte des séries
   gouvernement/gouverneurs) ; (c) laisser en l'état. Recommandé : (a), mais par une PR dédiée,
   avec vérification des textes (lois 83-31, 88-16, 2019-37, décret-loi 2011-48).
2. **Deux noms non ASCII atteignables** : `atmp{,_avant_transfert}/industries_chimiques/fabrication_produits_minéraux_divers.yaml`.
   Atteignables en accès pointé (identifiant Python valide) : non renommés (rupture d'un chemin
   public). À traiter lors d'une version majeure, si l'on veut des noms ASCII.
3. **Version de 0.181.2** : patch retenu, car les six paramètres renommés étaient inatteignables
   en accès pointé et lus par aucune variable ; leur identifiant change toutefois dans l'API Web
   (`/parameter/...`). Si l'API est considérée comme contrat public, passer en mineure ou majeure.

## Reports

- `tests/reforms/de_net_a_imposable/basic.yaml` : espaces de fin de ligne (yamllint), préexistant.
- `scripts/generate_pension_source_audit.py` (dépôt pension) : non migré vers `ppg-source-audit`.
