# Changelog

### 0.201.61 - [#648](https://github.com/openfisca/openfisca-tunisia/pull/648)

* Correction de métadonnées (assurance maladie du RSNA, 1996-2007).
* Zones impactées : `parameters/prelevements_sociaux/cotisations_sociales/secteur_prive/rsna/cotisations_{employeur,salarie}/assurances_sociales/maladie.yaml`.
* Détails :
  - Valeurs au 1er octobre 1996 (3,4306 % et 1,3194 %) inchangées, mais la note dit désormais qu'elles sont calculées : rétroprojection de la part de 4,75 % du décret n° 2007-1406 (art. 6), ventilée 13/18 et 5/18. Aucun texte antérieur au 1er juillet 2007 ne fixe cette part (recherche du 30/12/2026) ; la loi n° 97-4 ne fonde que le taux global.

### 0.201.60 - [#645](https://github.com/openfisca/openfisca-tunisia/pull/645)

* Correction de paramètre (TXT-22, tier C : plafond de la sécurité sociale).
* Zones impactées : `parameters/prelevements_sociaux/plafond_securite_sociale.yaml`.
* Détails :
  - « 6 SMIG » daté du 1er janvier 1974 (et non 1960) : décret n° 74-499 du 27 avril 1974, art. 18 (JORT n° 30 de 1974, p. 917, lu à l'image), plafond des salaires de référence de la pension du régime non agricole ; effet au 1er janvier 1974 (art. 64).
  - Portée précisée : pas de plafond de l'assiette des cotisations (art. 9 du même décret, 3,75 % sans plafond) ; aucun plafond de cotisation trouvé de 1960 à 1973 (loi n° 60-30, D. 71-452) ; l'art. 27 de la loi n° 57-73 (JORT n° 43 de 1957, p. 588) plafonne en francs les rentes d'accidents du travail.
  - Aucune formule ne lit ce paramètre.

### 0.201.59 - [#644](https://github.com/openfisca/openfisca-tunisia/pull/644)

* Correction de paramètres (reports du lot 25 : indemnité spécifique mensuelle de l'inspection pédagogique, des conseillers des services publics et des animateurs culturels).
* Zones impactées : `parameters/fonction_publique/personnels_de_l_inspection_pedagogique/inspecteur_principal_de_la_vie_scolaire/`, `conseillers_services_publics/conseillers_services_publics/`, `animateurs_culturels/professeur_principal_hors_classe_d_animation_culturelle/` (`indemnite_specifique_mensuelle.yaml`).
* Détails :
  - Inspecteur principal de la vie scolaire (22 échelons, valeur uniforme) : à partir du 10 mars 2017, alias de l'inspecteur principal des écoles préparatoires et lycées (1 214 puis 1 264 … 1 884 D, 10 paliers) au lieu de 1 005 à 1 485 D sans texte ; probable (grade abrogé par D. gouv. 2017-296 art. 21, JORT n° 15 du 21 février 2017, p. 796 ; reclassement non écrit ; décision Q349 b).
  - Conseiller des services publics, échelon 1 : suit la chaîne de l'échelon 2 à partir du 1er avril 2014 (806 … 1 606 D) au lieu de 806 D figé ; probable (omission de D. 2014-61 art. 1, JORT n° 7 du 24 janvier 2014, p. 201). Anomalie 2020 (échelon 2 : 1 306 D ; échelons 3-5 : 1 420 D) signalée, non corrigée.
  - Professeur principal hors classe (animateurs culturels), échelons 21 à 25 : paliers antérieurs au 17 janvier 2017 supprimés (grade à 20 échelons avant D. gouv. 2017-67/68).
  - Modèle rechargé relu contre le fichier d'attendu écrit avant modification : 1 748 valeurs, 0 écart.

### 0.201.58 - [#643](https://github.com/openfisca/openfisca-tunisia/pull/643)

* Correction de paramètres (enseignants technologues : indemnité de pédagogie et d'encadrement technologique, IPET) et ajout d'un paramètre (indemnité spécifique des technologues, sans variable).
* Zones impactées : `parameters/fonction_publique/enseignants_technologues/{professeur_technologue,maitre_technologue,technologue}/indemnite_specifique_mensuelle.yaml` (73 échelons) ; nouveau `parameters/fonction_publique/enseignants_technologues/indemnite_specifique_technologues/`.
* Détails :
  - Le fichier `indemnite_specifique_mensuelle.yaml` du corps porte l'IPET (décret n° 2001-2591, art. 2), non l'indemnité spécifique de l'art. 1 : description et documentation précisées, nom du paramètre inchangé.
  - Cran du 1er mai 2011 (+80 / +75 / +69 D, décret n° 2011-3327, JORT n° 85 du 8 novembre 2011, p. 2469-2470) posé et reporté sur toutes les valeurs postérieures (aucun barème absolu postérieur).
  - Total 2008-2010 posé au 1er janvier 2010 remplacé par les trois tranches du 1er mai 2008, 2009 et 2010 (décrets n° 2008-4093, 2009-3217, 2010-1673 ; 57+58+58, 55+55+56, 52+53+53 D) ; niveau du 1er mai 2010 inchangé.
  - Nouveau paramètre `indemnite_specifique_technologues` (par grade) : décret n° 2001-2591 (2001), décret n° 2009-911 (2009 à 2011), décret n° 2013-1473 (2012-2014, lecture cumulée probable) ; tranches 2002-2008 non lues, aucune valeur inventée.
  - Modèle rechargé relu contre le fichier d'attendu écrit avant modification : 1 919 valeurs, 0 écart.

### 0.201.57 - [#642](https://github.com/openfisca/openfisca-tunisia/pull/642)

* Correction de paramètres (indemnité spécifique mensuelle de 5 corps à chaîne de crans cumulée ; lot D. 2007-267, PR c).
* Zones impactées : `parameters/fonction_publique/{controle_general_domaines_etat,controle_general_finances,controle_general_services_publics,pharmaciens_de_la_sante_publique,cadre_commun_medecins_veterinaires}/*/indemnite_specifique_mensuelle.yaml` (21 grades, tous les échelons).
* Détails :
  - Transfert de 408 D (catégorie A1, décret n° 2007-267, effet 1er avril 2007) retranché de la 1re valeur postérieure (1er janvier 2013, ou 31 décembre 2010 pour les trois contrôles généraux ; base + somme de globaux qui ignorait le transfert) et des suivantes ; valeurs nulles laissées ; aucun barème absolu postérieur dans les références.
  - Pas de palier au 1er avril 2007 (paliers 2000-2012 absents) ; pharmacien biologiste déjà corrigé (PR a), non touché.
  - Modèle rechargé relu contre le fichier de résultats : 6 532 valeurs, 0 écart.

### 0.201.56 - [#641](https://github.com/openfisca/openfisca-tunisia/pull/641)

* Correction de paramètres (indemnité de sujétions pédagogiques des professeurs d'éducation physique et de jeunesse et sports ; cran de 2011 des maîtres auxiliaires A à D ; lot D. 2007-267, PR EPS).
* Zones impactées : `parameters/fonction_publique/{enseignants_education_physique,professeur_principal_jeunesse_sports,professeur_hors_classe_jeunesse_sports,maitres_auxiliaires_education}/*/indemnite_specifique_mensuelle.yaml` (9 grades, tous les échelons).
* Détails :
  - Professeur, professeur hors classe, principal, principal hors classe d'éducation physique et de jeunesse et sports : chaîne reconstruite texte par texte du niveau de 1995 (décrets n° 93-2506 et 93-2358 : 248 / 325 D) par tranches du 1er mai 1996 à 2007 (décrets n° 96-1916, 97-1127, 98-1287, 99-2198, 2000-1065, 2001-958, 2002-2827, 2003-1643, 2004-2111, 2005-3292, 2006-1786, 2007-1220), remplace l'ancrage sans texte du 27/10/1998 (et du 22/10/1999 pour le principal de jeunesse et sports) ; transfert de 340 D (A2) / 408 D (A1) au 1er avril 2007 (décret n° 2007-267) ; tranches de 2008 à 2010 (décrets n° 2008-4105, 2009-3222, 2010-1315 ; dates du 1er mai 2008 et 2009 à confirmer) ; cran de 2011 (+56 / +62 D, décret n° 2011-3344) ; tranches de 2012 et 2013 (+35 D deux fois, décret n° 2012-2986). Barème absolu de 2014 (décret n° 2014-2438) inchangé : écart de 31 D (A2) / 32 D (A1) avec la valeur nette cumulée du 1er janvier 2013, non expliqué par un texte lu.
  - Maîtres auxiliaires A à D : cran du 1er mai 2011 (+56 / +45 / +38 / +27 D, décret n° 2011-3319), reporté sur toutes les valeurs postérieures (aucun barème absolu).
  - Modèle rechargé relu contre le fichier de résultats : 6 288 valeurs, 0 écart.

### 0.201.55 - [#640](https://github.com/openfisca/openfisca-tunisia/pull/640)

* Correction de paramètres (indemnités spécifiques mensuelles, corps à valeur « à terme » : transfert au traitement de base du 1er avril 2007, décret n° 2007-267 ; 3e tranche 2005-2007 non transférée ; lot D. 2007-267, PR T3).
* Zones impactées : `parameters/fonction_publique/{conseillers_rapporteurs_contentieux_etat,conservation_de_la_propriete_fonciere,delegues_protection_enfance,enseignants_chercheurs_universites,enseignants_chercheurs_superieur_agricole,enseignants_technologues,enseignement_jeunesse_enfance,geologues,ingenieurs_des_administrations_publiques,inspecteurs_medicaux,medical_hospitalo_sanitaire,personnels_civils_enseignement_superieur_militaire,psychologues_administrations_publiques,redacteurs_actes_conservation_fonciere,urbanistes_de_l_administration,analystes_techniciens_informatique,architectes_de_l_administration,conseillers_educatifs}/*/indemnite_specifique_mensuelle.yaml` (75 grades, tous les échelons ; analyste, architecte et conseiller éducatif, corrigés en 0.201.52, contrôlés sans modification).
* Détails :
  - Décret n° 2007-267 du 12 février 2007 (art. 1-2, JORT n° 14 du 16 février 2007, p. 499) : transfert au 1er avril 2007 de A1 408, A2 340, A3 297, B 232, C 189,25, D 170 D. La valeur « à terme » du modèle (somme des tranches 2005-2007) incluait la 3e tranche, qui prend effet après le 1er avril (1er mai ou 1er juillet 2007 selon le corps ; décrets n° 2007-1490, 1494, 1496, 1038, 1039, 1665 à 1672, 1675, 1817, 1821, 1822, 2145) et n'est pas transférée.
  - Palier du 1er avril 2007 = valeur à terme − 3e tranche − transfert ; valeur à terme déplacée à la date d'effet de la 3e tranche (au lieu du 1er janvier ou du 31 décembre 2007) et réduite du transfert ; valeurs postérieures réduites du transfert (valeurs nulles inchangées).
  - Pour les valeurs à terme datées du 1er janvier 2007, la valeur du 1er janvier 2007 devient valeur à terme − 3e tranche (palier de la 2e tranche, en vigueur jusqu'au transfert ; probable, tranches 2005-2006 non lues).
  - Médecin major de la santé publique : la valeur du 3 août 2011 (décret n° 2011-1093, « restatement absolu ») et les suivantes sont laissées inchangées (barème absolu signalé dans la référence ; net ou non du transfert, indécidable).
  - Probable : imputation entière du transfert sur cette indemnité ; enseignants-chercheurs : décret n° 2007-1038 (taux plein), supérieur agricole rattaché par « grade équivalent ».
  - Modèle rechargé relu contre le fichier de résultats : 33 883 valeurs (78 grades), 0 écart.

### 0.201.54 - [#639](https://github.com/openfisca/openfisca-tunisia/pull/639)

* Amélioration technique (intégration continue ; aucun paramètre ni formule modifié).
* Zones impactées : `.github/workflows/tax-benefit.yml`, `.github/strip-arabic-labels.sh`.
* Détails :
  - openfisca-json-model 5.2.0 admet `label_ar` et `short_label_ar` (paramètres, unités) : la conversion DBnomics les garde.
  - Explorateur des paramètres : retrait des libellés arabes seulement si son verrou installe une version antérieure à 5.2.0 (cesse de lui-même au passage de l'explorateur à 5.2.0).

### 0.201.53 - [#638](https://github.com/openfisca/openfisca-tunisia/pull/638)

* Correction de paramètres (indemnités spécifiques mensuelles, risque de contagion : transfert au traitement de base du 1er avril 2007, décret n° 2007-267 ; lot D. 2007-267, PR b).
* Zones impactées : `parameters/fonction_publique/{infirmiers_de_la_sante_publique/{infirmier,infirmier_major},techniciens_superieurs_de_la_sante_publique/{technicien_superieur,technicien_superieur_major,technicien_superieur_principal}}_de_la_sante_publique/indemnite_specifique_mensuelle.yaml` (5 grades, 25 échelons chacun).
* Détails :
  - Paliers du 1er avril 2007 (valeur avant la 3e tranche, non transférée) et du 1er juillet 2007 (3e tranche, décret n° 2007-1673 du 5 juillet 2007, art. 1, JORT n° 56 du 13 juillet 2007, p. 2359 : A1 31, A2 28, A3 24,5, B 20 D) = valeur à terme du modèle − transfert (B 232, A2 340, A3 297, A1 408 D).
  - Toutes les valeurs postérieures (2010-07-01 à 2025-01-01) réduites du transfert ; aucun barème absolu postérieur trouvé.
  - Probable : imputation entière du transfert sur cette indemnité. Contrôle sur les grades d'éducation physique (décret n° 2014-2438) : chaîne sans transfert trop haute de 253-314 D, avec transfert trop basse de 87-94 D (cran 2011 probable non trouvé) ; inspection (lot 25) exacte avec transfert.

### 0.201.52 - [#637](https://github.com/openfisca/openfisca-tunisia/pull/637)

* Correction de paramètres (indemnités spécifiques mensuelles : transfert au traitement de base du 1er avril 2007, décret n° 2007-267 ; lot D. 2007-267, PR a).
* Zones impactées : `parameters/fonction_publique/{agents_de_conciliation,controleurs_reglements_municipaux,greffe_tribunal_administratif,greffes_cour_des_comptes,greffes_juridictions_ordre_judiciaire,maitres_auxiliaires_education,analystes_techniciens_informatique,architectes_de_l_administration,conseillers_educatifs,infirmiers_de_la_sante_publique,pharmaciens_de_la_sante_publique}/*/indemnite_specifique_mensuelle.yaml` (40 grades, tous les échelons).
* Détails :
  - Le décret n° 2007-267 du 12 février 2007 (art. 1-2, JORT n° 14 du 16 février 2007, p. 499) transfère au 1er avril 2007 une partie des indemnités spécifiques au traitement de base : A1 408, A2 340, A3 297, B 232, C 189,25, D 170 D. Les valeurs postérieures du modèle n'en tenaient pas compte (identité du lot 25 : inspection pédagogique, 1 248 + 160 = 1 408).
  - Corps de paliers annuels exacts (conciliation, règlements municipaux, greffes ×3, maîtres auxiliaires ; 32 grades) : palier du 1er avril 2007 = dernière valeur avant − transfert, toutes les valeurs postérieures réduites du transfert ; aucun barème absolu postérieur n'a été trouvé dans les références (les « montants absolus » cités pour la Cour des comptes sont des crans). Valeurs nulles (extinction) inchangées.
  - Dix grades de l'échantillon du lot (analyste, architecte, conseiller éducatif, auxiliaire de la santé publique, huissier des juridictions, attaché d'inspection des règlements municipaux, maître auxiliaire A, pharmacien biologiste) : valeurs du lot appliquées, avec les paliers de 3e tranche de 2007 (1er mai / 1er juillet 2007) et la valeur du 1er janvier 2007 ramenée à sa date réelle.
  - Non posé (indécidable, chaîne lacunaire) : adjoint technique (cadres techniques), administrateur conseiller du service social (2007-04-01 et 2010-07-01), palier du 1er avril 2007 du pharmacien biologiste.
  - Probable : imputation entière du transfert sur cette indemnité ; valeur d'avant des trois conciliateurs (valeur du 1er juillet 2004, tranches 2005-2006 absentes).
  - Modèle rechargé relu contre le fichier de résultats : 23 629 valeurs, 0 écart.
  - Aucune formule ni aucun test ne lit ces paramètres.

### 0.201.51 - [#636](https://github.com/openfisca/openfisca-tunisia/pull/636)

* Correction de paramètres et création de paramètres (indemnités spécifiques mensuelles : inspection pédagogique, conseillers des services publics, animateurs culturels, jeunesse et sports ; lot 25).
* Zones impactées : `parameters/fonction_publique/{personnels_de_l_inspection_pedagogique,conseillers_services_publics,animateurs_culturels}/*/{indemnite_specifique_mensuelle,traitement_de_base}.yaml` ; nouveaux : quatre grades d'animateurs culturels, nœud `parameters/fonction_publique/enseignants_education_physique_jeunesse_sports/` (403 lignes du lot appliquées, 4 878 valeurs échelon par date relues).
* Détails :
  - Inspection pédagogique : chaîne 2002-2018 posée (18 paliers du 1er mai 2002 au 1er avril 2018) avec le transfert de 408 D au traitement de base du 1er avril 2007 (décret n° 2007-267, art. 1-2). Le barème du décret gouvernemental n° 2017-347/349 (JORT n° 20 du 10 mars 2017) est le cliché au 1er juillet 2016 (niveau au 1/1/2013 + 50 + 60 + 50 : identité exacte sur trois grades). Valeurs 2015 : 1 298 / 1 044 / 879 D (le modèle sous-estimait de 279 / 199 / 159 D) ; inspecteur général : 1 408 D et non 1 658 D (rang nouveau « expert »), valeurs de 2019 à 2025 abaissées de 90 D ; inspecteurs et principaux : relèvement de 160 D en 2019-2025 (lecture cumulative, probable).
  - Conseillers des services publics : chaîne 1998-2013 posée (17 paliers) avec le transfert de −408 D du 1er avril 2007 ; paliers établis, niveaux absolus probables (ancre : décret n° 2014-61). L'échelon 1 n'est plus cité depuis le 1er avril 2014 : valeur indécidable, non posée.
  - Animateurs culturels : quatre grades créés par le décret gouvernemental n° 2017-67 (JORT n° 5 du 17 janvier 2017) : professeur principal émérite et professeur émérite, avec ou sans classe exceptionnelle ; 25 échelons, traitement de base (décret n° 2007-268) et indemnité 1 087 / 967 / 943 / 853 D (décret gouvernemental n° 2017-69, art. 3) avec crans cumulés (probable). Grades « hors classe » et « principal hors classe » portés à 25 échelons au 2017-01-17 (décrets gouvernementaux n° 2017-67 et 2017-68) : échelon n = niveau n. Référence de 2017-69 corrigée (texte français, pages).
  - Jeunesse et sports : nouveau paramètre distinct `indemnite_specifique_mensuelle_distincte` (décret n° 2014-2149, décrets gouvernementaux n° 2015-1229, 2015-2720 et 2019-759) : trois régimes à montant uniforme (240 D à terme). Aucune formule ne le lit.
  - Non posé : inspecteur principal de la vie scolaire après 2017-01-01 (indécidable) ; cadres des métiers du sport (date d'effet de l'extension indécidable) ; « spécifique » de 2016-1 pour ces corps.
  - Modèle rechargé relu contre les fichiers de résultats : 4 878 valeurs, 0 écart. Établi : paliers et identités ; probable : cumul des crans de 2017-2018 et de 2019 à 2025, applicabilité du +35 D de 2013 aux animateurs.
  - Aucune formule ni aucun test ne lit ces paramètres.

### 0.201.50 - [#635](https://github.com/openfisca/openfisca-tunisia/pull/635)

* Correction de paramètres (indemnités spécifiques mensuelles : conseillers des services publics, animateurs culturels, jeunesse et sports ; lot 24).
* Zones impactées : `parameters/fonction_publique/{conseillers_services_publics,animateurs_culturels,personnels_enseignants_jeunesse_sports}/*/indemnite_specifique_mensuelle.yaml` (31 fichiers ; 183 lignes du lot, 3 053 valeurs échelon par date).
* Détails :
  - Conseillers des services publics : chaîne 2015-01-01 (+50 D, décret gouvernemental n° 2015-462), 2016-01-01 (+60), 2016-07-01 (+50), 2017-01-01 (+60), 2017-04-01 (+50) et 2018-04-01 (+50) (décret gouvernemental n° 2016-1) posée pour les échelons 2 à 25. Le tableau du décret gouvernemental n° 2017-813 (JORT n° 54 du 7 juillet 2017, p. 2351 : 966 / 1 220 / 1 396 / 1 766 D) est le cliché au 1er juillet 2016 (806 + 160, 1 060 + 160, 1 236 + 160) : il crée en plus la tranche des échelons 13 et plus (+370 D, posée au 2017-07-07, publication, aucune clause d'effet). Valeurs du 2019-03-01 à 2025-01-01 relevées de 320 D (échelons 2 à 12) et de 690 D (échelons 13 à 25).
  - Animateurs culturels : tranche de 35 D du 1er janvier 2013 omise (le tableau du décret n° 2014-2438 vaut le décret n° 2012-3084 + 35 D) ; paliers de 2016 et crans de 2017-2018 ajoutés ; le barème du décret gouvernemental n° 2017-69 (JORT n° 5 du 17 janvier 2017) intègre déjà le décret gouvernemental n° 2015-462 et le palier de 2016 : pas de +50 D. La date du 6 janvier 2017 (signature) est remplacée par le 1er janvier 2017 (effet du palier général de 2016-1). Valeurs de 2019 à 2025 relevées de 160 D (145 D pour le professeur adjoint).
  - Jeunesse et sports : paliers généraux du décret gouvernemental n° 2016-1 (art. 2) ajoutés au 2016-01-01 (au 2016-01-26 pour les deux classes exceptionnelles, valeur relevée) et au 2017-01-01 ; valeurs de 2019 à 2025 inchangées (le barème du décret gouvernemental n° 2019-958 les intègre). Le « spécifique » de 2016-1 (art. 3) n'est pas retenu.
  - Contrôle : presse du 29 avril 2020 confirmant les montants du décret gouvernemental n° 2017-813 ; crans de 2017-2018 non confirmés par une source indépendante, aucune contradiction. Montants et identités arithmétiques : établis ; cumul des crans : probable.
  - Non modifié : inspection pédagogique (indécidable : la chaîne 2002-2014 n'est pas modélisée) ; les quatre grades d'animateurs absents (853, 943, 967, 1 087 D) ne sont pas créés ; indemnité spécifique des conseillers avant le 2014-04-01 (valeur 0, chaîne 1998-2014 à reconstituer).
  - Modèle rechargé relu contre le fichier de résultats : 3 053 valeurs, 0 écart.
  - Aucune formule ni aucun test ne lit ces paramètres.

### 0.201.49 - [#634](https://github.com/openfisca/openfisca-tunisia/pull/634)

* Correction de paramètres (indemnités spécifiques mensuelles, décret gouvernemental n° 2015-462 ; lot 23 bis).
* Zones impactées : `parameters/fonction_publique/enseignants_lycees/{professeur_de_l_enseignement_hors_classe,professeur_de_l_enseignement_principal_hors_classe,professeur_de_l_enseignement_secondaire_emerite,professeur_principal_emerite}/indemnite_specifique_mensuelle.yaml` (24 blocs d'échelons, 216 valeurs).
* Détails :
  - Échelons 21 à 25 (professeur de l'enseignement hors classe, principal hors classe, secondaire émérite) et 17 à 25 (professeur principal émérite), créés le 2015-09-04 (décret gouvernemental n° 2015-1165, JORT n° 71 du 4 septembre 2015, p. 2116-2117) : valeurs relevées de +50 D aux neuf dates (2015-09-04 à 2025-01-01), soit la valeur de l'échelon 1 du grade. Le décret gouvernemental n° 2015-1164 (même JORT, p. 2115) fixe l'indemnité par grade et reprend les montants de 2013 sans le +50 du décret gouvernemental n° 2015-462 (JORT n° 51 du 26 juin 2015, art. 1, p. 1625), que les échelons plus bas avaient reçu au lot 23. Indice : le décret gouvernemental n° 2017-990 relève à part de 50 D les grades « classe exceptionnelle ».
  - Montant et identité de l'indemnité : établis ; applicabilité et cumul : probables, non confirmés par une grille indépendante (contrôle : rien trouvé, aucune contradiction).
  - Aucune formule ni aucun test ne lit ces paramètres.

### 0.201.48 - [#633](https://github.com/openfisca/openfisca-tunisia/pull/633)

* Correction de paramètres (indemnités spécifiques mensuelles, décret gouvernemental n° 2015-462 ; lot 23).
* Zones impactées : `parameters/fonction_publique/*/*/indemnite_specifique_mensuelle.yaml` (304 fichiers, 60 corps).
* Détails :
  - Décret gouvernemental n° 2015-462 du 24 juin 2015 (JORT n° 51 du 26 juin 2015, art. 1 p. 1625, liste des 41 indemnités p. 1626-1627 ; arabe seul ; décret « au titre de 2014 ») : +50 D à compter du 1er janvier 2015 sur les indemnités spécifiques de la liste fermée de l'article 1. Valeur ajoutée (ou relevée) au 2015-01-01 et +50 D sur toutes les valeurs postérieures non nulles (lecture cumulative probable : aucune clause de non-cumul avec le décret gouvernemental n° 2016-1 ni les relèvements de 2019-2025). 75 591 couples (paramètre × échelon × date) ; note de documentation par fichier et dans la référence de chaque date.
  - Applicabilité de l'indemnité du corps à la liste : rapprochement par les visas, probable (même liste que le décret gouvernemental n° 2016-1). Montant et date : établis (texte lu).
  - Deux grades « classe exceptionnelle » du secondaire (`enseignants_lycees`) : 833 et 977 D (décret gouvernemental n° 2017-990, JORT n° 73 du 12 septembre 2017, p. 3114) au lieu de 783 et 927 D au 2015-09-04, valeurs suivantes relevées de +50 D.
  - Non modifié : valeurs « à instruire » (201 lignes : animateurs culturels, inspection pédagogique, jeunesse et sports après leur nouveau barème), `conseillers_services_publics` (à relire avec le décret gouvernemental n° 2017-813), `travailleurs_sociaux` et `service_social_administrations_publiques` (lot 22), échelons 21 à 25 des grades du secondaire créés le 2015-09-04, corps sans base au 31 décembre 2014.
  - Contrôle contre une grille indépendante : rien trouvé (0/3, aucune contradiction) ; lecture cumulative non confirmée par une grille indépendante.
  - Aucune formule ni aucun test ne lit ces paramètres.

### 0.201.47 - [#632](https://github.com/openfisca/openfisca-tunisia/pull/632)

* Correction de paramètres (service social, travailleurs sociaux, enseignants des écoles primaires ; lot 22).
* Zones impactées : `parameters/fonction_publique/{service_social_administrations_publiques,travailleurs_sociaux,enseignants_ecoles_primaires}/**` (indemnités spécifiques, traitements de base, `index.yaml`), 4 nouveaux fichiers `traitement_de_base.yaml` dans `enseignants_ecoles_primaires`.
* Détails :
  - Service social des administrations publiques : les six grades reclassés par le décret n° 2013-304 du 11 janvier 2013 (art. 32, JORT n° 7 du 22 janvier 2013, p. 379) dans le corps des travailleurs sociaux ont leurs séries arrêtées au 2013-01-22 (valeur nulle, convention du dépôt pour un grade éteint) : indemnité et traitement de base ; les valeurs de 2016 à 2025 (crans du décret gouvernemental n° 2016-1), doublons du grade nouveau, sont retirées. Établi ; date = publication (aucune clause d'effet) : probable. L'animatrice sociale (art. 34) est conservée.
  - Décret n° 2014-1780 du 19 mai 2014 (JORT n° 42 du 27 mai 2014, p. 1347), absent jusqu'ici : indemnité de service social fixée à compter du 1er avril 2014, y compris pour les animatrices sociales (406,5 D ; travailleurs sociaux : 437 à 707 D). Décret gouvernemental n° 2015-462 du 24 juin 2015 (JORT n° 51 du 26 juin 2015, p. 1625-1626, arabe) : +50 D au 1er janvier 2015 sur l'allocation de service social, pour ces sept grades seulement (la portée sur les autres indemnités du tableau reste à instruire). Les valeurs de 2016 à 2025 sont relevées de l'écart (180 D pour l'animatrice avant 2018 ; 185 à 261 D pour les travailleurs sociaux), les crans de 2016-1 s'ajoutant à la base du 31 décembre 2015. Animatrice sociale : crans du décret gouvernemental n° 2018-529 (+75 D en 2018 et en 2019) ajoutés, probable (la formule de ce décret est celle du décret n° 2014-1780, qui l'inclut). Montants et dates établis ; cumuls et applicabilité à l'animatrice : probable.
  - Primaire, traitement de base des quatre grades ajoutés au lot 21 : niveaux de la grille du décret n° 97-1832 modifié par le décret n° 2007-268 (A2 : professeur hors classe émérite, niveaux 8 à 25 ; professeur hors classe, niveaux 6 à 25 ; décret gouvernemental n° 2015-521, JORT n° 51 du 26 juin 2015, p. 1343 ; professeur émérite classe exceptionnelle, A1, niveaux 6 à 25 ; professeur hors classe émérite classe exceptionnelle, A2, niveaux 8 à 25 ; décret gouvernemental n° 2019-214, JORT n° 20 du 8 mars 2019, p. 757-758, arabe). Dates de publication (2015-06-26, 2019-03-08), aucune clause d'effet : probable.
  - Primaire, catégorie : texte de `documentation` corrigé en A1 pour le professeur émérite, le professeur principal et le professeur principal hors classe (décret n° 2013-2225, art. 2 ; décret gouvernemental n° 2015-520 et 2019-213) ; les valeurs étaient déjà celles de la colonne A1.
  - Primaire, grade « maître » : séries (indemnité et traitement de base) arrêtées au 2015-09-01 (décret gouvernemental n° 2015-520, art. 4, JORT n° 51 du 26 juin 2015, p. 1341 : intégration des maîtres ; le jour est probable) ; valeurs de 2016 à 2025 retirées. Maître de l'éducation manuelle et technique : non modifié (indécidable).
  - Jeunesse et sports : rien (crans 2016-2018 indécidables).
  - Aucune formule ni aucun test ne lit ces paramètres.

### 0.201.46 - [#631](https://github.com/openfisca/openfisca-tunisia/pull/631)

* Correction de paramètres (enseignants des écoles primaires, travailleurs sociaux, enseignants de la jeunesse et des sports ; lot 21).
* Zones impactées : `parameters/fonction_publique/{enseignants_ecoles_primaires,travailleurs_sociaux,personnels_enseignants_jeunesse_sports}/**/indemnite_specifique_mensuelle.yaml`, `parameters/fonction_publique/enseignants_ecoles_primaires/indemnite_mensuelle_specifique_2014_3774.yaml` (nouveau), 4 nouveaux grades du primaire, `maitre_principal/index.yaml`.
* Détails :
  - Décret n° 2014-3774 du 9 octobre 2014 (JORT n° 85 du 21 octobre 2014, p. 2795) : nouveau paramètre distinct `indemnite_mensuelle_specifique_2014_3774` (30, 60, 90 D en janvier 2015, 2016, 2017 ; montant uniforme, tous les grades du primaire du ministère de l'éducation ; cumul avec les sujétions et le décret gouvernemental n° 2016-1 : probable). Titre arabe du décret : « منحة شهرية خاصة ». Aucune formule ne lit ce paramètre.
  - Les paramètres `indemnite_specifique_mensuelle` des 11 grades du primaire portent en réalité l'indemnité de sujétions pédagogiques (décret n° 2013-2227, art. 3) : libellés (« منحة التكاليف البيداغوجية »), descriptions et notes corrigés ; nom du fichier conservé.
  - Primaire : maître principal 459,5 D (et non 459) et catégorie A3 (crans +55/+45/+55/+45/+45 puis relèvements de 2019 à 2025 du maître d'application A3 : probable) ; maître d'application principal 541,5 D (et non 541) ; grades A1 (professeur émérite, professeur principal, professeur principal hors classe) : relèvements du décret n° 2022-797 de +100 D (et non +90 D) en 2022, 2024 et 2025.
  - Primaire : quatre grades nouveaux, indemnité de sujétions seule (professeur hors classe émérite 693 D et professeur hors classe 623 D, décret gouvernemental n° 2015-522 ; professeur émérite classe exceptionnelle 1 187 D et professeur hors classe émérite classe exceptionnelle 1 083 D, décret gouvernemental n° 2019-215, valeurs finales de mars 2019 : probable). Le traitement de base de ces grades n'est pas encore porté (niveaux des décrets gouvernementaux n° 2015-521 et 2019-214) : à reconstituer.
  - Travailleurs sociaux (6 grades) : +75 D au 1er janvier 2018 et +75 D au 1er janvier 2019 (décret gouvernemental n° 2018-529, JORT n° 50 du 22 juin 2018, p. 2808), cumulés (+150 D de 2019-03-01 à 2025) ; cumul avec 2016-1 : probable. `service_social_administrations_publiques` non touché (grades remplacés par le décret n° 2013-304 : à reprendre).
  - Jeunesse et sports (27 grades) : valeur de mars 2019 du décret gouvernemental n° 2019-958 datée du 1er mars 2019 (et non du 1er novembre 2019, date de publication), relèvements suivants décalés de +170 D (A1, A2) ou +160 D (A3) ; bases du décret n° 2014-2438 au 11 juillet 2014 ; grades « classe exceptionnelle » du décret gouvernemental n° 2016-153 aux montants de 977 et 833 D du décret gouvernemental n° 2018-842 (rétroactif au 26 janvier 2016) ; EPS écoles primaires « hors classe émérite » 953 D et « hors classe » 883 D (et non 713). Aucun cran du décret gouvernemental n° 2016-1 pour ces corps : indécidable.
  - Aucune formule ni aucun test ne lit ces paramètres.

### 0.201.45 - [#630](https://github.com/openfisca/openfisca-tunisia/pull/630)

* Correction de paramètres (indemnités spécifiques mensuelles de 54 corps de la fonction publique : décret gouvernemental n° 2016-1 ; lot 20).
* Zones impactées : `parameters/fonction_publique/<corps>/<grade>/indemnite_specifique_mensuelle.yaml` (274 fichiers).
* Détails :
  - Décret gouvernemental n° 2016-1 du 5 janvier 2016 (JORT n° 2 du 5 janvier 2016, p. 33-34) : cinq tranches cumulatives (1er janvier et 1er juillet 2016, 1er janvier et 1er avril 2017, 1er avril 2018) ajoutées à la valeur de base du 31 décembre 2015 (A1 et A2 : 60 / 50 / 60 / 50 / 50 D ; A3 : 55 / 45 / 55 / 45 / 45 D ; B : 50 / 45 / 50 / 45 / 45 D ; C et D : 50 / 35 / 50 / 35 / 35 D). Les valeurs déjà présentes du 1er mars 2019 à 2025 sont relevées du cumul (+270 D pour A1 et A2, +245 D pour A3, +235 D pour B, +205 D pour C et D) : lecture cumulative, probable. Les valeurs de 2019-2025 n'intégraient pas déjà ces tranches (contrôle sur tous les grades).
  - Enseignants des écoles préparatoires et des lycées (`enseignants_lycees`) et enseignants de langue anglaise et d'informatique : deux tranches seulement (art. 2, 1er janvier 2016 et 1er janvier 2017 : +60 D chacune, soit +120 D relevés de 2019 à 2025) ; l'art. 3 n'est pas appliqué, l'art. 4 le déclarant non cumulable avec la majoration du décret gouvernemental n° 2015-1162 du 3 septembre 2015 (lecture probable).
  - Maîtres principaux d'éducation physique et sportive : valeur de 459,5 D datée du 11 juillet 2014 (décret n° 2014-2438, même montant que le décret gouvernemental n° 2016-153, date de publication : probable) au lieu du 26 janvier 2016.
  - Non appliqué : corps de valeur nulle (aucune ISM au modèle), corps exclus ou à instruire par le juriste ; voir la description de la PR.
  - Lecture cumulative non confirmée par une grille indépendante : aucune grille, aucun bulletin ni simulateur postérieur à 2018 donnant l'indemnité spécifique seule n'a été trouvé (recherche du 29 décembre 2026) ; aucune source ne la contredit. Pour les maîtres du primaire, les décrets n° 2015-522 et 2019-215 ne visent que des grades supérieurs, et l'art. 4 du décret 2016-1 ne vise que le décret n° 2015-1162 : lecture actuelle confirmée (établi).
  - Aucune formule ni aucun test ne lit ces paramètres.

### 0.201.44 - [#629](https://github.com/openfisca/openfisca-tunisia/pull/629)

* Correction de paramètres (indemnités spécifiques mensuelles : contrôle économique, enseignants d'éducation physique et de jeunesse et sports, inspection du travail et de conciliation ; lot 19).
* Zones impactées : `parameters/fonction_publique/{controle_economique,enseignants_education_physique,professeur_hors_classe_jeunesse_sports,professeur_principal_jeunesse_sports,inspection_du_travail_et_de_conciliation}/**/{indemnite_specifique_mensuelle,traitement_de_base}.yaml` (19 fichiers).
* Détails :
  - Décret gouvernemental n° 2016-1 du 5 janvier 2016 (JORT n° 2 du 5 janvier 2016, p. 33-34) : cinq tranches cumulatives (1er janvier et 1er juillet 2016, 1er janvier et 1er avril 2017, 1er avril 2018) ajoutées aux corps du lot (A1 et A2 : 60 / 50 / 60 / 50 / 50 D ; A3 : 55 / 45 / 55 / 45 / 45 D ; B : 50 / 45 / 50 / 45 / 45 D). Non appliqué aux autres corps du modèle.
  - Contrôle économique (6 grades) : indemnité de recherches économiques (le décret n° 2013-3114 dit « enquêtes économiques » en français) ; crans des décrets n° 2019-209, 2019-1133 et 2020-767 ajoutés, valeurs du décret n° 2022-797 relevées du cumul (lecture cumulative : probable).
  - Éducation physique et jeunesse et sports (5 grades) : valeur du décret n° 2014-2438 posée au 11 juillet 2014 (publication, probable) au lieu du 26 janvier 2016 ; crans 2016-1, 2019-209 (cumulé), 2019-1133, 2020-767, 2022-797. Baisse de 2010 à 2014 non expliquée (indécidable) ; tranches 2012-2013 non posées.
  - Inspection du travail et de conciliation (4 grades) : série de l'indemnité de l'inspection et de conciliation du 1er juillet 2010 (décret n° 2010-2770) à 2025 (décrets n° 2011-3314, 2012-2968, 2014-1779, puis crans généraux) à la place de la valeur nulle du 29 octobre 2010 ; `traitement_de_base` daté du 1er juillet 2010 (décret n° 2010-2768, art. 24), valeurs inchangées.
  - Aucune formule ni aucun test ne lit ces paramètres.

### 0.201.43 - [#628](https://github.com/openfisca/openfisca-tunisia/pull/628)

* Correction de paramètres (conciliation et règlements municipaux : arrêts et tranches ; greffes des juridictions judiciaires 1999-2001 ; lot 18).
* Zones impactées : `parameters/fonction_publique/{agents_de_conciliation,controleurs_reglements_municipaux}/*/{indemnite_specifique_mensuelle,traitement_de_base}.yaml`, `parameters/fonction_publique/greffes_juridictions_ordre_judiciaire/*/indemnite_specifique_mensuelle.yaml` (23 fichiers).
* Détails :
  - Agents de conciliation : le décret n° 2010-2768 (art. 24, JORT n° 87 du 29 octobre 2010, p. 2986) prend effet au 1er juillet 2010 (établi) : l'arrêt de l'indemnité spécifique passe du 29 octobre au 1er juillet 2010 ; la valeur 683 / 693 du 1er juillet 2010 (augmentation 2008-2010 ajoutée en bloc) est retirée ; tranches +46 D ajoutées aux 1er juillet 2008 (décret n° 2008-4069) et 2009 (décret n° 2009-2377) : 590 / 636 D (général : 600 / 646 D). `traitement_de_base` des trois grades arrêté au 1er juillet 2010.
  - Règlements municipaux : `traitement_de_base` des quatre grades arrêté au 8 juin 2012 (décret n° 2012-518, publication, aucune clause d'effet : probable).
  - Greffes judiciaires (indemnité de procédure) : niveau du 6 août 1999 relevé au niveau de loi du 1er juillet 1999 (404,5 / 335,5 / 293,5 / 236 / 166,75 / 150,75 D, décret n° 99-2311), tranche du 1er juillet 2000 ajoutée (décrets n° 2000-1452 et 2000-2452), tranche du 1er janvier 2001 déplacée au 1er juillet 2001 (décret n° 2001-1149) avec les niveaux de loi 468,5 à 180,75 D ; administrateurs général et en chef datés du 1er juillet 2001 (508,5 / 488,5 D).
  - Règlements municipaux, indemnité de contrôle : inspecteur, tranches 2004-2010 posées aux 1er juillet (+29 omis en 2004, décrets n° 2004-1934 à 2010-1824) et cran de 2011 recalé à 762,5 D ; valeur de 451 D datée de la publication du décret n° 2004-1327 (15 juin 2004, probable). Attaché, contrôleur, surveillant : tranche de 2007 au 1er juillet 2007 (décret n° 2007-1942) au lieu du 1er janvier, tranche du 1er juillet 2008 (décret n° 2008-4066) ajoutée.
  - Aucune formule ni aucun test ne lit ces paramètres.

### 0.201.42 - [#627](https://github.com/openfisca/openfisca-tunisia/pull/627)

* Correction de paramètres (indemnités spécifiques mensuelles de deux corps éteints : agents de conciliation, contrôleurs des règlements municipaux ; lot 17).
* Zones impactées : `parameters/fonction_publique/{agents_de_conciliation,controleurs_reglements_municipaux}/*/indemnite_specifique_mensuelle.yaml` (161 paramètres modifiés : 61 et 100).
* Détails :
  - Agents de conciliation (61 paramètres) : corps intégré à l'inspection du travail par le décret n° 2010-2768, art. 20-21 (JORT n° 87 du 29 octobre 2010, p. 2986). La série s'arrête au 29 octobre 2010 (valeur nulle, date de publication ; art. 3 non lu : probable). Dernière valeur conservée : 1er juillet 2010.
  - Contrôleurs des règlements municipaux (100 paramètres) : corps supprimé par le décret n° 2012-518 du 2 juin 2012, art. 1-2 (JORT n° 45 du 8 juin 2012, p. 1376 ; intégration à la sûreté nationale). La série s'arrête au 8 juin 2012 (valeur nulle, date de publication ; art. 3 non lu : probable). Dernière valeur conservée : 1er février 2011.
  - Convention du lot 16 (`value: null` à la date d'arrêt, référence au décret, note d'en-tête). Aucune valeur postérieure à retirer : les séries finissaient avant les dates d'arrêt. Aucune formule ni aucun test ne lit ces paramètres. Les `traitement_de_base` des deux corps ne sont pas touchés.

### 0.201.41 - [#626](https://github.com/openfisca/openfisca-tunisia/pull/626)

* Correction de paramètres (indemnités spécifiques mensuelles : décrets de majoration 2020 restants, chercheurs agricoles, greffes du tribunal administratif ; lot 16).
* Zones impactées : `parameters/fonction_publique/{controle_general_domaines_etat,enseignants_chercheurs_universites,geologues,urbanistes_de_l_administration,conseillers_services_publics,medecins_dentistes_hospitalo_sanitaires,medecins_dentistes_sante_publique,chercheurs_agricoles_et_de_peche,greffe_tribunal_administratif}/**/indemnite_specifique_mensuelle.yaml` (842 paramètres modifiés).
* Détails :
  - Décrets de majoration de 2020, tableaux lus au fascicule : quatre tranches cumulatives « à compter du » 1er janvier 2020, 1er juillet 2020, 1er janvier 2021 et 1er juillet 2021. Décret n° 2020-141 (JORT n° 18 du 3 mars 2020, p. 636 ; contrôleur 145 / 135 / 135 / 135 D, adjoint 114 / 112 / 112 / 112 D) et décret n° 2020-142 (JORT n° 19 du 6 mars 2020, p. 646 ; maître-assistant 164 / 162 / 162 / 162 D, assistant 114 / 112 / 112 / 112 D) : le total (550, 450, 650, 450 D) posé jusqu'ici au seul 1er juillet 2021 est remplacé par les quatre tranches ; valeur finale inchangée (98 paramètres du lot 15 non scindés).
  - Décret n° 2020-100 (géologues ; JORT n° 16 du 25 février 2020, p. 547 de la traduction française, pagination propre) : tranches 195 / 185 / 185 / 185 D (général, 750 D), 145 / 135 / 135 / 135 D (en chef, 550 D), 114 / 112 / 112 / 112 D (principal, 450 D), 75 ×4 (géologue, 300 D) ; le total du 1er juillet 2021 est remplacé. Les crans des décrets n° 2019-209 (1er mars 2019) et 2019-1133 (1er janvier 2020), absents du modèle pour ces quatre grades, sont ajoutés (+90 D chacun, probable : grade de la liste de l'art. 1, catégorie lue au modèle) ; le décret n° 2020-767 omet la géologie. Valeurs à partir du 1er juillet 2021 : +180 D (2025 comprise). Géologue adjoint et divisionnaire : non visés, non touchés.
  - Décret n° 2020-101 (urbanistes ; JORT n° 16, p. 548 de la traduction française) : mêmes tranches ajoutées (général, en chef, principal, urbaniste ; divisionnaire non visé). Valeurs à partir du 1er juillet 2021 : +750 / +550 / +450 / +300 D, 2025 comprise.
  - Décret n° 2020-114 (conseillers des services publics ; JORT n° 17 du 28 février 2020, p. 565) : tranches selon l'échelon (13e et suivants 750 D ; 10e à 12e 650 D ; 6e à 9e 550 D ; 3e à 5e 450 D), échelons 3 à 25 (23 paramètres). Échelon 2 non touché (tranche non lue pour cet échelon).
  - Décret n° 2020-85 (médecins dentistes hospitalo-sanitaires à plein temps ; JORT n° 14 du 18 février 2020, p. 508) : tranches selon le grade (spécialiste major 250 ×4, spécialiste principal 200 ×4, spécialiste 175 ×4, major 150 ×4 ; principal 145 / 135 / 135 / 135 ; dentiste 125 ×4 D) ajoutées dans `medecins_dentistes_hospitalo_sanitaires` et dans son doublon `medecins_dentistes_sante_publique` (mêmes valeurs). Valeurs 2025 : +1 000 à +500 D.
  - Chercheurs agricoles (97 paramètres) : corps supprimé par le décret n° 2015-709 du 13 janvier 2015 (art. 1, JORT n° 11 du 6 février 2015, p. 403 ; agents intégrés dans le supérieur agricole). La série s'arrête au 6 février 2015 (valeur nulle, date de publication : aucune clause d'effet) ; les valeurs de 2021 à 2025, copie de celles du supérieur agricole, sont retirées.
  - Greffes du tribunal administratif, indemnité de procédure (186 paramètres) : niveaux de 1993 à 2014 lus par le juriste (décret n° 93-151, JORT n° 9 du 2 février 1993, p. 175 ; relèvements du décret n° 93-2306, JORT n° 89 du 23 novembre 1993, p. 1940, aux 1er juillet 1993, 1994 et 1995 ; décrets annuels au 1er juillet 1996-2001, tranches 2002-2010 dont +13 D au 1er janvier 2006, décret n° 2012-2960 : +35 D au 1er juillet 2012 et +35 D au 1er janvier 2013 ; décret n° 2014-2597 en lecture A, +20 / +15 D au 1er janvier 2014, la lecture B, trois crans, étant probable et ouverte). Les entrées lissées 2004-10-22, 2007-01-01, 2010-01-01 et 2016-01-01 des six grades de base sont remplacées par 23 dates de 1993-02-02 à 2014-01-01 (administrateur conseiller : 188,5 D en 1993, 923,5 D en 2014). Administrateurs général et en chef : niveaux 2004-2008 non trouvés, valeurs du modèle conservées ; seules les hausses de 2012-2013 sont posées (+35 / +70 D). Valeurs de 2019 à 2025 relevées de l'écart cumulé (administrateur conseiller +165 D, administrateur +156, greffier principal +142, greffier +126, greffier adjoint +115, huissier +110, administrateur en chef +70, administrateur général +35 D).
  - Non touchés : décret n° 2020-79 (ingénieurs formateurs en agriculture et pêche : aucun fichier), décret n° 2020-84 (pharmaciens hospitalo-sanitaires : correspondance grade-fichier probable seulement), décret n° 2015-14 (indemnité de permanence du greffe : absente du modèle), supérieur agricole (saut de 2021 sans décret propre), lecture B du décret n° 2014-2597.

### 0.201.40 - [#625](https://github.com/openfisca/openfisca-tunisia/pull/625)

* Correction de paramètres (indemnités spécifiques mensuelles : crans généraux 2019-2022 ajoutés aux échelons sans date après 2019, inspecteur principal de la vie scolaire, décrets de majoration 2020-73 à 2020-143 étalés en quatre tranches ; lot 15).
* Zones impactées : `parameters/fonction_publique/{enseignants_ecoles_primaires,service_social_administrations_publiques,conservation_de_la_propriete_fonciere,redacteurs_actes_conservation_fonciere,conseillers_services_publics,personnels_de_l_inspection_pedagogique,ingenieurs_des_administrations_publiques,medecins_hospitalo_universitaires,pharmaciens_hospitalo_universitaires,medecins_dentistes_hospitalo_universitaires,medical_hospitalo_sanitaire,controleurs_reviseurs_commande_publique,controle_etat_presidence,controle_depenses_publiques,controle_general_services_publics,controle_general_domaines_etat,enseignants_chercheurs_universites,enseignants_technologues}/**/indemnite_specifique_mensuelle.yaml` (1 754 paramètres modifiés).
* Détails :
  - Barème général (montants mensuels en dinars, cumulatifs, ajoutés à l'indemnité servie) : décret gouvernemental n° 2019-209 (1er mars 2019) A1 90, A2 90, A3 80, B 75, C/D 70 ; n° 2019-1133 (1er janvier 2020) 90, 90, 90, 80, 65 ; n° 2020-767 (1er août 2020) 90, 90, 75, 70, 70 ; décret n° 2022-797 (1er octobre 2022, 1er janvier 2024, 1er janvier 2025) A1 100 ×3, A2 90 ×3, A3 73, 73, 74, B 70 ×3, C/D 65 ×3. Références du lot 13 (art. et pages inchangés).
  - Échelons à valeur non nulle sans date après 2019, qui n'avaient aucun des quatre décrets (729 paramètres). Primaire, indemnité de sujétions pédagogiques (255 ; décret n° 2013-2227, art. 3) et service social (161 ; décret n° 2012-2967) : les quatre décrets. Conservation de la propriété foncière, opérations foncières (186 ; décret n° 2012-2984) et rédacteurs d'actes, rédaction (103 ; décret n° 2012-2983) : 2019-209, 2019-1133, 2020-767 (le décret n° 2022-797 ne liste pas ces indemnités). Conseillers des services publics (24) : 2019-209, 2019-1133, 2022-797 (le décret n° 2020-767 ne liste pas cette indemnité). Catégorie de chaque grade : celle du statut telle que donnée par le juriste d'après la grille du modèle (à revérifier au statut). Valeur 2025 augmentée de 205 à 570 D selon le grade et le corps.
  - Inspecteur principal de la vie scolaire (22 paramètres) : décret n° 2012-2971 du 29 novembre 2012 (JORT n° 97 du 7 décembre 2012, p. 3135, page à confirmer) +35 D au 1er mai 2012 et +35 D au 1er janvier 2013, puis crans A1 (90, 90, 90 ; 100 ×3) : 795 D en 2001, 1 435 D en 2025 (+640 D). Le relèvement de 2017 des grades voisins n'est pas porté pour ce grade.
  - Décrets de majoration n° 2020-73 (ingénierie), 2020-80, 2020-81 et 2020-82 (non clientèle hospitalo-universitaires), 2020-83 (plein-temps, corps médical hospitalo-sanitaire), 2020-127, 2020-128, 2020-129, 2020-130 et 2020-141 (contrôle), 2020-142 (encadrement et recherche, enseignants-chercheurs des universités), 2020-143 (technologues) : le total posé au seul 1er juillet 2021 (750, 650, 550, 450, 300, 1 100, 900, 700, 1 000, 800, 600, 500, 400 D selon le grade) est remplacé par les quatre tranches « à compter du » 1er janvier 2020, 1er juillet 2020, 1er janvier 2021 et 1er juillet 2021 (par exemple 195, 185, 185, 185 D pour 750 D). Valeur finale du décret inchangée. Aucune clause de cumul ni d'exclusion : les crans 2019-209, 2019-1133 et 2020-767 (A1 : 90 D chacun) sont ajoutés à ces grades, qui ne les portaient pas ; les valeurs à partir du 1er juillet 2021 augmentent de 270 D (2025 comprise). 1 003 paramètres, dont 98 non scindés faute de tableau relu (décret n° 2020-141 : contrôleur et adjoint ; décret n° 2020-142 : maître-assistant et assistant) : total conservé au 1er juillet 2021, crans ajoutés.
  - Non touchés : chercheurs agricoles (sauts du 1er juillet 2021 non expliqués par le décret n° 2020-142) et enseignants du supérieur agricole (non visés par le titre du décret n° 2020-142) ; géologues (décret n° 2020-100, arabe, non lu) ; décrets n° 2020-79 (ingénieurs formateurs), 2020-84 et 2020-85 (plein-temps pharmaciens et dentistes hospitalo-sanitaires), 2020-101 (non repérés ou non appliqués au modèle) ; vétérinaires hospitalo-universitaires (aucun décret propre) ; décret n° 2020-114 (conseillers des services publics : tranches non modélisées) ; agents de conciliation (corps intégré, décret n° 2010-2768), contrôleurs des règlements municipaux (corps supprimé, décret n° 2012-518), cadre commun des vétérinaires (indemnité non listée).

### 0.201.39 - [#624](https://github.com/openfisca/openfisca-tunisia/pull/624)

* Correction de paramètres (indemnités spécifiques mensuelles des greffes de la Cour des comptes et des juridictions de l'ordre judiciaire, du contrôle des règlements municipaux ; lot 14).
* Zones impactées : `parameters/fonction_publique/greffes_cour_des_comptes/**/indemnite_specifique_mensuelle.yaml`, `parameters/fonction_publique/greffes_juridictions_ordre_judiciaire/**/indemnite_specifique_mensuelle.yaml`, `parameters/fonction_publique/controleurs_reglements_municipaux/{attache_inspection,controleur,surveillant}_reglements_municipaux/indemnite_specifique_mensuelle.yaml`.
* Détails :
  - Cour des comptes et greffes judiciaires, 2002-2010 (décrets n° 2002-2824, 2003-1757, 2004-1613, 2005-3164, 2006-460, 2006-2103, 2007-1792, 2008-4064, 2009-2144 et 2010-1752 ; judiciaire : 2002-3023, 2003-1868, 2004-1939, 2005-3169, 2006-463, 2006-2109, 2007-1193, 2008-4085, 2009-2160 et 2010-1312) : le modèle posait le cumul de chaque période triennale au 1er janvier de sa dernière année (2004, 2007, 2010). La loi donne des tranches annuelles au 1er juillet (et une augmentation spécifique de 13 D au 1er janvier 2006). Entrées 2004-01-01, 2007-01-01 et 2010-01-01 remplacées par dix dates : 1er juillet 2002 à 2010 et 1er janvier 2006 (huit grades × tous les échelons ; administrateur conseiller : 496,5 / 528,5 / 560,5 / 590,5 / 603,5 / 634,5 / 665,5 / 721,5 / 777,5 / 833,5 D).
  - Décrets n° 2012-2961 (Cour des comptes, JORT n° 97 du 7 décembre 2012, p. 3124-3125) et 2012-2964 (judiciaire) : +35 D pour les huit grades au 1er juillet 2012, puis +35 D au 1er janvier 2013 (tableau lu à l'image). Le modèle ne portait que +35 D pour les administrateurs généraux au 29 novembre 2012 (entrée supprimée).
  - Décrets n° 2014-2598 (JORT n° 58 du 22 juillet 2014, p. 1995-1996) et 2014-1715 (JORT n° 41 du 23 mai 2014, p. 1281) : l'augmentation spécifique (+20 D, ou +15 D pour greffier, greffier adjoint et huissier) est posée au 1er janvier 2014 et non au 1er janvier 2016 (lecture A : un seul versement). La lecture B (trois crans cumulés 2014, 2015, 2016) reste ouverte, signalée dans la référence.
  - Valeurs postérieures (1er octobre 2022, 1er janvier 2024, 1er janvier 2025) relevées de l'écart cumulé. Cour des comptes : +70 D (administrateur général : +35 D). Judiciaire : +165 / +156 / +142 / +126 / +115 / +110 D pour administrateur conseiller, administrateur, greffier principal, greffier, greffier adjoint, huissier (dont le décalage de niveau de 95 / 86 / 72 / 56 / 45 / 40 D par rapport au taux de 1995 du décret n° 94-194, JORT n° 9 du 1er février 1994, relevé à partir du 1er juillet 2002 seulement : décrets 1996-2001 non relus), +70 D pour l'administrateur en chef, +35 D pour l'administrateur général.
  - Règlements municipaux (décrets n° 2002-2837, 2003-1219, 2004-1934, 2005-3165, 2006-2104, 2009-2276 et 2010-1824) : attaché, contrôleur, surveillant dé-lissés en tranches au 1er juillet 2002 à 2006, 2009 et 2010 (attaché : 366 / 391 / 416 / 440 / 464 ; 560,5 ; 597,5 D). Entrées du 7 juin 2004 (date du décret n° 2004-1327, qui concerne l'inspecteur) et du 1er janvier 2010 supprimées.
  - Non touchés : inspecteur des règlements municipaux (écart de 29 D de 2004, probable) ; tranches municipales de 2007 et 2008 (décrets non relus : l'entrée du 1er janvier 2007 est conservée) ; niveau administrateur général et en chef au 1er juillet 2001 (non prouvé, entrées au 1er janvier 2001 conservées) ; greffe du tribunal administratif ; montants par catégorie de 2019-2020 (greffes).
  - Fusion avec 0.201.38 (lot 13) : les crans 2019-209, 2019-1133 et 2020-767 ajoutés par le lot 13 sont conservés ; le relèvement de la Cour des comptes et du judiciaire s'applique aussi à ces dates.

### 0.201.38 - [#623](https://github.com/openfisca/openfisca-tunisia/pull/623)

* Correction de paramètres (indemnités spécifiques mensuelles de la fonction publique : décrets n° 2019-209, 2019-1133, 2020-767 et 2022-797 ajoutés là où ils manquaient, lot 13).
* Zones impactées : `parameters/fonction_publique/**/indemnite_specifique_mensuelle.yaml` (3 943 paramètres modifiés ; en outre, correction de page dans les références de 303 fichiers du lot 12).
* Détails :
  - Barème cumulatif (montants mensuels en dinars, ajoutés à l'indemnité servie ; catégorie lue au montant) : décret gouvernemental n° 2019-209 du 5 mars 2019, art. 2 (JORT n° 20 du 8 mars 2019, p. 733), effet 1er mars 2019 : A1 90, A2 90, A3 80, B 75, C/D 70 ; décret gouvernemental n° 2019-1133 du 12 décembre 2019, art. 2 et 3 (JORT n° 100 du 13 décembre 2019, p. 4284), versé à compter du 1er janvier 2020 : 90, 90, 90, 80, 65 (2e tranche du 1er juillet 2019 + 3e tranche du 1er janvier 2020) ; décret gouvernemental n° 2020-767 du 18 septembre 2020, art. 2 (JORT n° 94, p. 2079), effet 1er août 2020 : 90, 90, 75, 70, 70 ; décret n° 2022-797, art. 2 (JORT n° 120, p. 2965-2966) : trois crans, inchangés.
  - Blocs 2025 à un seul saut (570 / 540 / 465 / 435 / 400 D) remplacés par six entrées datées (1er mars 2019, 1er janvier 2020, 1er août 2020, 1er octobre 2022, 1er janvier 2024, 1er janvier 2025) : animateurs culturels (115 paramètres), cadres des métiers du sport (342), agents des affaires culturelles (186, qui gardent les entrées du décret n° 2019-433, + 28,875 D aux 1er janvier 2020, 2021 et 2022, cumulées avec les nouvelles : art. 5). Valeurs 2025 inchangées.
  - Bibliothèques et documentation (186 paramètres ; décret n° 2019-436, art. 5, JORT n° 41, p. 1534) : ajout de 2019-209, 2019-1133 et 2020-767 ; les crans 2022-797 existaient déjà.
  - Paramètres qui n'avaient que les trois crans 2022-797 (2 948 dans 25 corps) : ajout de 2019-209 et 2019-1133, et de 2020-767 sauf pour les indemnités omises à son art. 1 (traitement automatique de l'informatique, architecture, urbanisme, géologie : 393 paramètres). Les montants postérieurs sont relevés du total ajouté ; la valeur 2025 augmente donc de 270 (A1 et A2), 245 (A3), 225 (B), 205 D (C/D) (moins le cran 2020-767 pour les quatre indemnités omises). Catégorie déduite du cran 2022-797.
  - Comité général de l'inspection du travail et inspection médicale du travail (166 paramètres) : le + 300 D daté du 8 novembre 2022 (date du décret) devient trois crans A1 de + 100 D aux 1er octobre 2022, 1er janvier 2024 et 1er janvier 2025 ; valeur 2025 inchangée.
  - Références du lot 12 : le tableau de l'art. 2 du décret n° 2022-797 est p. 2966 (l'article commence p. 2965) ; « p. 2965 » devient « p. 2965-2966 ».
  - Non touchés : paramètres A1 à + 40 au 1er juillet 2019 puis + 50 au 1er janvier 2020 (315, date à trancher) ; paramètres sans date après 2019 (6 253, dont 5 135 à 0,0 non établis) ; corps à majoration spécifique de 2020-2021 (décrets n° 2020-73 à 2020-143, cumul non relu) ; contrôle économique (136 : l'indemnité des enquêtes économiques n'est pas lue comme celle de « recherches économiques » de la liste) ; professeurs d'éducation physique, professeur hors classe et principal de la jeunesse et des sports (114, dernière valeur au 1er mars 2019).

### 0.201.37 - [#622](https://github.com/openfisca/openfisca-tunisia/pull/622)

* Correction de paramètres (indemnités spécifiques mensuelles de la fonction publique : décret n° 2022-797 étalé en trois crans, lot 12).
* Zones impactées : `parameters/fonction_publique/**/indemnite_specifique_mensuelle.yaml` (303 fichiers, 6 893 paramètres).
* Détails :
  - Décret n° 2022-797 du 8 novembre 2022, art. 2 (JORT n° 120 du 8 novembre 2022, p. 2965) : la majoration, par catégorie, est versée en trois crans (1er octobre 2022, 1er janvier 2024, 1er janvier 2025 : A1 100 / 100 / 100 D, A2 90 / 90 / 90, A3 73 / 73 / 74, B 70 / 70 / 70, C et D 65 / 65 / 65). Le modèle posait le cumul (A1 +300, A2 +270, A3 +220, B +210, C/D +195) en bloc au 1er janvier 2025. Chaque paramètre dont le saut de 2025 est un cumul exact reçoit deux entrées (1er octobre 2022 et 1er janvier 2024) ; la valeur du 1er janvier 2025 est inchangée. Références datées par cran. Répartition : A1 4 112, A2 1 268, A3 738, B 450, C/D 325 paramètres.
  - Non touchés : 643 paramètres dont le saut de 2025 n'est pas un cumul de catégorie (465, 570, 540, 400 ou 435 D, chaînes de plusieurs décrets), à reprendre séparément. Aucune entrée n'existait entre le 1er octobre 2022 et le 1er janvier 2025.
  - Dates 2020 du modèle (décret n° 2019-1133 : cumul 90 / 90 / 80 / 65 D au 1er janvier 2020 ; décret n° 2020-767 : 90 / 75 / 70 / 70 D au 1er août 2020) : concordantes pour les paramètres qui les portent. Références de 2020-767 (JORT n° 94 du 18 septembre 2020, p. 2077-2079 ; catalogue : 1072-1078) à vérifier.

### 0.201.36 - [#621](https://github.com/openfisca/openfisca-tunisia/pull/621)

* Correction de paramètres (indemnités et traitements de base de corps de la fonction publique, lectures du JORT du 28/12/2026, lot 11).
* Zones impactées : `parameters/fonction_publique/controleurs_reglements_municipaux/{attache_inspection,controleur,surveillant}_reglements_municipaux/indemnite_specifique_mensuelle.yaml`, `parameters/fonction_publique/greffes_cour_des_comptes/**/indemnite_specifique_mensuelle.yaml`, `parameters/fonction_publique/enseignants_ecoles_primaires/{maitre_principal,maitre_dapplication_principal}/traitement_de_base.yaml`.
* Détails :
  - Règlements municipaux (décrets n° 93-2064, 96-1913, 99-2186, 2000-1032 et 2001-819, JORT n° 79 de 1993, 85 de 1996, 82 de 1999, 42 de 2000 et 31 de 2001) : l'indemnité de contrôle omettait la première tranche de 1999 et posait le total des trois tranches 1999-2001 au 1er janvier 2001. Attaché / contrôleur / surveillant : 293,5 / 231 / 186,75 D au 2 juin 2000 (avant : 268,5 / 211 / 170,75), 318,5 / 251 / 203,75 D au 1er juillet 2000, 343,5 / 271 / 220,75 D au 1er juillet 2001 (et non au 1er janvier 2001). Tous les échelons ; inspecteur inchangé (0, probable). Notes D du lot 10 remplacées par des références.
  - Cour des comptes (décrets n° 92-2125, 93-2582, 96-1909, 99-2427, 2000-1207 et 2001-854, JORT n° 83 de 1992, 3 de 1994, 85 de 1996, 91 de 1999, 47 de 2000 et 33 de 2001) : l'indemnité de procédure partait des taux de 1992 et non de ceux du décret n° 93-2582. Six grades : séries du 14 mars 2000, du 1er juillet 2000 et du 1er juillet 2001 (administrateur conseiller 404,5 / 436,5 / 468,5 D ; administrateur 335,5 / 363,5 / 392,5 ; greffier principal 293,5 / 318,5 / 343,5 ; greffier 236 / 256 / 276 ; greffier adjoint 166,75 / 183,75 / 200,75 ; huissier 150,75 / 165,75 / 180,75). L'entrée du 1er janvier 2001 est supprimée. Valeurs de 2004 à 2025 relevées de 95 / 86 / 72 / 56 / 45 / 40 D (note « probable » : niveau déduit, décrets postérieurs non relus un à un ; leurs dates restent à contrôler). Greffier adjoint et huissier : taux de 1995 repris du tableau judiciaire (décret n° 94-194), note « probable ». Administrateur général et en chef : valeur inchangée, note D (chiffres des greffes judiciaires, décret n° 2000-2452). Référence « 2002-3023/2824 » ramenée à « 2002-2824 » (JORT n° 90 du 5 novembre 2002, p. 2563) pour les huit grades.
  - Écoles primaires : le maître principal existait avant 2013 en catégorie A3 (décret n° 2003-2432, art. 1er, JORT n° 97 du 5 décembre 2003, p. 3564-3566). Les valeurs de la grille du décret n° 2007-268 (colonne A3, 443 à 641 D) sont portées au 1er avril 2007, comme pour les autres grades, et non au 7 juin 2013 : la concordance de 2013 n'est pas une rupture pour ce grade. Rien avant 2007 (grille de 1997 non relue). Maître d'application principal : note seulement (A3, échelons 1 à 19 correspondant aux niveaux 7 à 25 ; valeurs non relues).
  - Non touché : décrets n° 2019-1133, 2020-767 et 2022-797 (chantier séparé).

### 0.201.35 - [#620](https://github.com/openfisca/openfisca-tunisia/pull/620)

* Évolution du système des pensions (refonte du régime des salariés agricoles, RSA) et ajout de paramètres.
* Zones impactées : `openfisca_tunisia_pension/regimes/rsa.py` et `variables/rsa.py` (engendré), `parameters/retraite/rsa/{coefficient_multiplicateur/**,salaire_reference/**}`, `tests_pension/formulas/rsa/{pension,salaire_de_reference}.yaml`.
* Détails :
  - La pension RSA est calculée selon la loi n° 81-6 du 12 février 1981 (JORT n° 9 du 13 février 1981, p. 267 et 270). Avant, `rsa_pension` et `rsa_taux_de_liquidation` ne s'exécutaient pas (durée d'assurance, salaire de référence et âge non définis ; barème d'annuités absent des paramètres) et le salaire de référence moyennait des salaires déclarés.
  - Salaire de référence (art. 50) : SMAG journalier × 300 jours × le plus grand du coefficient multiplicateur moyen des trois et des cinq années qui précèdent l'année d'ouverture. Nouvelle variable d'entrée annuelle `rsa_coefficient_multiplicateur` (défaut 1) ; nouveau paramètre `retraite.rsa.salaire_reference.jours_annuels_smag` (300). Hypothèses (le texte se tait) : coefficient moyen pondéré par les trimestres validés de chaque année, années sans trimestre ignorées (coefficient 1 si aucune), SMAG au 1er janvier de l'année d'ouverture.
  - Coefficients de l'article 18 : `retraite.rsa.coefficient_multiplicateur.{ouvrier_ordinaire,ouvrier_specialise,ouvrier_qualifie}` = 1 ; 1,5 ; 2. Le « 1/5 » imprimé dans l'édition française est lu 1,5 (édition arabe) : note « probable ».
  - Taux (art. 49) : 40 % à 40 trimestres, plus 0,5 % par trimestre, au plus 80 %, lu dans les paramètres existants. Éligibilité (art. 48) : 60 ans au moins (>= et non >) et 40 trimestres ; la cessation d'activité n'est pas modélisée.
  - Pension = éligibilité × taux × salaire de référence. Plus de pension minimale de 0,4 SMAG (sans texte pour le régime ordinaire ; elle ne mord pas) ni de logique 300/180 jours sans texte.
  - Tests : cas 3 ans / 5 ans, coefficient 2, pondération par trimestres, 40 trimestres pile, 44, 120 et 130 trimestres, âge 59 et 60, 39 trimestres. Les tests Python de `tests_pension` en erreur numba (`partition(float32)`) en local sont antérieurs à ce changement.

### 0.201.34 - [#619](https://github.com/openfisca/openfisca-tunisia/pull/619)

* Correction de paramètres (traitements de base de corps de la fonction publique, lectures du JORT du 28/12/2026, lot 10).
* Zones impactées : `parameters/fonction_publique/enseignants_ecoles_primaires/**/traitement_de_base.yaml`, `infirmiers_de_la_sante_publique/infirmier_principal_de_la_sante_publique/traitement_de_base.yaml`, notes dans `greffes_cour_des_comptes/**` et `controleurs_reglements_municipaux/**`.
* Détails :
  - Écoles primaires (concordance du décret n° 2013-2226 du 3 juin 2013, art. 1er, JORT n° 46 du 7 juin 2013, p. 1777-1780 ; grille du décret n° 2007-268, JORT n° 14 du 16 février 2007, p. 500-501) : la colonne A2 était portée au 7 juin 2013 pour tous les grades. Exacte pour le maître d'application principal, le maître d'application principal hors classe et le professeur des écoles (inchangés), elle est corrigée pour les autres. Maître, maître de l'éducation manuelle et technique, maître d'application et maître d'application de l'éducation manuelle et technique : l'entrée du 7 juin 2013 est supprimée, les valeurs de 2007 restent (catégorie B, ou A3 aux niveaux 2 à 25). Maître principal : colonne A3 (443 à 641 D) ; professeur principal : colonne A1 (611 à 887 D) ; professeur principal hors classe et professeur émérite : colonne A1 aux niveaux 6 à 25 (668,5 à 887 D). Notes D devenues fausses retirées.
  - Infirmier principal (décret n° 2011-920, JORT n° 51 du 12 juillet 2011, p. 1234) : valeurs inchangées ; la note de la baisse de 451,25 à 443 D est corrigée : elle vaut pour les échelons 1 à 24 (-8,25 D chacun, décret n° 2000-1691, JORT n° 59 du 25 juillet 2000, p. 1781), l'échelon 25 (641 D) est nouveau.
  - Cour des comptes (décrets n° 2000-506 et 2000-507, JORT n° 21 du 14 mars 2000, p. 623-629) et règlements municipaux (décrets n° 2000-1121, 2000-1122, 2000-1032, JORT n° 44 du 2 juin 2000 et n° 42 du 26 mai 2000) : notes « probable » sur le 0 de l'indemnité et sur le classement du traitement de base, sans changement de valeur. Rien n'est posé pour 488,5 / 508,5 D.


### 0.201.33 - [#618](https://github.com/openfisca/openfisca-tunisia/pull/618)

* Changement mineur (titres de dossiers de paramètres ; retrait de deux paramètres fictifs).
* Zones impactées : `parameters/prelevements_sociaux/cotisations_sociales/secteur_prive/{raci,rtns,rtte/cotisations_salarie}/index.yaml`, `parameters/prestations/contributives/index.yaml`, `parameters/retraite/cnrps/**/index.yaml`, `parameters/impot_revenu/bic/{reel,simpl}/forfait.yaml`, `parameters/impot_revenu/deductions/investissements/taux_plafond_partiel.yaml`, `scripts/libelles_ar.csv`.
* Détails :
  - Onze dossiers reçoivent un `index.yaml` (description et `label_ar`, repris des libellés voisins) : régimes RACI et RTNS, cotisations salariales du RTTE, prestations contributives, CNRPS et ses sous-dossiers de bonifications et de départ anticipé.
  - Retrait de `impot_revenu.bic.reel.forfait` et `impot_revenu.bic.simpl.forfait` : description « --- », valeur 0 de modélisation, lus par aucune formule ; le régime forfaitaire vit sous `impot_revenu.bic.forf`.
  - `impot_revenu.deductions.investissements.taux_plafond_partiel` : référence datée du 1er janvier 1990 (date d'effet du code, art. 2 de la loi n° 89-114, JORT n° 88 du 31 décembre 1989, p. 2142) au lieu du 30 décembre 1989 ; valeur inchangée.

### 0.201.32 - [#617](https://github.com/openfisca/openfisca-tunisia/pull/617)

* Correction de paramètres (traitements de base de corps de la fonction publique, lectures du JORT du 28/12/2026, lot 9).
* Zones impactées : `parameters/fonction_publique/{enseignants_lycees,surveillants_generaux_education,infirmiers_de_la_sante_publique}/**/traitement_de_base.yaml`, notes dans `enseignants_ecoles_primaires/**/traitement_de_base.yaml`, `greffes_cour_des_comptes/**` et `controleurs_reglements_municipaux/**`.
* Détails :
  - Références posées sans changement de valeur, sur tous les échelons, avec le décret de concordance et la grille du décret n° 2007-268 (JORT n° 14 de 2007, p. 500-501) : lycées (décret gouvernemental n° 2015-1165, JORT n° 71 du 4 septembre 2015, p. 2117), surveillants généraux en chef et hors classe (décret n° 2014-1462, JORT n° 36 du 6 mai 2014, p. 1084), infirmier principal (décret n° 2011-920, JORT n° 51 du 12 juillet 2011, p. 1234). Valeurs des échelons 1 et 2 comparées à la grille.
  - Notes D (valeur inchangée) : maîtres du primaire au 7 juin 2013 (concordance du décret n° 2013-2226 : catégorie B ou A3, contre la colonne A2 portée) ; greffes de la Cour des comptes (décrets n° 2000-506 et 2000-507) ; contrôleurs des règlements municipaux (décrets n° 2000-1121, 2000-1122, 2000-1032).

### 0.201.31 - [#616](https://github.com/openfisca/openfisca-tunisia/pull/616)

* Correction de paramètres (indemnités spécifiques mensuelles de corps de la fonction publique, lectures du JORT du 27/12/2026, lot 8).
* Zones impactées : `parameters/fonction_publique/{enseignants_ecoles_primaires,maitres_auxiliaires_education,enseignants_lycees,surveillants_generaux_education,cadres_techniques_administration,greffes_cour_des_comptes,medecins_dentistes_sante_publique,infirmiers_de_la_sante_publique,enseignants_de_langue_anglaise_et_d_informatique,chercheurs_agricoles_et_de_peche,personnel_institutions_formation_sante}/**/indemnite_specifique_mensuelle.yaml`.
* Détails :
  - Écoles primaires (décret n° 2013-2227, JORT n° 46 du 7 juin 2013, p. 1782) : référence posée au 7 juin 2013 pour les quatre grades de maître ; maître d'application et maître d'application de l'éducation manuelle et technique : 471 → 471,5 D (tous les échelons). Maître d'application principal (541 contre 541,5 D lu) non modifié : hors du lot lu.
  - Maîtres auxiliaires (décret n° 2012-2973, JORT n° 97 du 7 décembre 2012, p. 3136) : référence posée au 1er janvier 2013 (2e tranche d'une majoration de 35 D).
  - Lycées (décret gouvernemental n° 2015-1164, JORT n° 71 du 4 septembre 2015, p. 2115) et surveillants généraux (décret n° 2014-1463, JORT n° 36 du 6 mai 2014, p. 1085) : références posées sans changement de valeur.
  - Corps technique commun (décret n° 99-823, JORT n° 33 du 23 avril 1999, p. 620) : le 0 du 23 avril 1999 est remplacé par 385 / 338,5 / 292 / 231 / 193,75 D (technicien en chef, principal, technicien, adjoint technique, agent technique) ; le montant tient jusqu'à 2020, la série 1999-2019 reste à reconstituer.
  - Greffes de la Cour des comptes : la référence du décret n° 2000-2452 (greffes judiciaires) est retirée de la valeur du 1er janvier 2001 (note D) ; 0 de 2000 probablement juste.
  - Notes D (valeur inchangée) : médecins dentistes de la santé publique (décret n° 99-2139, majorations seules), infirmier principal, enseignants de langue anglaise, chercheurs agricoles (corps supprimé en 2015, décret n° 2015-709), institutions de formation de la santé.

### 0.201.30 - [#615](https://github.com/openfisca/openfisca-tunisia/pull/615)

* Correction de paramètres (indemnités spécifiques mensuelles de corps de la fonction publique, lectures du JORT du 27/12/2026).
* Zones impactées : `parameters/fonction_publique/{enseignants_technologues,personnels_de_l_inspection_pedagogique,professeur_hors_classe_jeunesse_sports,greffes_juridictions_ordre_judiciaire,medical_hospitalo_sanitaire,controleurs_reglements_municipaux,pharmaciens_hospitalo_universitaires,medecins_veterinaires_hospitalo_universitaires,surveillance_etablissements_socio_educatifs,corps_administratif_commun}/**/indemnite_specifique_mensuelle.yaml`.
* Détails :
  - Enseignants technologues (décret n° 93-316, JORT n° 11 du 9 février 1993, p. 214) : 150 / 305 / 415 D (technologue, maître, professeur) ajoutés au 9 février 1993 ; le 0 du 29 février 2000 est gardé (décret n° 2000-251 non lu), note D mise à jour.
  - Inspection pédagogique (décret n° 2001-2352, JORT n° 81 du 9 octobre 2001, p. 3524, effet 1er octobre 2001) : le 0 du 9 octobre 2001 est remplacé par 969 (inspecteur général), 795 (trois inspecteurs principaux), 670 D (deux inspecteurs) au 1er octobre 2001. L'indemnité de sujétions spéciales (décret n° 2001-2351) est une autre indemnité, non modélisée.
  - Professeurs hors classe de la jeunesse et des sports (décret n° 2000-2491, JORT n° 90 du 10 novembre 2000, p. 2840) : le 0 du 10 novembre 2000 est remplacé par 570 (principal) / 451 D au 15 septembre 2000 (effet du décret n° 2000-2490, art. 14 ; le décret n° 2000-2491 n'a pas de clause d'effet).
  - Greffes des juridictions judiciaires (décret n° 2000-2452, JORT n° 86 du 27 octobre 2000, p. 2582) : le 0 du 6 août 1999 est remplacé par 444,5 (administrateur général) / 424,5 D (administrateur en chef) au 26 juillet 1999.
  - Médecin spécialiste major (décret n° 2011-1093, JORT n° 59 du 9 août 2011, p. 1452) : 2 503 D redaté du 3 août au 1er janvier 2011 (art. 3) ; référence posée sur le 0 de 1999 (décret n° 99-2266, grade inexistant).
  - Surveillants des établissements socio-éducatifs : majoration du décret n° 2019-209 (JORT n° 20 du 8 mars 2019, p. 733) redatée du 1er avril au 1er mars 2019.
  - Notes D mises à jour sans changement de valeur : pharmaciens et vétérinaires hospitalo-universitaires (décrets n° 81-979, 83-1217 : indemnité de non-clientèle, montant non établi), inspecteur des règlements municipaux (décret n° 2004-1327, 0 probablement juste), corps administratif commun (décret n° 2019-209 lu, sans total), surveillants (décret n° 2016-44).

### 0.201.29 - [#614](https://github.com/openfisca/openfisca-tunisia/pull/614)

* Correction de paramètres et de formule (régime des salariés agricoles, RSA).
* Zones impactées : `parameters/retraite/rsa/{periode_remplacement_base,salaire_reference/**}`, `openfisca_tunisia_pension/regimes/rsa.py`, `openfisca_tunisia_pension/variables/rsa.py` (généré), `tests_pension/formulas/rsa/salaire_de_reference.yaml`.
* Détails :
  - `periode_remplacement_base` (10 ans) : documentation corrigée. Ce n'est pas la fenêtre du salaire de référence mais le seuil du barème d'annuités (loi n° 81-6, art. 49, JORT n° 9 du 13 février 1981, p. 270 : 40 % pour 40 trimestres, puis 0,5 % par trimestre). Valeur et nom inchangés.
  - Salaire de référence RSA (loi n° 81-6, art. 50, p. 270) : nouvelle variable `rsa_salaire_de_reference` (moyenne des trois ou cinq années précédant l'année d'ouverture du droit, la plus avantageuse) et paramètres `salaire_reference/{periode_courte_annees,periode_longue_annees}` au 1er janvier 1981. Remplace `rsa_salaire_reference`, inexécutable. Le coefficient multiplicateur, la base de 300 jours et le rapport 300/180 de l'ancien code ne sont pas modélisés.

### 0.201.28 - [#613](https://github.com/openfisca/openfisca-tunisia/pull/613)

* Correction de paramètres.
* Zones impactées : `parameters/fiscalite_indirecte/accises/{alcool,cosmetiques,autres,tabac,cafe_the,boissons}/**`, `parameters/impot_revenu/bic/forf/bareme.yaml`.
* Détails :
  - Accises (listes de produits et taux, loi n° 2017-66, art. 45 et 67 § 1 ; loi n° 2020-46, art. 22 et 42 § 1) : `vape_recharge` quitte la liste à 135 % et entre à 10 % au 1er janvier 2021 (Ex 38.24) ; `maassel_chicha` quitte la liste à 10 % pour 2018-2020, passe à 135 % du 1er janvier 2018 au 31 décembre 2020, puis à 10 % au 1er janvier 2021 (Ex 24.03) ; `confiture_et_compote_de_fruits` retirée de la liste à 10 % (absente du tableau, donc sans taux d'accise) ; alcool, cosmétiques, taux à 25 % et à 135 % : date du 1er janvier 2024 ramenée au 1er janvier 2018. Notes corrigées (JORT n° 128 du 25 et non du 28 décembre 2020 ; la loi de finances 2021 touche aussi Ex 24.03 et Ex 38.24).
  - Forfait BIC (`bareme`) : barème de la loi n° 92-122, art. 101 (JORT n° 88 du 31 décembre 1992, p. 1676) à partir du 1er janvier 1993 (dix tranches, 15 à 700 D, doublon à 18 000 supprimé) ; première tranche à 25 D au 1er janvier 2006 (loi n° 2005-106, art. 44, p. 3601, et art. 62), seule tranche modifiée. Valeurs de 1990-1992 inchangées, annexe II d'origine non lue (note D). Aucune variable ne lit ce barème : test Python sur les paramètres.

### 0.201.27 - [#612](https://github.com/openfisca/openfisca-tunisia/pull/612)

* Amélioration technique (métadonnées), aucune valeur changée.
* Zones impactées : `parameters/fonction_publique/{enseignants_ecoles_primaires,surveillance_etablissements_socio_educatifs,cadres_des_metiers_du_sport,agents_bibliotheques_documentation}/*/indemnite_specifique_mensuelle.yaml`.
* Détails :
  - Notes « Indécidable (D) » datées sur les 0 de début de série que les textes contredisent, sans référence inventée ni valeur changée (31 fichiers) :
    - instituteurs (6 août 1999) : l'indemnité de sujétions pédagogiques est servie depuis 1982 ;
    - surveillants socio-éducatifs (26 mai 2000) : indemnité de sujétions pédagogiques depuis le décret n° 85-707, régime étendu par le décret n° 2002-329 ;
    - cadres des métiers du sport (13 mai 2008, hors grades « manager » déjà notés) : indemnité des corps d'origine servie avant le décret n° 2009-2972 ;
    - agents des bibliothèques (17 décembre 1999) : le décret gouvernemental n° 2019-436 vise l'indemnité de gestion et d'exécution et dit l'indemnité « majorée » (article 5, p. 1534).
  - Les montants de ces périodes restent à reconstituer à partir du JORT.

### 0.201.26 - [#611](https://github.com/openfisca/openfisca-tunisia/pull/611)

* Correction de paramètres et amélioration technique (métadonnées).
* Zones impactées : `parameters/impot_revenu/bic/{forf/{acc,forfait,bareme},reel/forfait,simpl/forfait}.yaml`, `parameters/impot_revenu/deductions/logement/prix_max.yaml`, `parameters/produits_subventionnes/{farine.yaml,prix_administres_1974_1991/pain/{gros_pain_700g,petit_pain_300g}.yaml}`, `parameters/energie/{electricite,gaz}/taxe_fte.yaml`, `parameters/energie/electricite/prix_de_la_tranche_atteinte_sur_toute_la_consommation.yaml`, `parameters/fiscalite_indirecte/accises/**`, `parameters/prestations/non_contributives/pnafn/**`, `parameters/prelevements_sociaux/plafond_securite_sociale.yaml`, `parameters/retraite/{rsa,cnrps}/**`.
* Détails :
  - Forfait BIC (revenus) : `acc` (30 %) passe de 2007 à 1997 (loi n° 96-113, art. 29, p. 2580) ; `forfait` (1 500 D) de 2007 à 1999 (loi n° 98-111, art. 61, p. 2508). Les deux, comme le barème `bareme`, se terminent au 1er janvier 2011 (valeur null ; loi n° 2010-58, art. 35 et 37, p. 3473). Aucune variable ne lit ces paramètres et aucun test ne les couvre. Barème : la première tranche de 25 D vaut dès 2006 (loi n° 2005-106, art. 44, p. 3602) ; avant, 15 D selon le guide, texte non relu : valeurs non reconstruites, note d'écart (seuils dupliqués signalés).
  - Pain de 700 g et de 300 g : la période « non établie » de 1980 à 1983 est maintenue ; note « Indécidable (D) » : aucun texte au catalogue JORT pour 1980-1983, le décret n° 79-413 (70 et 45 millimes, sans terme) n'est abrogé qu'en février 1984, mais l'absence au catalogue ne prouve pas l'absence de texte (la Banque centrale donne 80 millimes en 1980).
  - Références ajoutées, valeurs inchangées : plafonds du PNAFN supprimés par l'arrêté du 19 mai 2020 (JORT n° 45, p. 1096-1097), taxe FTE de l'électricité et du gaz (LF 2024, art. 51 ; le gaz est donné en thermies, la conversion en m³ n'est pas dans le texte), accises (LF 2018, art. 45), plafond du logement de 200 000 D (loi n° 2015-30, art. 26), période de remplacement du régime agricole (loi n° 81-6, art. 50).
  - Écarts signalés, non corrigés : période de remplacement de 10 ans (le texte lit 3 ou 5 ans : demande un changement de formule) ; confiture et compote, maassel chicha à 10 % de la liste des accises (absents du texte ; maassel à 135 %).
  - Notes « Indécidable (D) » ou « Convention » : montants du PNAFN de 1987 à 2014, plafond de la sécurité sociale, farine, tarif électricité de 2014, vapotage, œufs, pension minimale agricole, bonification des militaires, âge des mères de trois enfants, forfait BIC réel et simplifié, valeur 0 du plafond du logement avant 2016.

### 0.201.25 - [#610](https://github.com/openfisca/openfisca-tunisia/pull/610)

* Amélioration technique (métadonnées), aucune valeur changée.
* Zones impactées : `parameters/prelevements_sociaux/cotisations_sociales/secteur_prive/{rsa,rsaa}/*/assurances_sociales/maladie.yaml`, `parameters/impot_revenu/tspr/{abat_pen,smig_ext}.yaml`.
* Détails :
  - Cotisations maladie des salariés agricoles et du régime agricole amélioré : les paliers du 1er juillet de 2007 à 2011 reçoivent leur référence. Il s'agit du décret n° 2007-1406 (JORT n° 49 du 19 juin 2007), article 7 (p. 2159) et article 8 (p. 2160), lus par OCR. Les valeurs du modèle concordent, soit 13 dates.
  - Abattement sur les pensions : les valeurs de 40 % (2028) et de 50 % (2029) sont référencées à l'article 56 de la loi de finances pour 2026.
  - `smig_ext` : note « Indécidable (D) ». Aucun texte n'institue ce seuil, qui vaut 0 et reste sans effet.
### 0.201.24 - [#609](https://github.com/openfisca/openfisca-tunisia/pull/609)

* Amélioration technique (métadonnées), aucune valeur changée.
* Zones impactées : `parameters/fonction_publique/{conseillers_services_publics,enseignants_technologues,pharmaciens_hospitalo_universitaires,enseignement_secondaire_technique_professionnel,maitres_principaux_eps,personnels_de_l_inspection_pedagogique}/*/indemnite_specifique_mensuelle.yaml` (18 fichiers).
* Détails :
  - Six corps commencent leur série par un 0 daté de 1998 à 2001. Ce 0 est contredit par des textes antérieurs :
    - pour les conseillers des services publics, décret n° 96-1991 lu (JORT n° 88/1996, p. 2195) ;
    - pour les cinq autres corps, décrets d'indemnités identifiés au catalogue (n° 93-316, 81-979, 90-1752 et 93-2358, 91-1875, 91-396, 92-1907 et 93-2561), dont les pages n'ont pas été lues.
  - Chaque 0 reçoit une note datée « Indécidable (D) ». Aucune référence n'est inventée.
### 0.201.23 - [#608](https://github.com/openfisca/openfisca-tunisia/pull/608)

* Amélioration technique (métadonnées), aucune valeur changée.
* Zones impactées : `parameters/fonction_publique/{comite_general_inspection_travail,inspection_pedagogique_jeunesse_sports,medecins_dentistes_hospitalo_sanitaires,medecins_hospitalo_universitaires,medecins_dentistes_hospitalo_universitaires,delegues_protection_enfance}/*/indemnite_specifique_mensuelle.yaml` (23 fichiers).
* Détails :
  - Six corps commencent leur série par un 0 daté d'un décret de concordance ou de statut. Ce 0 est contredit par des textes lus : sujétions pédagogiques (décret n° 2002-107), plein-temps des médecins dentistes (n° 2010-1983, 2014-45), services hospitaliers (n° 2008-4071, 2013-1403), inspection et conciliation (n° 2010-2770, 2014-1779), délégués à la protection de l'enfance (n° 2005-3192).
  - Chaque 0 reçoit une note datée « Indécidable (D) » qui cite les textes et les montants lus. Le total à la date n'est pas reconstitué. Aucune référence n'est inventée.
### 0.201.22 - [#607](https://github.com/openfisca/openfisca-tunisia/pull/607)

* Correction de paramètres et amélioration technique (métadonnées).
* Zones impactées : `parameters/fonction_publique/corps_administratif_commun/*/indemnite_specifique_mensuelle.yaml`.
* Détails :
  - Administrateur général de classe supérieure : la valeur de 1432 est datée du 25 février 2020, date d'effet du décret gouvernemental n° 2021-59 (JORT n° 8 du 22 janvier 2021, p. 166, article 1), au lieu du 28 février 2020 (décision de l'auteur).
  - Huit autres grades du corps (de l'agent d'accueil à l'administrateur général) : le 0 du 28 février 2020 n'est pas une valeur légale (indemnité de gestion et d'exécution servie à tous les grades depuis le décret n° 82-505). Il est marqué « Indécidable (D) » par une note datée, sans référence inventée. Le total n'est pas reconstitué. Pour les trois grades supérieurs, la note cite l'ancrage du 1er août 2006 (689,5, 650 et 611 dinars, décret n° 2006-2183, JORT n° 66, p. 2396) et les majorations lues. Valeurs inchangées.
### 0.201.21 - [#606](https://github.com/openfisca/openfisca-tunisia/pull/606)

* Correction de paramètres et amélioration technique (métadonnées).
* Zones impactées : `parameters/fonction_publique/agents_bibliotheques_documentation/`, `parameters/fonction_publique/cadres_des_metiers_du_sport/`, `parameters/fonction_publique/geologues/`, `parameters/fonction_publique/corps_administratif_commun/administrateur_general_classe_superieure/` (`indemnite_specifique_mensuelle`).
* Détails :
  - Agents des bibliothèques et de la documentation : décret gouvernemental n° 2019-436 du 10 mai 2019 (JORT n° 41 du 21 mai 2019, p. 1534, article 3), indemnité de gestion des services bibliothécaires et de documentation. Le montant de 2022 était daté du 21 mai 2019 ; il est remplacé par les quatre paliers du tableau, aux 1er janvier 2019, 2020, 2021 et 2022 (clause d'effet), pour les huit grades (par exemple conservateur général 1048,375 / 1077,25 / 1106,125 / 1135).
  - Cadres des métiers du sport : décret n° 2009-2972 (JORT n° 82 du 13 octobre 2009, p. 3088, article 3) ; les quinze montants du 5 octobre 2009 sont relus et référencés, aucune valeur changée. Le 0 du 13 mai 2008 et les grades de manager sont inchangés (à rechercher).
  - Géologues : décret n° 2000-1440 (JORT n° 54 du 7 juillet 2000, p. 1630-1631, articles 2, 3 et 7) ; montants du 27 juin 2000 relus et référencés, aucune valeur changée. Le 0 du 19 novembre 1999 reçoit sa référence : l'indemnité de géologie est instituée par ce décret (article 2).
  - Administrateur général de classe supérieure du corps administratif commun : décret gouvernemental n° 2021-59 (JORT n° 8 du 22 janvier 2021, p. 166, article 1) confirme 1432 ; la date d'effet du texte est le 25 février 2020, le modèle date la valeur du 28 février 2020 (inchangé, à arbitrer).

### 0.201.20 - [#605](https://github.com/openfisca/openfisca-tunisia/pull/605)

* Amélioration technique (métadonnées), aucune valeur changée.
* Zones impactées : `parameters/retraite/rsa/periode_remplacement_base.yaml`, `parameters/prestations/non_contributives/pnafn/allocation.yaml`.
* Détails :
  - RSA : note datée et documentation citant la loi n° 81-6, art. 50 (trois ou cinq dernières années, la plus avantageuse) ; le modèle s'en écarte (dix ans, sans texte). Le paramètre sert en fait de seuil d’annuités et le calcul du salaire de référence est inachevé : code inchangé.
  - PNAFN : paliers du 1er juillet 2010 (63,333) et du 1er juillet 2011 (70) marqués « Indécidable (D) » (date conventionnelle, montant à reconstituer, aucun texte).

### 0.201.19 - [#604](https://github.com/openfisca/openfisca-tunisia/pull/604)

* Amélioration technique (métadonnées), aucune valeur changée.
* Zones impactées : `parameters/fonction_publique/**/indemnite_specifique_mensuelle.yaml` (220 fichiers).
* Détails :
  - Les 220 indemnités spécifiques mensuelles à 0 « nominal » (aucune indemnité définie dans le régime indiciaire du corps) sont marquées indécidables : note datée à la racine de chaque fichier, sans référence inventée. Une indemnité propre au corps peut relever d'un décret séparé, non recherché. Aucune formule du modèle ne lit ces paramètres.

### 0.201.18 - [#603](https://github.com/openfisca/openfisca-tunisia/pull/603)

* Correction de paramètres.
* Zones impactées : `parameters/prelevements_sociaux/contribution_sociale_solidarite/entreprise/`.
* Détails :
  - Minimums de la contribution sociale de solidarité (500, 400 et 200 dinars) : décret-loi n° 2022-79, article 22 §3 à 5 (JORT n° 141 du 23 décembre 2022, p. 3559), qui vise les bénéfices dont le délai de déclaration intervient à partir de 2023, donc les bénéfices de 2022 : date d'effet ramenée du 1er janvier 2023 au 1er janvier 2022, comme les taux du paragraphe 6.
  - Nouveau barème `taux_is_35_pc/bareme_trois_points` : loi de finances pour 2020, article 39 §2 (JORT n° 104 du 27 décembre 2019, p. 4435), majoration de 3 points (et non 2) pour les entreprises et fonds des premier, deuxième et quatrième tirets du paragraphe 3 du quatrième paragraphe du I de l'article 49 du code ; 4 points pour tous à partir de 2022. Test `tests/test_contribution_sociale_solidarite_entreprises.py`.

### 0.201.17 - [#602](https://github.com/openfisca/openfisca-tunisia/pull/602)

* Correction de paramètres.
* Zones impactées : `parameters/fonction_publique/agents_affaires_culturelles/`, `parameters/fonction_publique/animateurs_culturels/`, `parameters/fonction_publique/surveillants_generaux_education/` (`indemnite_specifique_mensuelle`).
* Détails :
  - Corps des agents du ministère des affaires culturelles : décret gouvernemental n° 2019-433 du 10 mai 2019 (JORT n° 41 du 21 mai 2019, p. 1518, article 3), indemnité de gestion des affaires culturelles ; les montants de 2019, 2020 et 2021 remplacent le 0,0 du 21 mai 2019 et prennent effet aux 1er janvier 2019, 2020 et 2021 (clause d'effet du tableau). Les montants de 2022 étaient déjà justes.
  - Animateurs culturels : décret n° 2012-3084 du 3 décembre 2012 (JORT n° 98 du 11 décembre 2012, p. 3216, article 3), indemnité de sujétions pédagogiques : 682, 607, 588, 538 et 424,5 DT remplacent le 0,0 du 11 décembre 2012 (date de publication, le texte n'a pas de clause d'effet).
  - Surveillants généraux de l'éducation : décret n° 2013-2524 du 10 juin 2013 (JORT n° 51 du 25 juin 2013, p. 1983, article 3), indemnité de sujétions pédagogiques : 717, 642, 633, 623 et 573 DT à compter du 25 juin 2013 (date de publication) ; remplace le 0,0 (grades en chef) ou l'absence de valeur (autres grades) avant le 6 mai 2014.

### 0.201.16 - [#601](https://github.com/openfisca/openfisca-tunisia/pull/601)

* Amélioration technique (métadonnées seulement, aucune valeur modifiée).
* Zones impactées : `parameters/prelevements_sociaux/` (contribution sociale de solidarité, cotisations maladie RACI, RTNS, RTTE), `parameters/prestations/non_contributives/pnafn/`, `parameters/produits_subventionnes/`, `parameters/retraite/complementaire/`.
* Détails :
  - Premier lot du degré C de `ppg-explorer` (paramètres cités par les repères socio-fiscaux) : 58 dates de valeur reçoivent leur texte, après lecture du texte (juriste, 27/12/2026).
  - Cotisations maladie : décret n° 2007-1406 (JORT n° 49 de 2007, articles 9 à 11, paliers de 2007 à 2010) ; contribution sociale de solidarité : LF 2018 art. 53, LF 2020 art. 39, LF 2023 art. 22, références datées (la référence globale devient l'entrée de 2018).
  - PNAFN : arrêtés conjoints du 19 mai 2020 (JORT n° 45, p. 1097), qui mettent fin aux valeurs du programme le 25 mai 2020 ; régime complémentaire : arrêté du 18 novembre 1978, annexe I A (valeurs 1962-1976) ; prix subventionnés : tableau du ministère du Commerce déjà cité, aux dates conventionnelles du 1er janvier.

### 0.201.15 - [#600](https://github.com/openfisca/openfisca-tunisia/pull/600)

* Amélioration technique (métadonnées seulement, aucune valeur modifiée).
* Zones impactées : `parameters/marche_travail/conventions_collectives/assurances/`, `parameters/marche_travail/conventions_collectives/batiment/`.
* Détails :
  - 156 paramètres des grilles des assurances (JORT de 1983, 1989 et 1990) et du bâtiment (avenant n° 5, JORT n° 86 de 1996) reçoivent la référence déjà citée par leur fichier, aux seules dates de leurs valeurs (`ppg-explorer fix --tier B` du socle public-policy-guides).
  - Sondage préalable à l'image des fascicules : 36 cas sur 36 justes, valeurs du modèle retrouvées.
  - La note de chaque référence garde le fascicule, la page, la date d'effet et les mentions propres à la grille ; les remarques propres à une case (divergence d'éditions, case illisible) ne sont pas recopiées.

### 0.201.14 - [#599](https://github.com/openfisca/openfisca-tunisia/pull/599)

* Amélioration technique (métadonnées seulement, aucune valeur modifiée).
* Zones impactées : `parameters/marche_travail/conventions_collectives/textile/salaire_base/agents_payes_au_mois/`.
* Détails :
  - 260 paramètres de la grille textile (agents payés au mois) reçoivent la référence déjà citée par leur fichier : avenant n° 8 à la convention collective nationale du textile (JORT n° 97 du 29 novembre 2002, grilles des 1er mai 2002, 2003 et 2004), proposée par `ppg-explorer fix --tier B` du socle public-policy-guides.
  - Sondage préalable contre le texte : 54 cas sur 54 justes. Les notes propres à une case (échelon 18 illisible) ne sont pas recopiées.

### 0.201.13 - [#598](https://github.com/openfisca/openfisca-tunisia/pull/598)

* Correction d'un crash.
* Périodes concernées : avant 2004 (IRPP), 1990-1994 (frais de crèche), du 01/01 au 24/05/2020 (Amen social).
* Zones impactées : `variables/prelevements_obligatoires/impot_revenu/`, `variables/prestations/`, `survey_scenario/`, `tests/test_years.py`.
* Détails :
  - Nouveau test `tests/test_years.py` (gabarit du socle public-policy-guides, `docs/conventions/tests-modeles.md`) : chaque variable à formule calcule pour chaque année d'enquête et de cas type (1997, 2010, 2015, 2021, 2024, 2026) et chaque régime de sécurité sociale.
  - IRPP : la chaîne de l'impôt plantait pour toute année antérieure à 2004 (paramètre `abattement_pour_salaire_minimum`, institué par la loi n° 2004-90, absent) ; avant 2004, la déduction supplémentaire au salaire minimum n'est plus appliquée.
  - Frais de crèche : formule datée du 1er octobre 1994, date de ses paramètres (plantait de 1990 à 1994).
  - Amen social : formules datées du 25 mai 2020, date de leurs paramètres (plantaient de janvier à mai 2020).
  - `survey_scenario` : `AbstractSurveyScenario` importé d'openfisca-policy (openfisca-survey-manager est abandonné ; ni l'un ni l'autre n'est une dépendance déclarée).

### 0.201.12 - [#597](https://github.com/openfisca/openfisca-tunisia/pull/597)

* Évolution du système socio-fiscal.
* Périodes concernées : du 01/10/1996 au 03/02/1997.
* Zones impactées : `parameters/prelevements_sociaux/cotisations_sociales/secteur_prive/rsna/`.
* Détails :
  - Loi n° 97-4 : tous les paliers par branche du taux global de 18 % (pensions, maladie, maternité, décès, prestations familiales, accidents du travail) prennent effet au 1er octobre 1996 et non plus au 4 février 1997 (publication). Date inférée : l'article 2 applique à cette date la réduction de deux points du taux prévu à l'article 41 (nouveau), ce qui suppose ce taux en vigueur ; la CNSS applique tout le barème à cette date (Rétrospective financière 1990-2004, p. 8). `official_journal_date` reste le 4 février 1997.
  - Tests ajustés (pensions et réduction conventionnelle en octobre 1996).

### 0.201.11 - [#596](https://github.com/openfisca/openfisca-tunisia/pull/596)

* Amélioration technique (documentation).
* Périodes concernées : aucune valeur changée.
* Zones impactées : `parameters/impot_societes/taux/{droit_commun,banques_assurances,secteurs_35}.yaml`.
* Détails :
  - Loi n° 2024-48, article 37 : pages corrigées (3430 à 3432 et non 3429-3431) ; taux de 40 % des banques et assurances désormais lu au Journal officiel (p. 3431, effet p. 3432).
  - Loi n° 2018-56 : pages des articles 14 (p. 4528-4529) et 18 (p. 4531) ajoutées.

### 0.201.10 - [#595](https://github.com/openfisca/openfisca-tunisia/pull/595)

* Évolution du système socio-fiscal.
* Périodes concernées : à partir du 01/01/1995 (accidents du travail, 1995-1997) ; du 04/02/1997 au 31/12/2002 (prestations familiales).
* Zones impactées : `parameters/prelevements_sociaux/cotisations_sociales/secteur_prive/rsna/cotisations_{employeur,salarie}/`.
* Détails :
  - Accidents du travail : du 1er janvier 1995 à la loi n° 97-4, le point transféré par le décret n° 95-538 est partagé selon la clé du taux global alors en vigueur (15/20 – 5/20 : 0,75 / 0,25) et non selon la clé 13/18 de la loi n° 97-4 ; la CNSS imprime ces taux (Rétrospective financière 1990-2004).
  - Prestations familiales : palier 1997-2002 ajouté (2,9611 / 1,1389, soit 4,10 %), imprimé par la CNSS ; le paramètre commençait en 2003.
  - Documentation : la Rétrospective financière 1990-2004 et les annuaires statistiques 2010 et 2013 de la CNSS sont cités, comme sources secondaires, pour les branches famille, maternité, décès, accidents du travail, protection sociale des travailleurs et pensions.

### 0.201.9 - [#594](https://github.com/openfisca/openfisca-tunisia/pull/594)

* Amélioration technique (documentation).
* Périodes concernées : aucune valeur changée.
* Zones impactées : `parameters/prelevements_sociaux/cotisations_sociales/secteur_prive/rsna/cotisations_{employeur,salarie}/{retraite,accident_du_travail}.yaml`.
* Détails :
  - Pensions du RSNA : la lecture « en points » de la quote-part de l'article 5 b) du décret n° 74-499 est retenue et motivée (les autres branches prélevées sur le taux global sont fixées en points par leurs textes : décrets n° 2007-1406 et n° 95-538, loi n° 96-101).
  - Accidents du travail : le partage du point transféré par le décret n° 95-538 entre employeur et travailleur (clé 13/18 – 5/18) est documenté comme convention.

### 0.201.8 - [#593](https://github.com/openfisca/openfisca-tunisia/pull/593)

* Amélioration technique (métadonnées).
* Périodes concernées : références seulement, aucune valeur changée.
* Zones impactées : `parameters/prelevements_sociaux/cotisations_sociales/secteur_prive/rsna/cotisations_{employeur,salarie}/assurances_sociales/maladie.yaml`.
* Détails :
  - Assurance maladie du RSNA : références au décret n° 2007-1406, article 6 (JORT n° 49/2007, p. 2158-2159) pour les valeurs du 1er juillet 2007 (employeur) et des 1er juillet 2008 et 2009 (salarié), qui n'en avaient pas ; le partage des 4,75 points prélevés sur le taux global (clé 13/18) est signalé comme calcul.

### 0.201.7 - [#592](https://github.com/openfisca/openfisca-tunisia/pull/592)

* Amélioration technique (métadonnées).
* Périodes concernées : références seulement, aucune valeur changée.
* Zones impactées : `parameters/prelevements_sociaux/cotisations_sociales/secteur_public/{salarie_cnrps/cotisations_salarie,pensionne_cnrps}/deces.yaml`, `parameters/prelevements_sociaux/cotisations_sociales/secteur_public/pensionne_cnrps/prevoyance_sociale.yaml`.
* Détails :
  - Capital-décès : la référence au décret n° 93-308 est datée du 1er juillet 1993 (son article 15 : « entre en vigueur à compter du 1er juillet 1993 », JORT n° 13 du 16/02/1993, p. 247), et non du 1er janvier 1993 (pour les pensionnés, elle était rangée sous 1974) ; intitulés normalisés (« Décret n° … »).
  - Prévoyance des pensionnés : note sur la portée incertaine du taux de 2 % de 1973 (article 15 du décret n° 73-91, régime facultatif).

### 0.201.6 - [#590](https://github.com/openfisca/openfisca-tunisia/pull/590)

* Amélioration technique (métadonnées).
* Périodes concernées : toutes (références seulement, aucune valeur changée).
* Zones impactées : `parameters/prelevements_sociaux/cotisations_sociales/secteur_public/salarie_cnrps/cotisations_employeur/retraite.yaml`, `parameters/prelevements_sociaux/cotisations_sociales/secteur_public/regimes_speciaux/gouvernement_deputes_gouverneurs/cotisations_{salarie,employeur}/retraite.yaml`, `parameters/impot_societes/{taux,minimum_impot}/*.yaml`.
* Détails :
  - Régime général de la CNRPS, part employeur : intitulés des références normalisés (« Loi n° … »), pour que les actes cités soient identifiables (lois 94-71, 2001-123, 2007-43, 2019-37). Tous les paliers salarié et employeur 1959-2020 ont été relus au JORT (accord 100 % avec le dispositif `cnrps` des repères socio-fiscaux de la Tunisie).
  - Loi n° 2019-37, article 4 : page 1314 du JORT n° 35 du 30/04/2019, et non 1313 (notes des régimes spéciaux ; même erreur dans l'entrée 0.201.5 ci-dessous).
  - Impôt sur les sociétés, pages du JORT (convention du fascicule : la ligne « Page N » termine sa page) : LF 2014 art. 48 § 2 en p. 3680 (et non 3679) ; LF 2018 art. 15 en p. 4271 (et non 4270) ; LF 2025 art. 37 § 1 en p. 3430-3431 (et non 3429-3430), § 2 en p. 3431 (et non 3430). Valeurs et dates relues au JORT (taux réduit, 35 %, PME, 40 %, planchers 2006, 2011, 2013-2014) : inchangées.

### 0.201.5 - [#589](https://github.com/openfisca/openfisca-tunisia/pull/589)

* Correction de paramètres et amélioration technique (métadonnées).
* Périodes concernées : à partir du 01/06/2019 (régimes spéciaux) ; TVA, métadonnées seulement.
* Zones impactées : `parameters/prelevements_sociaux/cotisations_sociales/secteur_public/regimes_speciaux/gouvernement_deputes_gouverneurs/cotisations_{salarie,employeur}/retraite.yaml`, `parameters/fiscalite_indirecte/tva/taux_intermediaire/taux.yaml`.
* Détails :
  - Retrait des paliers de juin 2019 et janvier 2020 du régime des membres du gouvernement, des députés et des gouverneurs (13,7 % et 14,2 % salarié, 22,5 % employeur) : l'article 4 de la loi n° 2019-37 (JORT n° 35 du 30/04/2019, p. 1313) ne majore que les taux des articles 9 et 13 de la loi n° 85-12 (régime général de la CNRPS), non l'article 5 des lois n° 83-31, 85-16 et 88-16. Aucune variable ne lit ce nœud.
  - TVA, taux intermédiaire : l'entrée du 1/1/2002 (10 %, inchangé ; loi n° 2001-123, entrée du taux dans le code) passe des valeurs aux notes.

### 0.201.4 - [#588](https://github.com/openfisca/openfisca-tunisia/pull/588)

* Correction de paramètres et amélioration technique (métadonnées).
* Périodes concernées : à partir du 27/03/1983 ; paliers employeur de 2007 à 2009 ; minimum d'impôt sur les sociétés de l'année 2013.
* Zones impactées : `parameters/prelevements_sociaux/cotisations_sociales/secteur_public/regimes_speciaux/gouvernement_deputes_gouverneurs/**`, `regimes_speciaux/deputes/index.yaml`, `parameters/impot_societes/minimum_impot/{taux_normal,montant_minimum_normal}.yaml`.
* Détails :
  - Début des séries daté du 27/03/1983 (loi n° 83-31, JORT n° 23 du 25/03/1983, p. 808, art. 5, sans clause d'effet) ; référence de la loi n° 88-16 (JORT n° 20 de mars 1988, p. 427, art. 5).
  - Paliers employeur de la loi n° 2007-43 (JORT n° 51 du 26/06/2007, p. 2198) aux 1er janvier 2007 (18,3 %, palier manquant), 2008 (18,9 %) et 2009 (19,5 %), au lieu des 1er juillet 2008 et 2009. Aucune variable ne lit ce nœud.
  - Lois n° 2005-54 et n° 2015-39 présentées comme extensions de champ, datées de leur publication ; décret-loi n° 2011-48 référencé (JORT n° 41, p. 844). Documentation de `deputes/` complétée (art. 3 et 5 nouveaux de la loi de finances pour 2026).
  - Minimum d'impôt sur les sociétés, régime normal (0,2 %, 500 dinars) daté du 1/1/2013 et non 2014 : l'art. 48 § 4 de la loi n° 2013-54 (JORT n° 105/2013, p. 3680, où figure aussi le § 2, et non p. 3679) l'applique au chiffre d'affaires de l'année 2013.

### 0.201.3 - [#587](https://github.com/openfisca/openfisca-tunisia/pull/587)

* Correction d'un paramètre et amélioration technique (métadonnées).
* Périodes concernées : à partir du 01/01/2015 (borne) ; références de 2002.
* Zones impactées : `parameters/impot_revenu/contribution_budget_etat.yaml`, `parameters/impot_revenu/capitaux_mobiliers/retenue_source/taux_definitif_organismes_exoneres.yaml`.
* Détails :
  - Contribution au budget de l'État (barème de 1 à 6 jours de salaire ou de pension) : c'est la contribution conjoncturelle exceptionnelle de 2014 (loi n° 2014-54 du 19 août 2014, art. 28 et 29, JORT n° 68 du 22 août 2014, p. 2102 ; note commune n° 19/2014). Le barème est borné au 1er janvier 2015 (valeur nulle) : la loi de finances pour 2015 (art. 26, JORT n° 105 du 30 décembre 2014, p. 3466) ne reconduit pas le barème des salariés et pensionnés. Références ajoutées. Aucune variable ne lit ce paramètre.
  - Retenue définitive sur les organismes exonérés et les fonds : la loi de finances pour 2002, art. 21, est à la p. 4252 du JORT n° 104/2001 (non 4253). La date et le taux (extension aux fonds communs de placement en valeurs mobilières au 1er janvier 2002) étaient déjà versés (#508).

### 0.201.2 - [#586](https://github.com/openfisca/openfisca-tunisia/pull/586)

* Correction d'un paramètre et amélioration technique (métadonnées).
* Périodes concernées : à partir du 17/03/1985.
* Zones impactées : `parameters/prelevements_sociaux/cotisations_sociales/secteur_public/regimes_speciaux/gouvernement_deputes_gouverneurs/**`, `regimes_speciaux/deputes/index.yaml`.
* Détails :
  - Début des séries (retenue 10 %, contribution de l'État 15 %) daté du 17/03/1985 au lieu du 01/04/1985 (non sourcé) : loi n° 85-16 du 8 mars 1985, JORT n° 21 du 15 mars 1985, p. 376 (art. 5), sans clause d'effet, exécutoire un jour franc après la publication. Lu à l'image.
  - Référence de la loi n° 83-31 (JORT n° 23 du 25 mars 1983, p. 808, art. 5) pour la part « gouvernement » ; le nœud est conservé.
  - Dispositions de pension de la loi n° 85-16 (art. 1 à 8, pp. 375-376) décrites dans `deputes/index.yaml` ; non versées en paramètres, car l'art. 3 a été remplacé par la LF 2026 (art. 102, contenu non lu).

### 0.201.1 - [#585](https://github.com/openfisca/openfisca-tunisia/pull/585)

* Amélioration technique (métadonnées).
* Zones impactées : `parameters/impot_revenu/tspr/{abat_sal,abat_pen,abat_pen_etr}.yaml`, `parameters/impot_revenu/exoneration/seuil.yaml`.
* Détails :
  - Références JORT des valeurs de 1990 de l'abattement sur les salaires (10 %, art. 26 § I du code) et sur les pensions (25 %, art. 26 § II), JORT n° 1/1990 p. 6, lu à l'image ; page de l'art. 37 (p. 7) pour les pensions de source étrangère.
  - Relèvement de l'abattement sur les pensions (2027-2029) : LF 2026 art. 56, JORT n° 148 du 12 décembre 2025, p. 4244 (édition arabe) ; régime de 80 % des pensions de source étrangère : LF 2007 art. 35, JORT n° 103/2006 p. 4387.
  - Seuil d'exonération de 5 000 dinars : référence de son abrogation aux revenus de 2017 (LF 2017 art. 14 § 5, JORT n° 105/2016 p. 3832) ; note sur le renvoi au « point 23 » de l'art. 38 alors que la LF 2014 avait ajouté un « numéro 22 ».
  - Aucune valeur ne change.

## 0.201.0 - [#584](https://github.com/openfisca/openfisca-tunisia/pull/584)

* Évolution du système socio-fiscal.
* Périodes concernées : du 01/01/1993 au 31/12/1998.
* Zones impactées : `parameters/impot_revenu/minimum_impot/taux.yaml`, `tests/test_pensions_etrangeres.py`.
* Détails :
  - Minimum d'impôt des personnes physiques bénéficiaires d'avantages fiscaux (art. 12 bis de la loi n° 89-114) : 30 % à partir de 1993 (LF 1993, art. 112, JORT n° 88/1992 p. 1678 : entreprises individuelles), généralisé en 1994 au même taux (LF 1994, art. 42, JORT n° 100/1993 p. 2198), 45 % à partir du 1er janvier 1997 (LF 1997, art. 23, JORT n° 105/1996 p. 2580), puis 60 % en 1999 (inchangé). Le modèle portait 0 jusqu'en 1998. Textes lus à l'image.
  - La valeur nulle de 1990 à 1992 est désormais référencée : la loi n° 89-114 n'a pas d'art. 12 bis (art. 12 : minimum des sociétés, JORT n° 88/1989 p. 2143).
  - Date de 1993 : pas d'article d'application dans la LF 1993 ; 1er janvier retenu (convention annuelle).

### 0.200.5 - [#582](https://github.com/openfisca/openfisca-tunisia/pull/582) ([#473](https://github.com/openfisca/openfisca-tunisia/issues/473))

* Correction d'une erreur (paramètres non chargés).
* Zones impactées : `parameters/prelevements_sociaux/cotisations_sociales/secteur_public/regimes_speciaux/gouvernement_deputes_gouverneurs/cotisations_{employeur,salarie}/retraite.yaml`.
* Détails :
  - Les deux fichiers `retraite`, sans extension `.yaml`, étaient ignorés par OpenFisca : renommés, ils apparaissent dans l'arbre. Aucune formule ne lit ce nœud : aucun résultat de calcul ne change.
  - Fichier employeur : description corrigée (« patronales » au lieu de « salariales ») ; la référence de 2008 devient une liste comme les autres.
  - Nouveau test `tests/test_fichiers_parametres.py` : échoue si un fichier sans extension `.yaml` apparaît sous `parameters/` ; vérifie le chargement des deux barèmes.

### 0.200.4 - [#583](https://github.com/openfisca/openfisca-tunisia/pull/583)

* Amélioration technique (métadonnées).
* Zones impactées : `parameters/impot_revenu/{bareme,exoneration/seuil,tspr/max_abat_sal,tspr/abattement_pour_salaire_minimum}.yaml`.
* Détails :
  - Pagination corrigée, relue sur le fascicule (couche texte et en-tête de page) : l'article 14 de la loi n° 2016-78 (LF 2017) est en p. 3832 du JORT n° 105 du 27 décembre 2016, et non 3831 (page de l'article 13) ; l'article 73 de la loi n° 2013-54 (LF 2014) est en p. 3692 du JORT n° 105 du 31 décembre 2013, et non 3691. Aucune valeur modifiée.

### 0.200.3 - [#581](https://github.com/openfisca/openfisca-tunisia/pull/581)

* Correction d'un bug ; amélioration technique (métadonnées).
* Périodes concernées : toutes.
* Zones impactées : `variables/prelevements_obligatoires/impot_revenu/irpp.py` (`nb_enf`), `parameters/impot_revenu/deductions/famille/{age,age_sup,parent_taux,parent_max,parent_plaf,enf_sup,infirme}.yaml`, `tests/formulas/impot_revenu/deduction_famille.yaml`.
* Détails :
  - `nb_enf` : l'enfant à charge doit être « âgé de moins de 20 ans » (art. 40 § II du code, JORT n° 1 de 1990, p. 8, lu à l'image) ; la formule comptait aussi l'enfant de 20 ans (`age <= famille.age`), corrigé en `age < famille.age`. Test ajouté (échoue avant la correction).
  - Référence de la valeur de 1990 ajoutée à `age`, `age_sup` et `parent_taux` (art. 40 § II, III, IV du code ; JORT n° 1 de 1990, p. 8).
  - Références des relèvements complétées par le journal et la page, lus sur la couche texte du JORT : LF 2005 art. 50 (JORT n° 105/2004, p. 3440) ; LF 2010 art. 40 (n° 102/2009, p. 3919) ; LF 2014 art. 94 (n° 105/2013, p. 3699) ; LF 2018 art. 55 (n° 101/2017, p. 4290) ; LF 2020 art. 41 (n° 104/2019, p. 4435). Paragraphe corrigé pour `enf_sup` en 2009 et 2013 : § 1 (et non § 2, qui vise l'enfant infirme). Aucune valeur modifiée. Sert à la mesure d'accord loi ↔ modèle du guide tunisien (SOC-10).

### 0.200.2 - [#580](https://github.com/openfisca/openfisca-tunisia/pull/580)

* Amélioration technique (métadonnées).
* Zones impactées : `parameters/impot_revenu/deductions/famille/{chef_de_famille,enf1,enf2,enf3,enf4}.yaml`.
* Détails :
  - Référence de la valeur de 1990 : loi n° 89-114 du 30 décembre 1989, article 40 du code (JORT n° 1 des 2-5 janvier 1990, p. 8, lue à l'image) ; remplace l'entrée non datée (0001-01-01) de `chef_de_famille`. Aucune valeur modifiée. Sert à la mesure d'accord loi ↔ modèle du guide tunisien (SOC-10).

### 0.200.1 - [#578](https://github.com/openfisca/openfisca-tunisia/pull/578)

* Amélioration technique.
* Zones impactées : `units.yaml`, `.github/workflows/tax-benefit.yml`.
* Détails :
  - Rétablit le déploiement de l'explorateur des paramètres et la publication DBnomics, en échec depuis le 22/12 : les validateurs stricts de `@tax-benefit/openfisca-json-model` rejettent les clés `label_ar` / `short_label_ar` des unités et `metadata.label_ar` des paramètres. Les deux jobs retirent ces clés d'une copie de travail (yq) avant validation ; la source les garde.
  - Déclare trois unités employées sans être déclarées : `millimes/kVA/mois`, `millimes/thermie-heure/mois` (redevances STEG), `currency/bouteille` (GPL), libellés arabes provisoires.

## 0.200.0 - [#579](https://github.com/openfisca/openfisca-tunisia/pull/579)

* Évolution du système socio-fiscal.
* Périodes concernées : du 28/08/2009 au 24/05/2020.
* Zones impactées : `parameters/prestations/non_contributives/pnafn/complement_enfant/`, `scripts/libelles_ar.csv`, `tests/test_prestations_assistance.py`.
* Détails :
  - Nouveaux paramètres `pnafn.complement_enfant.age_min` (6), `age_max` (16) et `age_max_scolarise` (25) : conditions d'âge de la majoration de 10 D par enfant du PNAFN, fixées par la circulaire du ministère des affaires sociales n° 11 du 28 août 2009, p. 4 (non publiée au JORT ; relue sur l'OCR arabe du scan) ; valeurs jusqu'au 24/05/2020, relais par l'Amen social.
  - `pnafn.complement_enfant.montant` (10 D) daté « au moins depuis » le 01/01/2010 au lieu du 01/01/2012 : l'étude INS-BAD-CRES de 2013 le décrit pour 2010 (p. 37, note 50). La circulaire de 2009 ne donne aucun montant. Écart signalé, non tranché : la même note donne 70 D d'allocation de base en 2010, contre 63,333 D au paramètre `pnafn.allocation`.
  - `nombre_max` : citation de la circulaire relue (trois enfants au plus, sans égard au rang). Libellés arabes des trois nouveaux nœuds, statut `provisoire`.

## 0.199.0 - [#577](https://github.com/openfisca/openfisca-tunisia/pull/577)

* Évolution du système socio-fiscal.
* Périodes concernées : à compter du 17/08/1998 (paramètre de majoration à compter du 02/01/1993).
* Zones impactées : `variables/prelevements_obligatoires/impot_revenu/plus_value_immobiliere.py`, `parameters/impot_revenu/foncier/plus_value_immobiliere/majoration_annuelle_prix_de_revient.yaml`, `tests/formulas/impot_revenu/plus_value_immobiliere.yaml`, `tests/test_plus_value_immobiliere.py`.
* Détails :
  - Impôt sur le revenu au titre de la plus-value immobilière (`impot_plus_value_immobiliere`, foyer fiscal, libératoire, hors `irpp`) : plus-value imposable = prix de cession − (prix de revient × (1 + 10 % × années de détention) + impenses) ; taux avant / après la durée de détention (10 % / 5 % au-delà de dix ans depuis le 17/08/1998, 15 % / 10 % au-delà de cinq ans depuis 2013) ; exclusion des cessions hors champ et du local d'habitation de 1 000 m² au plus, vendu moins de 500 000 DT depuis 2023. Lit les paramètres versés en #493.
  - Nouveau paramètre `majoration_annuelle_prix_de_revient` (10 %), LF 1993 art. 107 (JORT n° 88 du 31/12/1992, p. 1677, lu à l'image) ; date du 02/01/1993 reprise du guide socio-fiscal (la loi n'a pas d'article d'entrée en vigueur).
  - Non modélisés : retenue à la source de 2,5 %, lots de terres domaniales (art. 27 § 3), champ selon la nature du bien. Reprend, rebranché sur les paramètres de master, le brouillon du 13/11 (branche `brouillon/plus-value-immobiliere-2026-11-13`).

### 0.198.1 - [#576](https://github.com/openfisca/openfisca-tunisia/pull/576)

* Amélioration technique.
* Zones impactées : métadonnées `label_ar` de 28 fichiers de `parameters/` (`prestations/non_contributives/pnafn/`, `produits_subventionnes/carburants/`, `energie/`, `fiscalite_indirecte/tva/`, `fiscalite_indirecte/accises/produits_petroliers/`), `parameters/impot_revenu/deductions/investissements/taux_plafond_partiel.yaml`, `scripts/libelles_ar.csv`.
* Détails :
  - Libellés arabes des nœuds ajoutés depuis 0.183.0 (aides et majoration du PNAFN, prix de vente des carburants, grilles de l'électricité et du gaz, listes TVA, droits de consommation du gasoil à teneur réduite en soufre et du GNC), au statut `provisoire` (traduction à relire), sur les termes déjà employés dans le CSV (« البرنامج الوطني لمساعدة العائلات المعوزة », « المعلوم على الاستهلاك », « الأداء على القيمة المضافة »). Aucune valeur ne change.

## 0.198.0 - [#575](https://github.com/openfisca/openfisca-tunisia/pull/575)

* Évolution du système socio-fiscal (non rétrocompatible : paramètres retirés `energie.gaz.prix`, `energie.gaz.reduction_puissance`, `energie.electricite.reduction_puissance`).
* Périodes concernées : à compter du 01/09/2008.
* Zones impactées : `parameters/energie/gaz/`, `parameters/energie/electricite/`, `tests/test_grille_gaz_steg.py`.
* Détails :
  - Grille résidentielle du gaz (BP1, `tarifs_par_tranche`) étendue aux grilles de la STEG du 01/09/2008 (210/238/250 mill/m3), du 01/06/2010 (213/243/257) et du 01/05/2014 (223/280/342/401), lues à l'image (PDF de la STEG, tunisia-data). Avant 2014 la grille n'a que trois tranches : la quatrième reprend le prix de la troisième. La grille était vide avant 2017.
  - Nouveau `energie.gaz.redevance_de_debit` (mill/th-h/mois : 5 en 2008, 10 au 01/05/2014, 15 au 01/09/2018).
  - Retrait de `energie.gaz.prix` (217/271/312/355 DT/m3, daté 2015, sans source) : ces valeurs ne sont celles d'aucune grille de la STEG détenue (2008, 2010, 2014, 2017-2022) ; la grille en vigueur en 2015 est celle du 01/05/2014. Paramètre inutilisé.
  - Retrait de `energie.electricite.reduction_puissance` (700) et `energie.gaz.reduction_puissance` (15), datés 2024 sans source : ce sont la redevance de puissance (`electricite.redevance_de_puissance`, 700 mill/kVA/mois depuis le 01/09/2018) et la redevance de débit (15 mill/th-h/mois) sous un libellé erroné. Paramètres inutilisés.
  - Limites : grilles intermédiaires éventuelles (2008-2017) et antérieures à 2008 non recherchées ; aucun arrêté tarifaire au JORT depuis 1992.

## 0.197.0 - [#574](https://github.com/openfisca/openfisca-tunisia/pull/574)

* Évolution du système socio-fiscal (paramètres ajoutés, valeurs datées ajoutées).
* Périodes concernées : du 09/10/1993 au 21/04/1999 ; à compter du 01/01/2016.
* Zones impactées : `parameters/fiscalite_indirecte/accises/produits_petroliers/`, `tests/test_droit_consommation_hydrocarbures.py`.
* Détails :
  - **Décret n° 94-816** du 11 avril 1994 (JORT n° 30 du 19/04/1994, p. 628, lu dans le fascicule) : tarifs du droit de consommation à compter du 09/10/1993 puis du 01/01/1994 (gaz-oil 4,2149 puis 4,1942 D/hl ; essence super sans plomb 22,5141 puis 22,4037 D/hl ; essence super, essence normale, pétrole lampant, fuel-oil domestique et lourd, propane et butane). Le modèle prolongeait les tarifs de 1991 jusqu'en 1999 et ne versait le sans plomb qu'à partir de 1999.
  - **Tableau de l'article 44 de la loi de finances pour 2016** (JORT n° 104 du 29/12/2015, p. 3150-3151, lu) : valeurs au 01/01/2016 des lignes qu'il modifie (essence super 23,632, essence normale 21,801, pétrole lampant 3,540 D/hl ; fuel-oil domestique 8,190 et lourd 2,074 D/100 kg), qui remplacent les mentions « état consolidé de 2023, date d'effet non établie ». Nouvelles lignes : `gaz_oil_teneur_reduite_soufre` (29,6181 D/hl) et `gaz_naturel_carburant` (0,113 D/m3), versées à compter du 01/01/2016.
  - Limites : textes intermédiaires éventuels non recherchés (février 1991 - octobre 1993, avril 1999 - décembre 2015) ; le texte qui a créé les deux nouvelles lignes avant 2016 n'a pas été trouvé ; l'unité « D/hl » imprimée pour le fuel-oil domestique dans la colonne 1994 du décret n° 94-816 est lue comme D/100 kg (note dans le paramètre).

## 0.196.0 - [#573](https://github.com/openfisca/openfisca-tunisia/pull/573)

* Évolution du système socio-fiscal (non rétrocompatible : nœuds `accises.autres.taux_7pct` et `taux_2pct` retirés).
* Périodes concernées : à compter du 05/03/2013.
* Zones impactées : `parameters/produits_subventionnes/carburants/prix_de_vente/`, `parameters/fiscalite_indirecte/accises/autres/`, `tests/test_prix_carburants.py`.
* Détails :
  - **Prix de vente au public administrés** de l'essence sans plomb et du gasoil ordinaire (DT/l, 23 changements du 05/03/2013 au 24/11/2022 : 2,095 et 1,605 depuis le 20/04/2021 ; 2,525 et 1,985 depuis le 24/11/2022) et du GPL en bouteille de 13 kg (7,400, 7,700, 8,800 DT). Sources : ministère chargé de l'énergie (page « Prix et marges des produits pétroliers », Observatoire national de l'énergie) depuis 2017 ; presse reprenant les communiqués du ministère et relevé mensuel de l'INS avant. Aucun arrêté de prix trouvé au JORT pour la période. Série prix_carburants de tunisia-data.
  - Retrait de `accises.autres.taux_7pct` (0,0788) et `taux_2pct` (0,0292), datés 2024 : ce n'étaient pas des taux de droit mais des équivalents ad valorem calculés par la Banque mondiale (droit de consommation du décret n° 99-894, 199 et 58 millimes par litre, rapporté au prix de vente). Le droit de consommation des carburants est spécifique (`accises.produits_petroliers`, D/hl : 41,382 pour l'essence sans plomb et 12,116 pour le gasoil depuis le 01/01/2016) ; un taux ad valorem se reconstitue en le rapportant au nouveau prix de vente (test).
  - Limites : dates d'effet de 2016 (14 ou 16 juillet) et des hausses du GPL non établies ; la hausse du GPL à 8,800 est datée du 18/09/2022 par le ministère, du 14/04/2022 par le guide socio-fiscal (non tranché).

## 0.195.0 - [#572](https://github.com/openfisca/openfisca-tunisia/pull/572)

* Évolution du système socio-fiscal (non rétrocompatible : paramètres retirés).
* Périodes concernées : toutes.
* Zones impactées : `parameters/energie/electricite/` (`cout_de_revient`, `cout_fixe`), `parameters/energie/gaz/cout_fixe`, `parameters/produits_subventionnes/carburants/`, `tests/test_non_droit_2015.py`.
* Détails :
  - Retrait de grandeurs qui ne sont pas du droit : coût de revient moyen du kWh de la STEG (2015, Observatoire national de l'énergie et des mines) et subventions unitaires estimées des carburants (Banque mondiale, WPS 7312, mai 2014), versés par la PR #562 (0.185.0). Ils vivent désormais dans ceq-tunisie (`parameters/hors_droit/`, mêmes chemins, même contenu), qui surcharge ce modèle avec ses grandeurs hors droit.
  - Retrait de `energie.electricite.cout_fixe` (472,2, 2024) et `energie.gaz.cout_fixe` (1 778, 2024), libellés « coût fixe mensuel » de la facture : ce sont les coûts de fourniture de 2024 du classeur de la Banque mondiale (feuilles SubsidyElec et SubsidyGas), non un élément de la facture ; ils sont portés par ceq-tunisie.
  - Aucune variable du modèle ne lisait ces paramètres.

## 0.194.0 - [#571](https://github.com/openfisca/openfisca-tunisia/pull/571)

* Évolution du système socio-fiscal (non rétrocompatible pour les dates du barème : `energie.gaz.tarifs_par_tranche` est daté du 01/01/2017 au lieu du 01/01/2024, valeurs de 2024 inchangées).
* Périodes concernées : à compter du 01/01/2017.
* Zones impactées : `parameters/energie/gaz/tarifs_par_tranche.yaml`, `tests/test_grille_gaz_steg.py`.
* Détails :
  - **Grille résidentielle du gaz naturel de la STEG (basse pression BP1) datée de 2017 à 2022**, en millimes par m3 pour les tranches 1-30, 31-60, 61-150 et 151 m3 et plus : 231/290/375/439 (01/01/2017), 231/309/403/504 (11/08/2018, secteur résidentiel selon la note (3) de la grille du 1er septembre 2018), 231/341/447/557 (01/06/2019), 231/368/556/824 (01/05/2022, en vigueur en 2024). Source : série steg-tarifs-residentiels de tunisia-data (documents de la STEG lus à l'image).
  - Règle : prix de la tranche atteinte sur toute la consommation (lecture de la mise en page des grilles) ; une consommation égale à une borne appartient à la tranche inférieure, comme pour l'électricité.
  - Limites : aucun arrêté tarifaire au JORT depuis 1992 ; prix par thermie non versés ; le paramètre `energie.gaz.prix` (2015, en dinars) reste sans source établie ; `cout_fixe` (1 778) et `reduction_puissance` (15) non revus.

## 0.193.0 - [#570](https://github.com/openfisca/openfisca-tunisia/pull/570)

* Évolution du système socio-fiscal (non rétrocompatible pour les dates du barème : `tarifs_par_tranche` est daté du 01/05/2014 au lieu du 01/01/2024, valeurs de 2024 inchangées).
* Périodes concernées : à compter du 01/05/2014.
* Zones impactées : `parameters/energie/electricite/` (`tarifs_par_tranche`, nouveaux `prix_par_palier`, `seuil_du_prix_unique`, `prix_de_la_tranche_atteinte_sur_toute_la_consommation`, `redevance_de_puissance`), `variables/energie/electricite.py`, `tests/formulas/energie/`.
* Détails :
  - **Grille résidentielle de la STEG (tranche économique, basse tension) datée de 2014 à 2022** : grilles du 1er mai 2014 (lue à l'image sur le document de la STEG), du 1er janvier 2017, du 1er septembre 2018, du 1er juin 2019 et du 1er mai 2022 (série steg-tarifs-residentiels de tunisia-data, concordante avec le guide socio-fiscal) ; règle de facturation : prix de la tranche atteinte sur toute la consommation jusqu'au seuil (200 kWh/mois, 100 depuis le 01/09/2018), paliers au-delà, prix de la tranche atteinte sur toute la consommation depuis le 01/05/2022.
  - Nouvelles variables `electricite_consommation_mensuelle` (kWh) et `electricite_prix_energie_hors_taxes` (millimes par mois, hors redevance et taxes).
  - Redevance de puissance : 500 mill/kVA/mois (01/05/2014), 700 (01/09/2018).
  - Limites : tarif économique (1 et 2 kVA) supposé ; aucun arrêté tarifaire au JORT depuis 1992 (acte d'homologation non identifié) ; `reduction_puissance` porte probablement la redevance sous un autre libellé (non vérifié).

## 0.192.0 - [#569](https://github.com/openfisca/openfisca-tunisia/pull/569)

* Correction d'un paramètre.
* Périodes concernées : du 29/08/2015 au 31/12/2015 (listes de produits de la TVA) ; notes seulement au-delà.
* Zones impactées : `parameters/fiscalite_indirecte/tva/taux_intermediaire/produits.yaml`, `parameters/fiscalite_indirecte/tva/taux_normal/produits.yaml`, `parameters/fiscalite_indirecte/tva/taux_reduit/produits.yaml`, `parameters/fiscalite_indirecte/tva/taux_nul/produits.yaml`, `tests/test_tva_listes_2015_2023.py`.
* Détails :
  - **Carte internet au taux normal dès le 29/08/2015** (et non au 01/01/2016) : la loi de finances complémentaire pour 2015 (loi n° 2015-30, art. 13 ; JORT n° 67 du 21/08/2015, p. 1890, relu) limite le n° 14 du tableau B bis (12 %) à l'internet « fixe » ; le n° 7 du tableau B bis de la LF 2016 ne fait que reprendre cette restriction. Nouvelle liste du taux normal datée du 29/08/2015 (date d'effet déjà retenue pour l'art. 20 de la même loi, dont la page 1892 est relue).
  - Limite : avant le 29/08/2015, le n° 14 ne visait que les fournisseurs de services internet et les centres publics d'internet ; une carte vendue par un opérateur de télécommunications n'en relevait pas (indécidable, statu quo à 12 %).
  - Transport rural « régulier » : références du transport mixte rural exonéré (LF 1993, art. 89) et de sa distinction du transport régulier (décret n° 98-2554, art. 31 et 32 ; arrêté du 22 janvier 2010) ajoutées à la note ; classement inchangé.

## 0.191.0 - [#568](https://github.com/openfisca/openfisca-tunisia/pull/568)

* Correction d'un paramètre.
* Périodes concernées : à compter du 01/01/2016 (listes de produits de la TVA).
* Zones impactées : `parameters/fiscalite_indirecte/tva/taux_intermediaire/produits.yaml`, `parameters/fiscalite_indirecte/tva/taux_normal/produits.yaml`, `parameters/fiscalite_indirecte/tva/taux_reduit/produits.yaml`, `tests/test_tva_listes_2015_2023.py`.
* Détails :
  - **Carte internet au taux normal depuis le 01/01/2016** (et non au taux réduit depuis 2019) : le n° 29 du tableau B §II (loi n° 2018-56, art. 64 ; JORT n° 104 du 28/12/2018, p. 4549) ne vise que la téléphonie fixe et l'internet fixe des particuliers, et la loi de finances pour 2021 (art. 26 ; JORT n° 128 du 25/12/2020, p. 3132) ne l'étend pas à l'internet mobile ; le tableau B bis de la loi de finances pour 2016 (n° 7) visait déjà le seul « Internet fixe ».
  - Limite : la carte de recharge est supposée viser l'internet mobile (l'abonnement à internet est un poste distinct de l'enquête) ; le libellé de l'enquête ne dit pas fixe ou mobile.

## 0.190.0 - [#567](https://github.com/openfisca/openfisca-tunisia/pull/567)

* Correction d'un paramètre.
* Périodes concernées : à compter du 01/01/2023 (listes de produits de la TVA).
* Zones impactées : `parameters/fiscalite_indirecte/tva/taux_intermediaire/produits.yaml`, `parameters/fiscalite_indirecte/tva/taux_normal/produits.yaml`, références des quatre listes, `tests/test_tva_listes_2015_2023.py`.
* Détails :
  - **Avocats, huissiers et notaires au taux normal au 01/01/2023** : le décret-loi n° 2022-79 (loi de finances pour 2023, art. 44 §1 ; JORT n° 141 du 23/12/2022, p. 3564) abroge le troisième tiret de l'article 7 n° 3 du code de la TVA, qui soumettait les professions libérales au taux de 13 %. Les autres frais de tribunaux restent au taux intermédiaire (contenu du poste non établi).
  - Référence de la LF 2023 relue (art. 44 §2 : chirurgie esthétique au taux normal, confirmé).
  - **Pages corrigées** dans les références (vérifiées page par page sur les PDF) : LF 2016, tableaux A et B en p. 3298-3304 ; LF 2017, art. 25 et 27 en p. 3834-3836 (restauration en p. 3836) ; LF 2019, art. 64 en p. 4549. Le CHANGELOG de la 0.189.0 est corrigé en conséquence.

## 0.189.0 - [#566](https://github.com/openfisca/openfisca-tunisia/pull/566)

* Correction d'un paramètre.
* Périodes concernées : à compter du 01/01/2015 (listes de produits de la TVA) ; bloc ajouté au 01/01/2023.
* Zones impactées : `parameters/fiscalite_indirecte/tva/*/produits.yaml`, `reforms/de_net_a_imposable.py`, `reforms/de_net_a_salaire_de_base.py`, `tests/test_tva_listes_2015_2023.py`.
* Détails :
  - **Restauration au taux normal depuis le 01/01/2017** (23 produits, et la glace consommée en restauration) : la loi de finances pour 2017 abroge le tableau B bis et limite le n° 4 du tableau B §II aux restaurants et cafés de 1re catégorie (loi n° 2016-78, art. 27 §3 et §5 ; JORT n° 105 du 27/12/2016, p. 3836). L'enquête ne distingue pas la 1re catégorie. Le transport de marchandises reste au taux réduit.
  - **Téléphonie fixe des particuliers au taux réduit depuis le 01/01/2019** (factures, recharges, frais d'installation ; l'appareil reste au taux normal) : tableau B §II n° 29 (loi n° 2018-56, art. 64 ; JORT n° 104 du 28/12/2018, p. 4549).
  - **Gaz naturel et gaz de ville au taux normal** (et non au taux intermédiaire en 2021) : l'article 7 n° 3 ne vise que le GPL ; classement probable, la portée du tableau A I n° 51 restant à établir.
  - **Chirurgie esthétique au taux réduit des médecins jusqu'au 31/12/2022**, au taux normal ensuite (LF 2023, art. 44, non relu) : nouveau bloc au 01/01/2023.
  - **Théâtre et transport rural exonérés** (tableau A II n° 6 et 7 d) ; **bicyclettes et cyclomoteurs au taux normal** (retirés du tableau A en 1992) ; **fournitures scolaires au taux réduit en 2021** (cahiers, tableau B I n° 12 bis), et non exonérées.
  - Référence de la LF 2017 corrigée (JORT n° 105 du 27/12/2016, et non n° 101 du 20/12/2016) ; libellés arabes des listes rendus neutres en date (ils indiquaient 7, 13 et 19 %).
  - Réformes `de_net_a_*` : message explicite quand scipy (extra `dev`) n'est pas installé, au lieu de `TypeError: 'NoneType' object is not callable`.
  - Limites : la 1re catégorie de restauration (7 %) n'est pas isolée ; le transport rural « régulier » garde le taux réduit (rapport au transport mixte rural non établi) ; le poste des fournitures scolaires mêle cahiers (7 %) et autres fournitures (19 %).

## 0.188.0 - [#565](https://github.com/openfisca/openfisca-tunisia/pull/565)

* Évolution du système socio-fiscal.
* Périodes concernées : du 01/01/2015 au 31/12/2020 (listes de produits de la TVA).
* Zones impactées : `parameters/fiscalite_indirecte/tva/taux_nul/produits.yaml`, `parameters/fiscalite_indirecte/tva/taux_reduit/produits.yaml`, `parameters/fiscalite_indirecte/tva/taux_intermediaire/produits.yaml`, `parameters/fiscalite_indirecte/tva/taux_normal/produits.yaml`, `tests/test_tva_listes_2015_2019.py`, `tests/test_droit_2015.py`.
* Détails :
  - **Listes datées de 2015 à 2019** pour les quatre taux (jusqu'ici, seule une liste intermédiaire partielle existait en 2015, et aucune liste n'était lue de 2016 à 2020). Chaque produit de la liste de 2021 est classé dans une seule liste à chaque date.
  - **Mouvements** : hôtellerie et excursions au taux réduit au 29/08/2015 (loi n° 2015-30, art. 20) ; cahiers au taux intermédiaire au 01/01/2016 (loi n° 2015-53, annexe 5) puis réduit au 01/01/2017 ; douches retirées des exonérations au 01/01/2016 ; enseignement, crèches, formation professionnelle et auto-écoles du taux nul au taux réduit au 01/09/2016 (loi n° 2015-53, art. 31) ; au 01/01/2017 (loi n° 2016-78), restauration et transport de marchandises au taux réduit, services internet au taux normal, sucre, lampes économiques et matériel informatique au taux réduit ; achat de logement au taux intermédiaire au 01/01/2018 (loi n° 2017-66, art. 44) ; internet au taux réduit au 01/01/2019 (loi n° 2018-56, art. 64).
  - **Liste intermédiaire de 2015 complétée** : gaz pour véhicule (propane et butane en vrac, loi n° 2014-59, art. 36), restauration, hôtellerie, internet, transport de marchandises et professions libérales (tableau B bis, 12 %).
  - Limites : hors mouvements relevés au registre des textes du guide socio-fiscal, la liste de 2015 est celle de 2021 ramenée au barème de 2015, sans vérification ligne à ligne contre les tableaux de 2015 ; les lois de finances pour 2017, 2018, 2019 et la loi de finances complémentaire pour 2015 sont citées d'après le guide, non relues au fascicule ; les mouvements de 2019 et 2020 autres que l'internet n'ont pas été recherchés ; indécidables (formation en coiffure ou couture, leçons particulières, matériel informatique, lampes économiques, postes mixtes électricité et gaz, bicyclettes, théâtre, chirurgie esthétique) documentés dans les références.

## 0.187.0 - [#564](https://github.com/openfisca/openfisca-tunisia/pull/564)

* Correction d'un paramètre.
* Périodes concernées : à compter du 01/01/2018 (café soluble) ; à compter du 01/01/1994 (tabac à priser).
* Zones impactées : `parameters/fiscalite_indirecte/accises/cafe_the/taux_25pct/produits.yaml`, `parameters/fiscalite_indirecte/accises/tabac/produits.yaml`, `tests/test_droit_consommation_1994_2017.py`.
* Détails :
  - **Café soluble** (slug `cafe`, « nescafé ») ajouté à la liste à 25 % de 2018 : la position 21.01 du tableau de la loi de finances pour 2018 (art. 45 ; JORT n° 101 du 19/12/2017, p. 4282-4284) vise les extraits, essences et concentrés de café, donc le café soluble, déjà inscrit dans la liste 2005-2015 (loi n° 2004-90, art. 73 : « y compris le café soluble »).
  - **Tabac à priser ou à chiquer** (slug `nefa`) ajouté à la liste du tabac à 135 % (1994 et 2018) : position 24.03, autres tabacs fabriqués (tableau « L » de 1994, tableaux de 2016 et 2018).

## 0.186.0 - [#563](https://github.com/openfisca/openfisca-tunisia/pull/563)

* Évolution du système socio-fiscal.
* Périodes concernées : du 01/01/1994 au 31/12/2017 (droit de consommation sur le café, le thé, le tabac et les boissons non alcoolisées).
* Zones impactées : `parameters/fiscalite_indirecte/accises/cafe_the/taux_25pct/`, `parameters/fiscalite_indirecte/accises/tabac/`, `parameters/fiscalite_indirecte/accises/boissons/`, `tests/test_droit_consommation_1994_2017.py`.
* Détails :
  - **Café et thé à 25 %** : café (09.01) et thé (09.02) dès le 1er janvier 1994 (loi n° 93-125, art. 50, tableau « L » ; JORT n° 100 du 31/12/1993, p. 2199 et 2295-2299) ; café soluble (Ex 21.01, slug `cafe`) ajouté au 1er janvier 2005 (loi n° 2004-90, art. 73 ; JORT n° 105 du 31/12/2004, p. 3444) ; liste vide en 2016-2017, le tableau de la loi de finances pour 2016 n'inscrivant plus ces positions (loi n° 2015-53, art. 44 et 92 ; JORT n° 104 du 29/12/2015, p. 3149-3151).
  - **Tabac à 135 %** (24.02, 24.03) dès le 1er janvier 1994 (tableau « L »), confirmé par le tableau de 2016.
  - **Boissons non alcoolisées à 25 %** : Ex 22-02 dès le 1er janvier 1994 ; legmi fermenté (22-06) dès le 4 août 1997 (décret n° 97-1368) ; jus de fruits et de légumes (20.09) dès le 1er janvier 2016.
  - Limites : aucun texte modificatif relevé de 1995 à 2015 sur ces positions, mais les lois de finances complémentaires et les décrets de suspension de la période n'ont pas été parcourus un à un ; jus avant 2016 indécidable (hors liste).

## 0.185.0 - [#562](https://github.com/openfisca/openfisca-tunisia/pull/562)

* Évolution du système socio-fiscal (grandeurs non juridiques).
* Périodes concernées : année 2015 (coût de revient de l'électricité) ; du 01/05/2014 au 31/12/2014 (subventions unitaires des carburants).
* Zones impactées : `parameters/energie/electricite/cout_de_revient.yaml`, `parameters/produits_subventionnes/carburants/`, `tests/test_non_droit_2015.py`.
* Détails :
  - **Coût de revient moyen du kWh STEG** : 218,4 millimes/kWh en 2015 (Observatoire national de l'énergie et des mines, Mémento 2016, p. 38 ; lu sur image), null au 1er janvier 2016. Grandeur comptable, pas de droit ; sert à mesurer la subvention implicite.
  - **Subventions unitaires estimées des carburants** (Banque mondiale, WPS 7312, tableau 3, « valid May 2014 ») : essence 0,186 DT/l, gasoil 0,334 DT/l, GPL 1,220 DT/kg ; null au 1er janvier 2015 (aucune estimation de 2015 trouvée).

## 0.184.0 - [#561](https://github.com/openfisca/openfisca-tunisia/pull/561)

* Évolution du système socio-fiscal.
* Périodes concernées : à compter du 01/01/2016 (droits de consommation sur l'essence super sans plomb et le gaz-oil) ; à compter du 01/01/2015 (liste des produits au taux de TVA intermédiaire).
* Zones impactées : `parameters/fiscalite_indirecte/accises/produits_petroliers/`, `parameters/fiscalite_indirecte/tva/taux_intermediaire/produits.yaml`, `tests/test_droit_2015.py`.
* Détails :
  - **Droit de consommation** : essence super sans plomb 19,9615 → 41,382 D/hl et gaz-oil 5,8309 → 12,116 D/hl au 1er janvier 2016 (loi n° 2015-53, art. 44 et 92 ; JORT n° 104 du 29/12/2015, p. 3150). Le tarif de 1999 ne court donc plus au-delà de 2015. Propane et butane (≤ 13 kg : 8,256 ; vrac : 44,700 D/t) : valeurs de 1999 reconfirmées en 2016, documentation complétée.
  - **TVA au taux de 12 %** : liste de produits valable dès le 1er janvier 2015 (électricité basse tension domestique, pétrole lampant, gaz-oil, fuel-oil, gaz de pétrole en bouteille), loi n° 2014-59, art. 36 et 46 ; JORT n° 105 du 30/12/2014, p. 3468 et 3472.

## 0.183.0 - [#560](https://github.com/openfisca/openfisca-tunisia/pull/560)

* Évolution du système socio-fiscal.
* Périodes concernées : du 01/04/2015 (palier de 150 dinars) ; du 01/01/2012 au 24/05/2020 (majoration par enfant) ; du 03/07/2013 (fêtes religieuses) et du 01/09/2012 (rentrée) au 24/05/2020 ; la 1re valeur de l'allocation 150 DT passe du 01/01/2015 au 01/04/2015.
* Zones impactées : `parameters/prestations/non_contributives/pnafn/`, `tests/test_prestations_assistance.py`.
* Détails :
  - **Allocation PNAFN** : le palier de 150 dinars prend effet le 1er avril 2015 (et non le 1er janvier) ; 120 dinars reste en vigueur jusqu'au 31 mars 2015. Sources : L'Économiste maghrébin (24/03/2015), communiqué de la Présidence du gouvernement (14/04/2015). La Banque mondiale écrit 130 dinars pour 2015 (probable moyenne annuelle).
  - **Nouveaux paramètres d'avant l'Amen social**, sous `pnafn/`, valables jusqu'au 24/05/2020 (`null` au 25/05/2020, relais par `amen_social`) : `complement_enfant/montant` (10 DT par mois et par enfant, depuis 2012) et `nombre_max` (3, circulaire n° 11 du 28/08/2009) ; `aides_ponctuelles/fetes_religieuses/{ramadan,aid_al_fitr,aid_al_adha}` (40 DT) ; `aides_ponctuelles/scolarite/` (30 DT par élève, 100 DT par étudiant, plafonds de 3 élèves et 2 étudiants par famille).
  - **Aucun texte publié au JORT** : pratique administrative, établie par la presse et une étude ; chaque fichier le dit et rappelle la recherche négative.

## 0.182.3 - [#557](https://github.com/openfisca/openfisca-tunisia/pull/557)

* Amélioration technique.
* Périodes concernées : aucune (aucune valeur ne change).
* Zones impactées : `parameters/`, `units.yaml`, `scripts/libelles_ar.py`, `scripts/libelles_ar.csv`, `scripts/libelles_ar_grilles.py`, `scripts/libelles_ar_grilles.csv`, `.gitignore`.
* Détails :
  - **Libellés arabes** : 1 567 paramètres et nœuds reçoivent `metadata.label_ar`, que l'explorateur de législation affiche en arabe (LexImpact, MR !7). Les grilles (fonction publique, conventions collectives) sont traitées à part, ci-dessous.
  - **Sources** : `scripts/libelles_ar.csv` (1 418 libellés français distincts) porte pour chacun le libellé arabe, son `statut` et sa `source`. 41 sont `valide` (repris du glossaire bilingue des repères socio-fiscaux tunisiens ou de l'édition arabe du JORT) ; 1 376 sont `provisoire` (traduction imposant les termes du glossaire). Une relecture terminologique (cohérence avec le glossaire, 21/12/2026) a corrigé deux libellés (« industrie du cuir », « salaire de référence » du régime agricole amélioré) ; un libellé composé reste `provisoire` tant qu'il n'est pas attesté en entier ou relu par un arabophone.
  - **Script** : `scripts/libelles_ar.py extraire` régénère le CSV depuis les `description` en gardant les traductions ; `appliquer` écrit `label_ar` par édition de lignes (le reste des fichiers est intact) et relit chaque fichier.
  - **Libellés arabes des grilles** : les 32 441 paramètres et nœuds de la fonction publique (30 737) et des conventions collectives sectorielles (1 704 : assurances, bâtiment et travaux publics, textile) reçoivent `metadata.label_ar`, tous `provisoire`.
  - **Composition par motifs** : `scripts/libelles_ar_grilles.py` ne traduit que les unités — 629 grades et 115 titres de corps dans `scripts/libelles_ar_grilles.csv` (colonnes `fr`, `type`, `corps`, `ar`, `statut`, `source`, `motif`) — et compose le reste : `رتبة {grade}`, `المرتب الأساسي الشهري للدرجة N من رتبة {grade}`, `المنحة الخصوصية الشهرية …` ; les conventions collectives sont traduites segment par segment (السلم, الصنف, الدرجة, « دون اعتبار المنحة الإضافية المؤقتة »). `composer` échoue si une description échappe aux motifs ; le CSV complet composé (`libelles_ar_grilles_composes.csv`, 11 Mo) est régénéré et non versionné.
  - **Termes** : الرتبة (grade), الدرجة (échelon), المرتب الأساسي, المنحة الإضافية المؤقتة suivent le glossaire bilingue (entrées `valide`) ; « degré », « ordre » et « grade » numérotés d'un grade sont rendus par الصنف pour ne pas se confondre avec l'échelon. Noms de grades et de corps non attestés par l'édition arabe des statuts particuliers : à relire.
  - `scripts/libelles_ar.py` : `fichiers(grilles=…)` et `appliquer(traductions, grilles=…)` servent les deux lots.
  - **Dépendance** : à fusionner seulement après la publication d'`@tax-benefit/openfisca-json-model` acceptant `label_ar` et le déploiement de l'explorateur correspondant ; avant, la conversion des paramètres (explorateur, DBnomics) refuse la clé (« Unexpected entry »).
  - **Unités** : `units.yaml` donne `label_ar` et `short_label_ar` aux 36 unités (د.ت, دينار في الشهر…), affichés par l'explorateur sur les pages arabes ; « dinar pour cent kilogrammes » devient دينار للقنطار (terme des arrêtés de campagne).
  - `marche_travail/temps_travail/travail_domestique/index.yaml` : espaces de fin de ligne retirées (yamllint).

## 0.182.2 - [#559](https://github.com/openfisca/openfisca-tunisia/pull/559)

* Amélioration technique.
* Périodes concernées : aucune (aucune valeur modifiée).
* Zones impactées : `prelevements_sociaux/atmp`, `prelevements_sociaux/atmp_avant_transfert`, `scripts`, `socle.toml`, `Makefile`, `reports/source_audit.md`.
* Détails :
  - **Audit des sources par la commande du socle.** `scripts/generate_source_audit.py` est retiré au profit de `ppg-source-audit`, commande générique du [socle socio-fiscal](https://github.com/benjello/socle-socio-fiscal), lancée par `make source-audit` (`uv run --with-editable`, sans dépendance nouvelle du paquet). Les réglages tunisiens (hôte probant `www.pist.tn`, hôte non probant `gitlab.com`, motif des textes cités) sont dans `socle.toml` ; le rapprochement avec le cache du JORT, repris du script, dans `scripts/audit_sources_jort.py` (fonction `resoudre`). Sur le même arbre, la commande redonne tous les compteurs du script retiré (31 547 paramètres avec valeur, 26 052 référencés, 2 712 liens probants, 555 textes cités dont 14 introuvables, 9 012 valeurs antérieures à la signature, 3 067 dates non couvertes) et la même résolution texte par texte. `reports/source_audit.md` est régénéré, au format plus compact de la commande.
  - **Six fichiers de taux AT/MP renommés** : leur nom portait une espace, si bien que le paramètre, chargé, était inatteignable en accès pointé (`parameters(period).prelevements_sociaux.atmp...`). Les valeurs sont inchangées ; les `index.yaml` suivent.
    - `atmp/construction_et_reparation navale` → `atmp/construction_et_reparation_navale` ;
    - `atmp/location_de_la main_d_oeuvre_pour_les_services_administratifs` → `atmp/location_de_la_main_d_oeuvre_pour_les_services_administratifs` ;
    - `atmp/activites_annexes_du_btp/installation_de menuiserie_bois_métallique_et_serrurerie` → `atmp/activites_annexes_du_btp/installation_de_menuiserie_bois_metallique_et_serrurerie` ;
    - les trois mêmes sous `atmp_avant_transfert`.
  - Seul l'identifiant exposé par l'API Web (`/parameter/<nom>`) change pour ces six paramètres ; aucune variable ni aucun test ne les lisait.

## 0.182.1 - [#556](https://github.com/openfisca/openfisca-tunisia/pull/556)

* Amélioration technique.
* Périodes concernées : aucune.
* Zones impactées : `parameters/marche_travail/conventions_collectives`, `scripts/remonter_references_conventions.py`, `tests/test_conventions_collectives.py`.
* Détails :
  - **Références portées au nœud de la grille.** Chaque case d'une grille de salaires répétait, à chaque date, la référence entière du texte qui publie la grille. Les références que les cases partagent à une date sont désormais portées par le nœud qui les regroupe (`metadata.reference`, daté) : le nœud du fichier pour les cases d'une échelle ; l'`index.yaml` du dossier pour les échelles d'une grille rangée une échelle par fichier, et pour la grille du personnel occasionnel du bâtiment, rangée une case par fichier. Une case ou une échelle dont la référence lui est propre la garde. Le nœud `conventions_collectives` passe de 21 Mo à 4,5 Mo.
  - La note de chaque référence ne recopie plus la valeur de la case (« échelle 12, échelon 1 : 293,894 dinars par mois »), qui doublait `values`. Aucune valeur n'est modifiée.
  - **Lecture** : la référence d'une case à une date est la sienne si elle en a une, sinon celle du nœud ancêtre le plus proche qui en porte une à cette date. Les outils qui lisent les références case par case doivent appliquer cette règle ; l'explorateur des paramètres le fait depuis legislation-parameters-explorer!6.
  - `scripts/remonter_references_conventions.py` (idempotent) fait la transformation et vérifie, avant d'écrire, que la référence effective de chaque case est inchangée, au segment de valeur près.
  - Le script vérifie que la référence effective de chaque case est inchangée ; un contrôle indépendant le confirme sur les 1 581 cases et leurs 32 184 dates.
  - Tests : `references_de` applique la règle de lecture ; les 7 803 tests `pytest tests` et les 8 189 tests de `openfisca test tests` passent.

## 0.182.0 - [#554](https://github.com/openfisca/openfisca-tunisia/pull/554)

* Évolution du système socio-fiscal : amélioration de la précision du calcul.
* Périodes concernées : toutes.
* Zones impactées : `variables/prelevements_obligatoires/impot_revenu/irpp.py`, `variables/prelevements_obligatoires/impot_revenu/revenus_categoriels/`.
* Détails :
  - **Revenus des enfants à charge** (Code de l'IRPP et de l'IS, art. 5 al. 1) : ils sont ajoutés à ceux du chef de famille pour toutes les catégories. Les salaires et pensions (`tspr`), les revenus fonciers, les revenus de capitaux mobiliers (`rvcm`) et les revenus de source étrangère n'étaient lus que sur le déclarant, alors que `bic`, `bnc` et `beap` sommaient déjà tous les membres du foyer. L'imposition distincte d'un enfant se modélise en le plaçant dans son propre foyer, comme déclarant.
  - **Retenue à la source** : la déduction pour charges de famille n'est appliquée qu'au salaire du déclarant, plus à celui d'une personne à charge.
  - **Épouse chef de famille** : l'épouse est chef de famille lorsque son mari ne dispose d'aucune source de revenu et qu'elle en a une ; le mari perd alors cette qualité. Les époux étant imposés séparément, le revenu du conjoint est lu dans le ménage (rôles `personne_de_reference` et `conjoint`). Sans conjoint dans le ménage, la règle antérieure s'applique. Nouvelles variables : `dispose_d_un_revenu`, `conjoint_dans_le_menage`, `conjoint_dispose_d_un_revenu`.
  - Limites : les abattements forfaitaires plafonnés (frais professionnels, revenus fonciers forfaitaires) s'appliquent au total du foyer et non par personne ; le cas de l'épouse remariée ayant la garde d'enfants d'un précédent mariage n'est pas modélisé.
  - Tests : `tests/formulas/impot_revenu/chef_de_famille.yaml`, `tests/formulas/impot_revenu/revenus_personnes_a_charge.yaml`.

## 0.181.1 - [#555](https://github.com/openfisca/openfisca-tunisia/pull/555)

* Amélioration technique.
* Périodes concernées : aucune.
* Zones impactées : `pyproject.toml`, `uv.lock`.
* Détails :
  - **openfisca-core** : borne relevée à `>=44, <47`, pour permettre openfisca-core 46 (46.1.1). Le verrou fourche selon la version de Python : openfisca-core 46 abandonne Python 3.10, qui reste sur 45.0.5 ; Python 3.11 et plus reçoivent 46.1.1.
  - Changements cassants de la 46.0.0 sans effet ici : retrait de Python 3.10 et des extras `dev` et `tracker` (l'extra `web-api`, utilisé, est conservé). La 46.0.3 corrige `Simulation.clone`, qui partageait son stockage avec la simulation d'origine.
  - Sous openfisca-core 46.1.1 (Python 3.14) : les 8 189 tests de `openfisca test tests`, les 7 803 tests `pytest tests` et les 302 tests du système des pensions passent, comme sous 45.0.5.

## 0.181.0 - [#552](https://github.com/openfisca/openfisca-tunisia/pull/552)

* Changement non rétrocompatible.
* Périodes concernées : toutes.
* Zones impactées : `entities.py`, `variables/mesures.py`, `scenarios.py`.
* Détails :
  - **Un foyer fiscal = un contribuable.** Les époux sont imposés séparément (Code de l'IRPP et de l'IS, art. 2, 5 et 42) : le rôle `declarant` du foyer fiscal n'a plus qu'un sous-rôle, `declarant_principal`, et n'admet qu'un déclarant. Le sous-rôle `conjoint` est retiré. Le chef de famille déclare ses enfants à charge (`personnes_a_charge`) ; son épouse déclare dans son propre foyer.
  - Une situation à deux déclarants dans un foyer est désormais refusée à la construction (`SituationParsingError`). Elle donnait auparavant un résultat faux sans erreur : l'IRPP du foyer ignorait les revenus du second déclarant. **Migration** : un foyer par époux, `{"declarants": ["conjoint"]}`. Les lectures `foyer_fiscal.declarant_principal(...)` sont inchangées.
  - `impots_directs` : l'IRPP du foyer est porté, en négatif, par son déclarant ; la retenue à la source retranchée au conjoint d'un même foyer (0.179.1) n'a plus d'objet.
  - `scenarios.init_single_entity` place `parent2` dans son propre foyer fiscal.
  - Tests : `tests/test_foyer_fiscal.py` ; `tests/formulas/mesures/revenu_disponible.yaml` et `tests/formulas/impot_revenu/deduction_rente.yaml` réécrits (un foyer par époux).

## 0.180.0 - [#551](https://github.com/openfisca/openfisca-tunisia/pull/551)

* Évolution du système socio-fiscal : correction d'un crash et d'erreurs de calcul, nouvelles variables.
* Périodes concernées : à partir du 08/04/2022.
* Zones impactées : `variables/prestations/non_contributives/allocation_familiale.py`.
* Détails :
  - **Les allocations familiales non contributives (programme Amen social) n'étaient pas calculables** : l'éligibilité appelait une variable inexistante (`pnafn_eligible`).
  - **Allocation des 6 à 18 ans** : la condition d'âge `(6 <= age) * (age >= 18)` ne retenait que les jeunes de 18 ans et plus ; la formule utilisait le montant des moins de six ans et commençait en juillet 2022. Elle utilise désormais `allocation_familiale_6_18` et commence au 9 novembre 2025, date à laquelle l'arrêté conjoint du 3 novembre 2025 devient exécutoire.
  - **Allocation des moins de six ans** : elle commence au 8 avril 2022 (arrêté conjoint du 1er avril 2022), au lieu de juin 2020.
  - **Bénéficiaires** : familles pauvres (`amg_1`) et familles à revenu limité (`amg_2`) non affiliées à un régime de sécurité sociale. Nouvelles variables : `menage_affilie_securite_sociale` (lue sur `couverture_sociale_legale`) et `eligible_allocation_familiale_non_contributive`. Les textes n'excluent pas expressément les familles pauvres affiliées ; la formule suit leur lettre.
  - Tests : `tests/formulas/prestations/non_contributives/allocation_familiale_non_contributive.yaml`.

## 0.179.1 - [#549](https://github.com/openfisca/openfisca-tunisia/pull/549)

* Correction d'un crash et d'un double compte.
* Périodes concernées : toutes.
* Zones impactées : `variables/mesures.py`, `variables/prestations/contributives/prestations_familiales.py`, `variables/prelevements_obligatoires/impot_revenu/irpp.py`.
* Détails (issue [#548](https://github.com/openfisca/openfisca-tunisia/issues/548)) :
  - **`impots_directs`** : l'IRPP du foyer fiscal n'est plus recopié sur chaque membre ni ajouté au revenu disponible ; il est porté, en négatif, par le déclarant principal. `revenus_du_travail` étant brut de la retenue à la source sur salaires, il n'y a pas de double compte : pour un salarié seul, `revenu_disponible` égale le salaire net à payer. Un conjoint déclaré dans le même foyer, dont les revenus n'entrent pas dans l'IRPP du foyer, se voit retrancher sa propre retenue à la source sur salaires (exacte pour un salaire seul, approchée s'il a d'autres revenus ; l'IRPP par déclarant reste à modéliser).
  - **`salaire_unique`** (annuelle) somme les mois de `salaire_imposable` (mensuelle) avec `ADD`, et importe `xor_` (absent) : la variable, `majoration_salaire_unique` et `prestations_familiales` se calculent de nouveau.
  - **`deduction_rente`** somme la `rente` des membres du foyer fiscal (la variable est individuelle).
  - Tests YAML : `tests/formulas/mesures/revenu_disponible.yaml`, `tests/formulas/prestations/contributives/salaire_unique.yaml`, `tests/formulas/impot_revenu/deduction_rente.yaml`.

## 0.179.0 - [#550](https://github.com/openfisca/openfisca-tunisia/pull/550)

* Amélioration technique.
* Zones impactées : `openfisca_tunisia/cas_types/` (nouveau), `tests/test_cas_types_canoniques.py` (nouveau).
* Détails :
  - **Cas types canoniques** : cinq ménages fictifs (célibataire au SMIG ; couple, 2 enfants, 3 SMIG ; couple bi-actif du public, 1 enfant, 4 + 2 SMIG ; retraité seul, pension de 2 SMIG ; couple, 3 enfants, SMIG, transfert monétaire permanent) définis dans `canoniques.yaml` par leurs seuls attributs législatifs, montants en multiples du SMIG 48 h (`marche_travail.smig_48h_mensuel`).
  - `openfisca_tunisia.cas_types.situation(nom, annee, **modifications)` construit la situation en variables natives (`salaire_de_base`, `marie`, `male`, enfants personnes à charge du foyer du déclarant principal) ; salaire imposable, nombre d'enfants à charge, qualité de chef de famille, impôts et transferts sont calculés par le modèle. Un cas amendé est un cas de base plus des modifications explicites.
  - Convention de couple : l'époux est déclarant principal et chef de famille, les enfants sont à sa charge, l'épouse déclare dans son propre foyer fiscal.
  - Valeurs attendues 2021 et 2024 (cotisations, salaire imposable, revenu net, déduction pour charges de famille, IRPP, contribution sociale de solidarité, transfert monétaire permanent), recalculées à la main dans le test.

## 0.178.0 - [#545](https://github.com/openfisca/openfisca-tunisia/pull/545)

* Évolution du système socio-fiscal.
* Périodes concernées : à partir du 01/01/2018 (recul de 2024 à 2018 pour les feuilles sourcées).
* Zones impactées : `parameters/fiscalite_indirecte/accises/cafe_the/taux_25pct/`, `parameters/fiscalite_indirecte/accises/cafe_the/taux_10pct/`, `parameters/fiscalite_indirecte/accises/tabac/`, `parameters/fiscalite_indirecte/accises/boissons/`, `parameters/fiscalite_indirecte/accises/autres/taux_10pct/`, `parameters/fiscalite_indirecte/accises/autres/taux_100pct/`.
* Détails :
  - **Source primaire établie pour les accises ad valorem** : loi n° 2017-66 du 18 décembre 2017, portant loi de finances pour l'année 2018, article 45 (JORT n° 101 du 19 décembre 2017, pp. 4282-4284). Cet article abroge et remplace intégralement le tableau annexé à la loi n° 88-62 du 2 juin 1988 fixant les droits de consommation. Le café et le thé bruts (positions 09.01 et 09.02) ne figurent plus au tableau 2018.
  - **Six feuilles re-datées de 2024-01-01 à 2018-01-01**, avec `metadata.reference` datée citant l'article 45 : `cafe_the/taux_25pct` (position 21.01, extraits/essences café-thé, 25 %), `cafe_the/taux_10pct` (position 21.05, glaces de consommation, 10 %), `tabac/taux` (positions 24.02 et 24.03, cigares/cigarettes et autres tabacs fabriqués, 135 %), `boissons/taux` (positions Ex 20.09, Ex 22.02 et 22.06, jus de fruits/légumes, boissons non alcooliques et autres boissons fermentées, 25 %), `autres/taux_10pct` (positions 17.04 et Ex 18.06, sucreries et chocolat, 10 %), `autres/taux_100pct` (position Ex 22.08, eaux-de-vie/whiskies/pastis, 100 %). Les listes `produits` adjacentes sont re-datées à l'identique pour rester cohérentes avec le taux.
  - **Vérification résiduelle 2019-2021, effectuée sur le texte intégral des trois lois de finances suivantes** : la loi n° 2018-56 du 27 décembre 2018, portant loi de finances pour l'année 2019 (JORT n° 104 du 28 décembre 2018), modifie le tableau 88-62 par son article 69 mais uniquement sur deux points étrangers à nos positions : suppression de la position 19.05 (boulangerie/pâtisserie/biscuiterie, qu'aucun produit du modèle ne classait sur cette position) et restriction de la position Ex 33.02 (mélanges de substances odoriférantes, non modélisée). La loi n° 2019-78 du 23 décembre 2019, portant loi de finances pour l'année 2020 (JORT n° 104 du 27 décembre 2019), ne modifie aucune position du tableau 88-62 (recherche systématique des positions 17.04 à 24.03 et de la mention « 88-62 » dans le texte intégral : aucune occurrence pertinente). La loi n° 2020-46 du 23 décembre 2020, portant loi de finances pour l'année 2021 (JORT n° 128 du 28 décembre 2020, article 20), ne modifie que les bières et les vins (positions 22.03 et Ex 22.04), confirmé déjà lors d'une vérification antérieure. Aucun texte entre 2018 et 2021 ne touche donc aux positions 17.04, Ex 18.06, Ex 20.09, 21.01, Ex 21.03, 21.05, Ex 22.02, 22.06, Ex 22.08, 24.02 ou 24.03 : la re-datation au 1er janvier 2018 est sûre jusqu'à la loi de finances 2021 incluse.
  - **Anomalies de classement signalées sans correction (hors périmètre de sourcing des taux)** : dans `autres/taux_10pct/produits.yaml`, les produits `confiture_et_compote_de_fruits` et `maassel_chicha` ne correspondent à aucune position du tableau 88-62 de 1988 ou de 2018 (la confiture relèverait plutôt de la position 20.07, non taxée au tableau ; le maassel à chicha est un produit à base de tabac qui relèverait de la position 24.03 à 135 %, non de 17.04/18.06 à 10 %) ; le taux de 10 % reste sourcé pour les sept autres produits de la liste.
  - **Feuilles ad valorem non re-datées, à sourcer séparément** : `autres/taux_25pct` (seul produit listé, `produits_a_base_d_ufs`, introuvable à toute position du tableau 88-62 de 1988 ou de 2018) et `autres/taux_135pct` (seul produit listé, `vape_recharge`, probablement issu d'un texte postérieur à 2018 sur le vapotage, non présent au tableau de 1988 ni à celui de 2018).
  - **Taux non touchés, hors périmètre de cette PR** : `autres/taux_2pct` et `autres/taux_7pct` (accises spécifiques sur carburants pour véhicules, à rapprocher des tarifs spécifiques déjà sourcés dans `produits_petroliers/`), ainsi que les taux spécifiques déjà bien datés et sourcés de `alcool/`, `bieres_vins_alcools/` et `produits_petroliers/`.

## 0.177.0 - [#544](https://github.com/openfisca/openfisca-tunisia/pull/544)

* Évolution du système socio-fiscal.
* Périodes concernées : à partir du 01/01/2021.
* Zones impactées : `parameters/fiscalite_indirecte/tva/taux_nul/produits.yaml`, `parameters/fiscalite_indirecte/tva/taux_reduit/produits.yaml`, `parameters/fiscalite_indirecte/tva/taux_intermediaire/produits.yaml` (créé), `parameters/fiscalite_indirecte/tva/taux_normal/produits.yaml`.
* Détails :
  - **108 classements TVA ajoutés au bloc 2021 des listes de produits** (chantier B2 du dépôt ceq-tunisie : produits ENBCV non classés, arbitrés en droit par lots), et **création de la liste `taux_intermediaire/produits.yaml`** (13 %) qui n'existait pas encore. Répartition : 82 → taux_normal, 15 → taux_intermediaire, 9 → taux_nul, 2 → taux_reduit.
  - **Habillement, chaussures et effets personnels (69 slugs) → taux_normal** : article 7, alinéa 1er du code TVA (taux normal par défaut) ; le tableau C est abrogé au 1/1/2007 (loi 2006-80, art. 13, JORT n° 102, p. 4302).
  - **Produits pétroliers, électricité/gaz STEG, logement neuf et professions juridiques (15 slugs) → taux_intermediaire (13 %)** : article 7, numéro 3 du code (LF 2017 art. 27 et LF 2018 art. 43) — produits pétroliers (1er tiret), électricité et gaz (2e tiret, 13 % de 2018 à 2024), logements des promoteurs (4e tiret), professions libérales juridiques (3e tiret, borné à 2022).
  - **Formation professionnelle et chicha au café (2 slugs) → taux_reduit** : tableau B — II-6 pour la formation professionnelle (LF 2016 art. 30, en vigueur au 1/9/2016) et II-4 pour la restauration/cafés de 1re catégorie (LF 2017 art. 27 ; LF 2018 art. 43).
  - **Céréales en grain et livres non scolaires (4 slugs) → taux_nul** : blé dur, blé tendre et orge en grain hors champ côté producteur (art. 1er I) et tableau A I-1/I-2 ; livres et brochures au tableau A I-18.
  - **Viandes fraîches (chameau, ovine, bovine), autres légumes frais et sel (5 slugs) → taux_nul** : exonération du commerce de détail des produits alimentaires (LF 1996 art. 44, JORT n° 104 des 29-31/12/1995, p. 2372, effet 1/7/1996) ; alignement sur les viandes ovine/bovine/caprine déjà classées (PR #540).
  - **Divers non alimentaires (8 slugs : bijoux, réparation et cabines téléphoniques, autres dépenses de loisirs/culturelles/biens durables/non alimentaires, autres services liés à l'habitation) → taux_normal** : article 7, alinéa 1er (taux normal par défaut).
  - **Produits alimentaires industriels (5 slugs : autres produits à base de céréales, fruits en conserve, condiments, vinaigre, autres produits laitiers) → taux_normal** : TVA d'amont au taux normal, seule la marge de détail est exonérée — cohérence avec l'arbitrage leben/sucres aromatisés de la PR #540.
  - **Classements à confirmer** : `sel` (classé taux_nul comme aliment de base non transformé, note de doute) ; `burnous`, `kachabia_gadroun`, `fouta`, `safsari_haik_hrem` (lacune sur le décret artisanat local du tableau B III-2, classés taux_normal par défaut).
  - Contrôles : zéro doublon à l'intérieur de chaque liste, zéro slug présent dans deux listes ; comptages avant → après : taux_nul 284 → 293, taux_reduit 111 → 113, taux_intermediaire 0 → 15, taux_normal 370 → 452.
  - `index.yaml` de `taux_intermediaire` : `produits` ajouté à l'ordre des enfants.

## 0.176.0 - [#543](https://github.com/openfisca/openfisca-tunisia/pull/543)

* Évolution du système socio-fiscal.
* Périodes concernées : à partir du 01/01/1990.
* Zones impactées : `variables/prelevements_obligatoires/cotisations_sociales`, `parameters/prelevements_sociaux/autres`.
* Détails :
  - **Retenue syndicale UGTT paramétrée** : la formule de `ugtt` lit le nouveau paramètre `prelevements_sociaux.autres.retenue_syndicale_ugtt` (3 DT/mois) au lieu du montant codé en dur (le « TODO put this value (3) in parameters » est soldé).
  - **Sources et limites documentées dans le paramètre** : montant attesté seulement pour 2024 (circulaire n° 37 de la présidence du gouvernement du 26/12/2023, système du check-off — connue par la presse, lepointtn.com 27/12/2023, aucune publication au JORT) ; historique antérieur non traçable (circulaires annuelles non publiées), valeur maintenue constante depuis 1990 par convention, à réviser ; prélèvement suspendu début 2026 faute de circulaire (BusinessNews 06/02/2026).
  - **Nouvel input `adherent_ugtt`** (booléen, défaut True = comportement historique du modèle) : le périmètre légal de la retenue est celui des seuls agents publics adhérents ayant signé le formulaire, pas tous les affiliés CNRPS — le défaut True est assumé et documenté dans le label.
  - **Condition d'assiette** : la retenue n'est opérée que si `assiette_cotisations_sociales` > 0 (une retenue à la source sur le salaire suppose un salaire versé) ; auparavant les 3 DT étaient prélevés même à assiette nulle.
  - Tests `tests/formulas/cotisations/ugtt.yaml` : CNRPS salaire 1 000 → 3 ; non-adhérent → 0 ; salaire nul → 0 ; RSNA → 0. Les fiches de paie existantes (`enseignant.yaml`, `salarie_fictif.yaml`) passent inchangées.

## 0.175.0 - [#542](https://github.com/openfisca/openfisca-tunisia/pull/542)

* Évolution du système socio-fiscal.
* Périodes concernées : à partir du 19/07/1995 (classes TNS) et du 01/01/1974 (plafond du régime complémentaire).
* Zones impactées : `variables/prelevements_obligatoires/cotisations_sociales`, `sous_ensembles` (le système fiscal lit désormais le sous-arbre `retraite`).
* Détails :
  - **Assiette légale des cotisations des travailleurs non salariés (RTNS) : classes de revenu forfaitaire** (art. 7 du décret n° 95-1166 — le même barème de classes que le revenu de référence des pensions, déjà paramétré sous `retraite.rtns.revenu_reference.classes`). Nouveaux inputs `classe_cotisation_tns` (1 à 10, coefficients 1 à 18) et `tns_secteur_agricole` (assiette SMAG x jours_annuels_smag au lieu du SMIG 48 h) ; `assiette_cotisations_sociales` reçoit une `formula_1995_07_19` qui applique le forfait quand la classe est renseignée. **Classe non renseignée (défaut) : comportement inchangé** (assiette = salaire déclaré, approximation documentée — les tests existants, dont CRES, passent à l'identique).
  - **Plafond de l'assiette du régime complémentaire paramétré** : `retraite_complementaire_salarie`/`_employeur` lisent `retraite.rsna.salaire_reference.limite_multiple_smig` (6, art. 18 du décret n° 74-499, rédactions 1974/1990/1994) au lieu du facteur 6 codé en dur ; labels précisés (adhésion d'ENTREPRISE, conventionnelle — arrêté du 18 novembre 1978, règlement art. 3-4 et 6).
  - `sous_ensembles.SOUS_ARBRES_FISCAL` : ajout de `retraite` (un sous-arbre peut être lu par plusieurs systèmes — même principe que `marche_travail`).
  - Tests `tests/formulas/cotisations/cotisations_tns_classes.yaml` : classes 1 et 10 non agricoles (63,15 / 1 136,73 DT/mois en 2021), classe 1 agricole (60,72), fallback sans classe (147,10 sur 1 000), complémentaire avec et sans adhésion (12,72 / 25,45 ; 0).
  - Besoin repéré en portant l'analyse CEQ Tunisie sur le moteur (P4 — cotisations par le moteur) ; sources : rapports juridiques CEQ (décret 95-1166, décret 2007-1406, arrêté du 18/11/1978, décret 74-499).

## 0.174.0 - [#541](https://github.com/openfisca/openfisca-tunisia/pull/541)

* Évolution du système socio-fiscal.
* Périodes concernées : à partir du 01/01/2011.
* Zones impactées : `parameters/impot_revenu/regimes_speciaux/forfaitaire`.
* Détails :
  - **Régime forfaitaire BIC (articles 44 bis à 44 sexies du CIRPPIS) : arbre paramétrique daté et sourcé au JORT, 2011 → aujourd'hui**, en remplacement du `taux_imposition` = 0,10 marqué « à titre d'exemple » (valeur ne correspondant à aucune période de l'historique).
  - `taux_imposition` (achat-revente/production) : 2 % (LF 2011, loi 2010-58 art. 32) puis **3 % dès 2016 sur la fraction du CA excédant 10 000 DT** (LF 2016, loi 2015-53 art. 17 ; note commune DGI n° 27/2016) ; nouveau `taux_imposition_services` : 2,5 % (2011-2015) puis 3 % unifié.
  - Nouveaux paramètres : `franchise_chiffre_affaires` (0 puis 10 000 DT dès 2016), `minimum_zone_communale` (100 → 150 en 2014 → 200 en 2018 → 400 en 2023) et `minimum_hors_zone_communale` (50 → 75 → 100 → 200) — LF 2014 (loi 2013-54 art. 45), LF 2018 (loi 2017-66 art. 16), LF 2023 (décret-loi 2022-79 art. 55) ; `seuil_eligibilite_achat_revente` (100 000 DT) et `seuil_eligibilite_services` (50 000 puis 100 000 DT dès 2016).
  - **Datation sur la période du revenu** (CA de l'année N pour la LF « pour l'année N », déclaré en N+1) — principe d'annualité (art. 1 CIRPPIS), aucune clause transitoire contraire trouvée ; RÉSERVE documentée dans `index.yaml` : notes communes DGI partiellement inaccessibles (NC 27/2016, NC 15/2018 illisibles en ligne ; NC séries 2014/2023 non localisées). Les valeurs 2018-2022 (dont 2021 : minimums 200/100, 3 %, seuils 10 000/100 000) sont insensibles à cette réserve.
  - **Formule `impot_regime_forfaitaire_du` corrigée** (elle appliquait le taux placeholder au CA total) : `formula_2011_01_01` = max(taux x CA, minimum) — plancher 2011-2015, limite assumée : taux achat-revente pour tous ; `formula_2016_01_01` = minimum (selon zone) + taux x fraction du CA excédant la franchise. Nouvel input `etablissement_zone_communale` (FoyerFiscal, défaut False = minimum hors zone). Avant 2011 : plus de formule (0 par défaut, l'ancien forfait art. 44 § IV par tranches n'est pas modélisé).
  - Tests `tests/formulas/impot_revenu/regimes_speciaux.yaml` réécrits : CA 5 000 (2021, hors zone) → 100 DT (minimum seul) ; CA 50 000 (2021, zone communale) → 1 400 DT ; CA 30 000 (2012) → 600 DT ; cas mixte retenue libératoire inchangé.
  - Besoin repéré en portant l'analyse CEQ Tunisie (dépôt ceq-tunisie) sur le moteur (cf. issue #476).

## 0.173.0 - [#540](https://github.com/openfisca/openfisca-tunisia/pull/540)

* Évolution du système socio-fiscal.
* Périodes concernées : à partir du 01/01/2021 (médicaments au détail) ; classements plus anciens portés au bloc 2021 des listes (LF 1996, LF 2017, LF 2018).
* Zones impactées : `parameters/fiscalite_indirecte/tva/taux_nul/produits.yaml`, `parameters/fiscalite_indirecte/tva/taux_reduit/produits.yaml`, `parameters/fiscalite_indirecte/tva/taux_normal/produits.yaml`.
* Détails :
  - **Six classements TVA complétés ou corrigés au 1er janvier 2021**, tranchés au JORT (produits ENBCV absents des listes — donc au taux normal par défaut — ou mal classés) :
    - `medicaments` → **taux_nul** : loi de finances 2021, article 25 — exonération de la vente au détail des médicaments, effet au 1/1/2021 (JORT n° 95 du 24/12/2020, p. 3132). Complète `medicament_de_maladie_longue_duree`, `autres_medicaments`, analgésiques et antibiotiques déjà classés.
    - `pomme_de_terre_fraiche`, `piments_frais` → **taux_nul** : loi de finances pour 1996, article 46 — produits alimentaires exonérés au détail (JORT n° 103 du 31/12/1995, p. 2373).
    - `viande_de_caprin` → **taux_nul** : même base (LF 1996 art. 46), cohérent avec les viandes ovine et bovines déjà classées `taux_nul`.
    - `repas_dans_restaurant` → **taux_reduit** : LF 2017 art. 27 (tableau B n° 4, restauration classée — 6 %) puis LF 2018 art. 43 (7 %) (JORT n° 101 du 24/12/2016, p. 3833 ; n° 103 du 25/12/2017, p. 4281).
    - `sucre_roux` **migré de taux_normal vers taux_reduit** : LF 2017 art. 19 (tableau B n° 9bis) — « sucre non additionné d'aromatisants ou de colorants » à 7 % ; `sucre_vanille` et `sucre_glace` (aromatisés) restent au taux normal.
  - **Chiffrage sur l'ENBCV 2021** (dépense pondérée, TVA incluse `dep × r/(1+r)`) : médicaments 1 365 M DT de dépense → −218 M DT de TVA ; piments frais 321 M DT → −51 M DT ; viande de caprin 60 M DT → −9,5 M DT ; sucre roux 0,2 M DT (micro). Total : ≈ −279 M DT/an par rapport au classement par défaut.
  - Aucun doublon inter-listes au 2021-01-01 (un slug = une liste) ; comptages après modification : taux_nul 284, taux_reduit 111, taux_normal 370.
  - `uv.lock` resynchronisé avec `pyproject.toml` (le verrou committé était resté à 0.171.0 / ancienne borne ruff).

### 0.172.1 - [#539](https://github.com/openfisca/openfisca-tunisia/pull/539)

* Évolution du système socio-fiscal.
* Périodes concernées : à partir du 01/01/1990.
* Zones impactées : `variables/prelevements_obligatoires/impot_revenu/irpp`.
* Détails :
  - **L'âge limite du supplément « enfant étudiant non boursier » est lu dans le paramètre `impot_revenu.deductions.famille.age_sup`** (25 ans, article 40 § III du code) au lieu d'être codé en dur dans la formule de `nb_enf_sup` (issue #537).
  - **Tests de non-régression du supplément** dans `tests/formulas/impot_revenu/deduction_famille.yaml` : chef de famille avec un enfant étudiant non boursier en 2021 → déduction de 1 300 D (300 de chef + 1 000 de supplément substitué à la déduction de rang) ; enfant boursier → 400 D (déduction de rang seule) ; étudiant de 25 ans → 300 D (hors limite d'âge). Le supplément lui-même était déjà appliqué par `deduction_famille`, mais aucun test ne le couvrait. Découvert en portant l'analyse CEQ Tunisie (dépôt ceq-tunisie) sur le moteur.

## 0.172 - [#538](https://github.com/openfisca/openfisca-tunisia/pull/538)

* Évolution du système socio-fiscal.
* Périodes concernées : toutes.
* Zones impactées : `variables/prelevements_obligatoires/impot_revenu/deductions`, `variables/revenus/activite/non_salarie`, `variables/revenus/autres_revenus`, `variables/revenus/capital/foncier`, `variables/revenus/capital/valeurs_mobilieres_et_capitaux_mobiliers`, `variables/caracteristiques_socio_demographiques/logement`, `variables/mesures`.
* Détails :
  - **Les variables d'entrée de montants typées `int` passent en `float`** (issue #536) : 62 variables de revenus catégoriels (BIC, BNC, BEAP, fonciers, valeurs mobilières et capitaux mobiliers, revenus de source étrangère), de déductions (épargne, assurance-vie, dons, rentes…), ainsi que `loyer` et `prestations_sociales`. Tout montant décimal posé en entrée était **tronqué silencieusement** (15 000,75 D devenait 15 000 D), ce qui biaisait les calculs dès que les revenus provenaient de données d'enquête. Découvert en injectant les revenus de l'enquête ENBCV (analyse CEQ Tunisie, dépôt ceq-tunisie) dans le moteur.
  - Restent typées `int` les vraies variables entières : âges, statuts codés, code postal, rangs, compteurs d'enfants, décile de score Amen social.
  - Nouveau test de non-régression `tests/formulas/impot_revenu/montants_decimaux.yaml` (les décimales d'un résultat BIC, d'un résultat fiscal BNC, d'une prime d'assurance-vie et de recettes foncières sont conservées). Les 8 146 tests YAML passent.

## 0.171 - [#533](https://github.com/openfisca/openfisca-tunisia/pull/533)

* Évolution du système socio-fiscal.
* Périodes concernées : à partir du 24/05/1974.
* Zones impactées : `parameters/produits_subventionnes/prix_administres_1974_1991`.
* Détails :
  - **Nouveau nœud des prix administrés au public des produits de base publiés au JORT de 1974 à 1991** : pain, farines, semoule, pâtes alimentaires, couscous, sucre, huile, lait régénéré, café. Vingt-cinq paramètres, quatre-vingt-six valeurs datées, dont quatorze valeurs nulles, de l'arrêté du 24 mai 1974 sur le sucre à l'arrêté du 15 août 1991 sur le pain.
  - **Un paramètre par produit défini** : poids du pain (700, 600, 500 g ; 300 et 250 g), variété (farine PS et PS-7 ; pâtes et couscous avant et après la variété PS-10), conditionnement (vrac, paquet), unité de prix (quintal ou kilogramme), présentation du sucre (poudre, morceaux, brun), huile de mélange et huile de graines, lait régénéré (1982) et lait régénéré demi-écrémé (1989, 1991). Les raccords retenus (petit pain et baguette de 250 g ; huile mélangée et huile de mélange vrac ; sucre en poudre et sucre blanc en poudre) sont dits en notes.
  - Une valeur nulle marque une période où le prix n'est pas établi : pain de 1980 à 1983 (texte de 1980 non identifié), ou produit remplacé par un autre défini autrement.
  - Dates d'effet : date énoncée par le texte, même antérieure à la signature ou à la publication ; arrêtés du 17 février 1984, un jour franc après la publication du 28 février 1984 (1er mars 1984). Numéro et date du fascicule dans chaque référence.
  - Les séries sont closes au 1er janvier 1992 (valeur nulle) : la loi n° 91-64 entre alors en vigueur ; les produits de première nécessité restent à prix homologués, mais aucun prix au public n'est plus publié au JORT. La lacune 1992-2009 est dite en note, sans raccord aux paramètres 2010-2022 faute de texte publié entre les deux (le café n'a pas été recherché après 1980).
  - Non versés : prix sans date des rapports de la Banque centrale ; prix des farines et semoules des décrets n° 75-352 et 79-413, qui ne sont pas des prix au public ; redevances différentielles sur les stocks déclarés à la Caisse générale de compensation (arrêté du 20 février 1980), qui ne sont pas des taux en vigueur sur une période.
  - Les paramètres 2010-2022 du nœud `produits_subventionnes` ne changent pas. Aucun test ne change.

### 0.170.1 - [#515](https://github.com/openfisca/openfisca-tunisia/pull/515)

* Évolution du système socio-fiscal.
* Périodes concernées : à partir du 01/01/1974 ; seulement pour un conjoint survivant déclaré remarié.
* Zones impactées : `openfisca_tunisia_pension/variables/survivants.py` (`rsna_taux_reversion`).
* Détails :
  - **Le remariage du conjoint survivant agit désormais sur la pension de réversion du RSNA**, comme sur celle du RSA. `rsna_taux_reversion` lit les entrées existantes `conjoint_survivant_remarie` et `age_remariage_conjoint_survivant` ; jusqu'ici, un conjoint remarié gardait sa pension.
  - **Du 01/01/1974 au 22/09/1990**, le remariage supprime la pension, quel que soit l'âge : article 32 du décret n° 74-499 (JORT n° 30 de 1974, p. 917), en vigueur le 01/01/1974 par l'article 64 (p. 919). La formule du 01/01/1974 et celle du 19/02/1981 (majoration du décret n° 81-188) reçoivent cette condition ; la majoration suppose un conjoint admissible.
  - **Depuis le 23/09/1990**, le remariage ne suspend la pension que s'il intervient avant 55 ans (`retraite.rsna.survivants.age_remariage_suspensif`) : article 32 nouveau, décret n° 90-1455, article premier (JORT n° 60 du 21 septembre 1990, p. 1358), exécutoire un jour franc après la publication. Nouvelle formule datée du 23/09/1990 ; la majoration jusqu'à 75 % y est reprise sans changement, par une fonction commune aux deux formules.
  - Sans pension de conjoint, le plafond de l'article 38 ne réduit plus les pensions d'orphelins : un orphelin d'un conjoint remarié reçoit son taux entier.
  - Aucun résultat ne change pour un conjoint non remarié, valeur par défaut. Aucun test existant ne change. La documentation de `conjoint_survivant_remarie` décrit désormais les deux régimes.
  - Dix-neuf cas nouveaux dans `tests_pension/formulas/rsna/survivants.yaml` : non remarié, remarié avant 55 ans, à 55 ans exactement, après 55 ans, avec et sans orphelin, en décembre 1973, janvier 1974, février et mars 1981, septembre et octobre 1990, et 2024. Une période mensuelle se lit au premier du mois : la borne du 23/09/1990 s'éprouve entre septembre et octobre 1990.

## 0.170 - [#529](https://github.com/openfisca/openfisca-tunisia/pull/529)

* Correction de calcul (programme Amen social, transfert monétaire permanent).
* Périodes concernées : à partir du 25/05/2020 (ouverture du programme Amen social).
* Zones impactées : `openfisca_tunisia/variables/prestations/non_contributives/amen_social.py`.
* Détails :
  - **Le transfert monétaire permanent (TMP) est de nouveau calculable.** Trois défauts le rendaient inexécutable : (1) la variable d'entrée `amen_social_score_decile`, lue par `transfert_monetaire_permanent_eligibilite_score`, n'était déclarée nulle part (`VariableNotFoundError`) ; (2) `transfert_monetaire_permanent` lisait le paramètre `supplements.amen_social_enfants_a_charge`, inexistant (le paramètre réel est `supplements.enfant_a_charge`) (`ParameterNotFoundError`) ; (3) `transfert_monetaire_permanent_eligibilite_score` n'avait qu'une `formula_2022_06`, si bien qu'aucun ménage n'était éligible au TMP avant juin 2022 alors que le programme verse des transferts depuis 2020.
  - **Correctifs**, sans changement de barème : déclaration de `amen_social_score_decile` (décile 1 à 10 du score de ciblage de la circulaire n° 12 du 12 mai 2022 ; défaut 11 = ménage non classé, pour que la condition `<= decile` reste fausse hors ciblage) ; correction du nom de paramètre (`supplements.enfant_a_charge`) ; ajout d'une `formula_2020` à `transfert_monetaire_permanent_eligibilite_score` renvoyant `amen_social_eligible` (avant la circulaire de 2022, seuls les critères primaires du décret n° 2020-317 ouvrent le droit).
  - Nouveau test `tests/formulas/amen_social/transfert_monetaire_permanent.yaml` (montant par année et par composition, voies d'éligibilité primaire et par décile, exclusions).

## 0.169 - [#532](https://github.com/openfisca/openfisca-tunisia/pull/532)

* Évolution du système socio-fiscal.
* Périodes concernées : du 04/08/1970 au 03/04/2011.
* Zones impactées : `parameters/produits_subventionnes/cereales`.
* Détails :
  - **Prix des céréales par campagne prolongés vers le passé, des récoltes 1970 à 2009** : prix de base à la production du blé dur et du blé tendre, prix normaux de rétrocession du blé dur, du blé tendre et de l'orge, prix d'intervention de l'orge. Vingt-neuf décrets de campagne, du décret n° 70-261 (JORT n° 37 de 1970) au décret n° 2009-1853 (JORT n° 47 de 2009), avec numéro, date et pages du JORT dans les références.
  - **Nouveau paramètre `prix_base_production/orge`** (récoltes 1970 à 1991) : l'orge a un prix de base jusqu'à la récolte 1991 ; à partir de la récolte 1992, sa commercialisation est libre et le décret n° 93-1721 ne fixe plus qu'un prix d'intervention. Le prix de base s'arrête (`null`) et `prix_intervention_orge` commence le 06/09/1993.
  - **Nouveau nœud `prix_reduit_retrocession`** (blé dur, blé tendre) : prix réduits de rétrocession du blé aux minoteries, fixés par les décrets des récoltes 1974 à 1989 et par les décrets modificatifs n° 75-352, 77-339, 79-413, 83-1274, 84-150 et 84-785. La série s'arrête (`null`) le 04/07/1991 : depuis le décret n° 91-943, le prix réduit est fixé par arrêté, puis par décision ministérielle, non publiés au Journal officiel.
  - Dates d'effet : date énoncée par le texte quand il y en a une (31/05/1975, 01/11/1976, 03/05/1979, 28/12/1983) ; sinon un jour franc après la publication jusqu'en 1992 ; pour un numéro à plusieurs dates, la valeur est portée à la dernière date du numéro, retenue comme publication, sans calcul de jour franc (convention de la 0.167) ; cinq jours après le dépôt au gouvernorat de Tunis à partir de 1993.
  - Les campagnes régies par reconduction (récoltes 1979, 1993-1994, 1997-1999, 2001-2004 et 2006 ; décrets n° 80-140, 96-2549 art. 14, 2001-864 art. 14, 2005-1983 art. 4, 2007-1402 art. 15) ne portent pas de valeur nouvelle ; le texte de reconduction figure dans les références de la valeur maintenue.
  - Ruptures documentées en notes : composition du prix normal (récolte 1992 ; prime exceptionnelle de prompte livraison comprise à partir de la récolte 2008), orge (1992), payeur de l'écart (1988-1991). La note « série incomplète » passe de 2011 à 1970. Aucune variable ne lit ces paramètres.

## 0.167 - [#531](https://github.com/openfisca/openfisca-tunisia/pull/531)

* Évolution du système socio-fiscal.
* Périodes concernées : à partir du 06/07/1971.
* Zones impactées : `parameters/produits_subventionnes/caisse_generale_compensation/taxes_affectees`.
* Détails :
  - **Taxe sur les agrumes et fruits exportés** au profit de la Caisse générale de compensation : 2 millimes par kilogramme net (loi n° 71-30 du 2 juillet 1971, article 5, JORT n° 29 des 2-6 juillet 1971, p. 848). Valeur portée au 06/07/1971, dernière date du numéro : la loi n'énonce pas de date d'effet et le jour de parution du numéro double n'est pas établi.
  - **Taxes de péréquation de raffinage** sur le supercarburant, l'essence normale et le gas-oil : 0,350 dinar par hectolitre, versées au sous-compte de péréquation de raffinage de la Caisse (décret n° 72-400 du 16 décembre 1972, articles 1er à 3, JORT n° 51 des 19-22 décembre 1972, p. 1827), à compter du 01/07/1972, date d'effet énoncée à l'article 8.
  - Évolution postérieure de ces taxes non établie (`metadata.notes`). Aucune variable ne lit ces paramètres.

## 0.166 - [#530](https://github.com/openfisca/openfisca-tunisia/pull/530)

* Évolution du système socio-fiscal.
* Périodes concernées : à partir du 04/04/2011.
* Zones impactées : `parameters/produits_subventionnes/cereales`.
* Détails :
  - **Nouveaux paramètres : prix des céréales fixés pour chaque campagne** par le texte de campagne de l'Office des céréales — prix de base à la production du blé dur et du blé tendre, prix d'intervention de l'orge, prix normaux de rétrocession du blé dur, du blé tendre et de l'orge, en dinars par quintal. Quinze textes, des récoltes 2010 à 2026 : décrets n° 2011-325 à 2025-344, puis arrêté conjoint du 24 juillet 2026 (JORT n° 75, p. 1440-1442). Chaque valeur prend effet à l'entrée en vigueur du texte (cinq jours après le dépôt au gouvernorat de Tunis jusqu'en 2019, lendemain de la publication électronique depuis 2020), avec numéro, date et pages du JORT dans les références.
  - Les décrets n° 2022-580 (récolte 2021) et 2022-650 (récolte 2018), entrés en vigueur avec ou après celui de la récolte 2022, ne sont pas portés en valeur : ils auraient ramené la série à des prix antérieurs. Ils figurent dans les références au 13/07/2022.
  - Série incomplète : états antérieurs à 2011 non versés. Aucune variable ne lit encore ces paramètres.

## 0.165 - [#528](https://github.com/openfisca/openfisca-tunisia/pull/528)

* Amélioration technique (chargement du paquet des pensions).
* Zones impactées : `openfisca_tunisia_pension/scripts_ast/script_ast.py`.
* Détails :
  - **Le paquet des pensions s'importe désormais sur un système de fichiers en lecture seule.** À l'import, `script_ast` régénère les variables `rsna_*`, `rsa_*`, `cnrps_*` dans `openfisca_tunisia_pension/variables/` à partir des régimes. Quand le dossier d'installation n'est pas inscriptible (déploiements : shinyapps.io, environnements serverless, store Nix…), l'écriture échouait avec `PermissionError` et cassait l'import. Désormais : si le contenu généré est déjà à jour, aucune réécriture ; et si l'écriture échoue (lecture seule), un avertissement est émis et les variables **déjà livrées** dans le paquet sont utilisées. Aucun changement de comportement de calcul.

## 0.164 - [#527](https://github.com/openfisca/openfisca-tunisia/pull/527)

* Évolution du système socio-fiscal.
* Périodes concernées : à partir du 01/01/1974 (ouverture du droit à pension RSNA et RSA).
* Zones impactées : `openfisca_tunisia_pension/variables/rsna.py`, `openfisca_tunisia_pension/regimes/rsna.py`, `openfisca_tunisia_pension/variables/rsa.py`, `openfisca_tunisia_pension/regimes/rsa.py`.
* Détails :
  - **Le stage requis ouvre le droit à pension dès qu'il est atteint** (condition `>=`), et non strictement dépassé (`>`), pour les régimes RSNA et RSA. Décret n° 74-499, article 15 : le droit suppose de « justifier d'un stage de 120 mois » — les 120 mois (40 trimestres) exacts ouvrent donc le droit. Avant ce correctif, une carrière de 10 ans pile (120 mois) ne donnait aucune pension (éligibilité fausse) ; elle en donne désormais une (RSNA : taux de 40 % au terme du stage). Le régime CNRPS utilisait déjà `>=` (minimum de 15 ans, inchangé).
  - Nouveau test de non-régression `tests_pension/formulas/rsna/eligible.yaml` (120 mois pile éligible ; 9 ans ou âge < 60 non éligible). Dossier confirmant la règle : `precis/fr/retraites/_secteur_prive.qmd` (décret 74-499, art. 15).

## 0.163 - [#525](https://github.com/openfisca/openfisca-tunisia/pull/525)

* Évolution du système socio-fiscal.
* Périodes concernées : à partir du 01/04/1973 ; valeur non sourcée retirée du 01/02/1959 au 31/03/1973.
* Zones impactées : `parameters/prelevements_sociaux/cotisations_sociales/secteur_public/salarie_cnrps/cotisations_employeur/maladie`, `.../cotisations_salarie/maladie`.
* Détails :
  - **La contribution employeur de prévoyance sociale des agents CNRPS en activité commence au 1er avril 1973, à 1 %**, et non en 1959. Le décret n° 73-91 (JORT n° 10, p. 356, lu à l'image), article 16 : « La contribution de l'Etat aux régimes obligatoires des prestations en nature et de Prévoyance Sociale est fixée à 1 % » ; article 18 : effet au 1er avril 1973. La date de 1959 que portait le fichier était sans appui textuel (part employeur nulle de 1959 à mars 1973).
  - **Références précisées** pour les deux parts (salarié et employeur) : socle du décret n° 73-91 (article 14 pour le salarié, article 16 pour l'employeur) et montée en charge du régime de base d'assurance maladie par l'article 4 du décret n° 2007-1406 — total 3 % en 2007 (1 % salarié, 2 % employeur), 4,88 % en 2008 (1,88 % / 3 %), 6,75 % en 2009 (2,75 % / 4 %). La table représente le **régime obligatoire** (article 4) ; le **régime facultatif** d'assurance maladie de l'article 5 n'est pas modélisé.
  - **Taux inchangés** à partir de 2007 : seule la date de départ de la part employeur et les références changent. Nouveau test `tests/formulas/cotisations/cnrps_maladie_salaries_2007_1406.yaml`. Dossier : `docs/notes/cnrps-prevoyance-73-91.md`.

## 0.162 - [#524](https://github.com/openfisca/openfisca-tunisia/pull/524)

* Évolution du système socio-fiscal.
* Périodes concernées : à partir du 01/04/1973.
* Zones impactées : `parameters/prelevements_sociaux/cotisations_sociales/secteur_public/pensionne_cnrps/prevoyance_sociale`.
* Détails :
  - **La prévoyance sociale sur pension des titulaires de la CNRPS commence au 1er avril 1973, à 2 %**, et non en 2007. Le décret n° 73-91 du 12 mars 1973 (JORT n° 10, p. 356, lu à l'image), article 15, dernier alinéa : « La cotisation due par le retraité et la veuve de retraité titulaire d'une pension directe ou de reversion est fixée à 2 % de leur pension en principal » ; l'article 18 fait prendre effet le décret au 1er avril 1973.
  - La rampe de 1 % à 4 % de 2007 à 2010 que portait déjà ce fichier est le régime de base d'assurance maladie des titulaires de pension (décret n° 2007-1406, articles 12 et 13, JORT n° 49 du 19 juin 2007, p. 2162), qui succède à cette prévoyance. La référence et la note de 2007 sont complétées ; la note périmée invoquant une date de 1959 « sans appui textuel » est corrigée.
  - Aucun texte modifiant le taux de 2 % entre 1973 et 2007 n'a été identifié. L'articulation entre la prévoyance de 2 % et le régime de base d'assurance maladie (succession ou cumul) reste à confirmer (cf. corps de PR). Dossier : `docs/notes/cnrps-prevoyance-73-91.md`.

## 0.161 - [#523](https://github.com/openfisca/openfisca-tunisia/pull/523)

* Évolution du système socio-fiscal.
* Périodes concernées : à partir du 01/01/1995 (forfaits et modulation) ; refontes au 01/04/1999 et au 01/07/2000 ; variable nouvelle.
* Zones impactées : `parameters/prelevements_sociaux/atmp_forfaits/` (nouveau), `parameters/prelevements_sociaux/atmp_modulation/` (nouveau), `variables/prelevements_obligatoires/cotisations_forfaitaires_accidents_travail.py` (nouveau).
* Détails :
  - **Verse les salaires forfaitaires d'accidents du travail et de maladies professionnelles** des articles 4 à 7 du décret n° 95-538 du 1er avril 1995 (JORT n° 30 du 14 avril 1995, édition arabe pp. 691-692, qui fait foi, lue à l'image) : forfait du secteur agricole non régi par la loi n° 89-73 et des pêcheurs payés à la part (article 4 : taux de 1 %, coefficient 1,5, tableau des journées par type de culture ou d'activité, base des réparations SMAG × 300 jours × coefficient 1, 1,5 ou 2) ; chauffeurs de louage et de taxis et « masseurs » des bains maures (article 5 : SMIG 48 heures × 2 400 heures × 1,5) ; employés de maison (article 6 : 0,53 %, 0,75 % et 1 % du SMAG × 300 jours, coefficient 1,5 pour les conducteurs) ; travailleurs temporaires auprès des particuliers (article 7 : SMIG × 200 heures par mois × coefficient 1 ou 2).
  - **Refonte du forfait agricole au 1er avril 1999** par le décret n° 99-1010 (JORT n° 40 du 18 mai 1999, p. 734) : le taux passe de 1 % à 0,80 %, le tableau des journées reçoit l'horticulture de plein champ (70) et la cuniculture (36 jours pour 1 000 lapins), et la ligne des bovins est étendue aux équins et aux camélidés ; les autres valeurs sont reprises à l'identique.
  - **Forfait du transport public au 1er juillet 2000** par le décret n° 2000-1439 (JORT n° 52 du 30 juin 2000, p. 1541) : pour le taxi, le louage et le transport rural, l'assiette devient le SMIG 48 heures × 2 400 heures **sans coefficient**, valable aussi pour les régimes de sécurité sociale ; les « masseurs » des bains maures, hors de son champ, restent régis par l'article 5 (coefficient 1,5).
  - **Modulation de la cotisation** (articles 10 à 27 du décret n° 95-538) : cotisation supplémentaire de 50 % des cotisations principales (article 17), portée à 100 % au plus (articles 17 et 18), réduction plafonnée à 25 % (article 24).
  - **Nouvelle variable** `cotisation_accident_travail_forfaitaire_employe_maison` : seul forfait entièrement déterminé par le droit (taux propres à l'article 6 et assiette fixe), calculé à partir du SMAG journalier. Les autres forfaits sont versés en paramètres ; l'arborescence de leurs variables (option pour les salaires effectifs, surfaces par culture, nombre de têtes, qualification, taux de branche, intégration annuel/mensuel) reste à arbitrer (issue #471).
  - Dossier de lecture : `docs/notes/atmp-forfaits-95-538.md`.

## 0.160 - [#522](https://github.com/openfisca/openfisca-tunisia/pull/522)

* Amélioration technique.
* Périodes concernées : aucune.
* Zones impactées : `parameters/prestations/non_contributives/pnafn/allocation.yaml`.
* Détails :
  - Documentation du PNAFN enrichie : le cadre du programme (recensement, registre de la pauvreté, éligibilité) est posé par des circulaires administratives **non publiées au Journal officiel**, aujourd'hui archivées dans la base législative `tunisia-legislative-references` — circulaire du Premier ministre n° 18 du 4 juin 1986, n° 22 de 1993 (registre national de la pauvreté), n° 5 de 1998 (gestion déconcentrée), n° 11 de 2009, et circulaire conjointe du 27 mai 2011 fixant le seuil d'éligibilité à 585 dinars de revenu annuel moyen ajusté.
  - Aucune ne fixe le montant mensuel de l'allocation : les onze paliers, leurs dates, la référence du palier de 180 dinars et la conclusion de la série sont **inchangés**.

## 0.159 - [#521](https://github.com/openfisca/openfisca-tunisia/pull/521)

* Amélioration technique.
* Périodes concernées : aucune.
* Zones impactées : `pyproject.toml`, `uv.lock`.
* Détails :
  - **openfisca-core** : borne relevée à `>=44, <46` (PR #464 de dependabot) ; le verrou passe de 44.7.1 à 45.0.5. Les 7 756 tests Python et les 8 094 tests YAML passent avec la version 45.0.5.
  - **Dépendances du verrou** : werkzeug 3.1.8 -> 3.1.9 (#481), urllib3 2.7.0 -> 2.8.0 (#467), tornado 6.5.8 -> 6.5.9 (#466). Ces trois mises à jour et la précédente remplacent les PR de dependabot, dont le contrôle de version et de CHANGELOG échouait.
  - **ruff non relevé** : la PR #463 (`<0.17`) n'est pas reprise. Avec ruff 0.16.10, `ruff check .` signale 211 erreurs sur le code actuel (102 corrigeables automatiquement) ; la borne reste `<0.9`.

## 0.158 - [#520](https://github.com/openfisca/openfisca-tunisia/pull/520)

* Amélioration technique.
* Périodes concernées : à partir du 01/01/2010 ; paramètre complété.
* Zones impactées : `parameters/produits_subventionnes/` (semoule, gros pain, baguette, pâtes, couscous, sucre, laits, huile).
* Détails :
  - **Sources de `semoule`** : le tableau « Évolution des prix de vente au public des produits subventionnés, 2010-2022 » du ministère du Commerce (commerce.gov.tn/storage/donwloads/fr2.pdf) donne les quatre valeurs du paramètre (0,48 ; 0,45 ; 0,64 ; 0,79 D/kg). Valeurs inchangées, avec références, étiquettes, documentation, dates ordonnées (comme le proposait la PR #212, qui est remplacée).
  - **Autres produits subventionnés** (gros pain, baguette, pâtes, couscous, sucre, lait demi-écrémé en bouteille et UHT, huile) : même tableau en référence, étiquettes courtes, dates ordonnées. Valeurs inchangées sauf une date : les laits passent à 1,300 et 1,350 D/l en **2022** (tableau du ministère), non en 2025 comme dans les fichiers ; ils valent donc 1,300 et 1,350 en 2022-2024 au lieu de 1,200 et 1,250. La farine n'est pas dans le tableau (valeur 0 en 2025, « Indisponible ») : non touchée.
  - **Texte officiel** : l'arrêté du ministre de l'économie nationale du 15 août 1991 (JORT n° 61, p. 1546) est le dernier arrêté de prix de la semoule publié au JORT (205 millimes au détail en vrac). Il est cité, non porté comme valeur : les prix de 1991 à 2010 n'ont pas été retrouvés. Aucun texte publié ne fixe les prix de 2010 à 2022.
  - **Écarts de presse signalés** : un communiqué du ministère reproduit le 3 janvier 2018 donne encore 450 millimes ; un article du 11 décembre 2020 donne 790 millimes pour la semoule emballée. Le tableau du ministère est retenu.

## 0.157 - [#518](https://github.com/openfisca/openfisca-tunisia/pull/518)

* Évolution du système socio-fiscal.
* Périodes concernées : à partir du 22/11/1996 ; variables nouvelles.
* Zones impactées : `variables/prestations/contributives/indemnites_familiales_secteur_public.py` (nouveau).
* Détails :
  - **Code les quatre-vingt-un cas d'octroi de l'indemnité familiale et de l'indemnité pour salaire unique du secteur public** : annexe 2 de la circulaire du Premier ministre n° 42 du 25 octobre 1996 (JORT n° 89 du 5 novembre 1996 ; annexes au JORT n° 94 du 22 novembre 1996, p. 2353-2362), qui applique le décret du 22 novembre 1918 (indemnité familiale) et le décret du 24 février 1944 (indemnité pour salaire unique).
  - **Un seul moteur pour les deux secteurs** : `pf_allocataire` (père, mère, tuteur, mère pour le montant antérieur au second mariage, père la mère pouvant réclamer la différence, non servie, non désigné) et `pf_payeur` (employeur du père, CNSS, caisse de retraite, non précisé) ; `pf_salaire_unique_servi` dit si l'indemnité pour salaire unique est servie au même allocataire, par le même organisme (vérifié sur les 81 cas). Secteur public : la table de la circulaire.
  - **Secteur privé : qui perçoit** (loi n° 60-30, articles 53, 55, 64 et 65 ; loi n° 96-65 ; loi n° 80-36, article 65 bis), formules datées au 1er avril 1961 et au 4 août 1996. Du 1er avril 1961 au 3 août 1996, article 55, alinéa 3 : quand le père et la mère d'un couple non séparé ouvrent tous deux droit, seule l'allocation du père est servie, la mère pouvant réclamer la différence (nouvelle valeur `pere_mere_pouvant_reclamer_difference`). Avant comme après 1996, quand les parents sont séparés (situations IV à VI) et qu'un seul ouvre droit, l'allocation est versée à la personne qui a la garde (article 64). Dans un couple non séparé dont un seul parent ouvre droit, ce parent est l'allocataire (article 53, 1°), avant comme après 1996. Le payeur est la caisse (article 65). La garde est une entrée (`pf_garde_enfant`, ou la situation `divorce_garde_pere` / `divorce_garde_mere`) ; dans un couple non séparé elle n'est pas supposée.
  - **Non codé, `non_designe`** : depuis le 4 août 1996, couple non séparé dont le père et la mère ouvrent droit (la loi ne dit pas ce que « garde » veut dire, et les montants par personne ne sont pas rattachables au père et à la mère) ; parents séparés ouvrant droit tous deux (articulation des articles 55 et 64 avant 1996, « l'allocation la plus élevée » depuis) ; tutelle (tuteur officieux salarié, article 53 3°) ; décès d'un parent (articles 56 à 59). Payeur : le dernier employeur (article 60) et le paiement direct par les employeurs (article 48, 2°) ne sont pas codés, le modèle n'ayant pas de variable d'affiliation de l'employeur.
  - **Majoration pour salaire unique du secteur privé** : nouvelle variable `pf_majoration_salaire_unique_allocataire`, versée à la personne qui a la garde depuis le 1er mai 1980 (article 65 bis), `non_designe` si la garde n'est pas établie. Le maintien aux titulaires de pensions (décret n° 81-731, 1er mai 1981) n'est pas codé : aucune entrée ne distingue les pensions du régime des salariés. Les formules de montant (`af_mensuelle`, `majoration_salaire_unique`) sont inchangées.
  - **Variables d'entrée de l'enfant** (`Individu`, mensuelles) : `pf_situation_parents`, `pf_filiation`, `pf_statut_pere`, `pf_statut_mere`, `pf_statut_tuteur`, `pf_garde_enfant`. Les parents pouvant ne plus appartenir au ménage de l'enfant (divorce, décès, tutelle), leur position se saisit sur l'enfant. Calculée : `pf_cas_circulaire_42` (code 1 à 81, 0 hors annexe).
  - **Cas 34, 42 et 43**, ambigus dans la traduction française, lus dans l'édition arabe (JORT n° 89, p. 2540 et 2542) : au cas 42 le père n'a pas la pension de réversion (salaire unique servi au père), au cas 43 il l'a (non servi) ; la position de la mère décédée est indifférente. Au cas 34 l'indemnité est servie par la caisse de retraite sans bénéficiaire nommé : le modèle retient la mère (déduit).
  - **Hors périmètre** : les montants (décret n° 96-1906, circulaire) et les conditions d'enfant (âge, rang, handicap) ; les formules de montant du secteur privé (`salaire_unique`, `majoration_salaire_unique`, `af_mensuelle`) sont inchangées. La docstring d'`_af_mensuelle` dit que la formule retient l'allocation la plus élevée dans les deux périodes, alors que le texte de 1961 sert celle du père : écart signalé, non corrigé.
  - Tests : `tests/formulas/prestations/contributives/indemnites_familiales_secteur_public.yaml` (un test par code, plus les cas du secteur privé nommés par article et par période) et `tests/test_indemnites_familiales_public.py` (couverture des 81 codes, salaire unique servi à l'allocataire).

## 0.156 - [#516](https://github.com/openfisca/openfisca-tunisia/pull/516)

* Évolution du système socio-fiscal.
* Périodes concernées : à partir du 02/01/1987 ; paramètres nouveaux.
* Zones impactées : `parameters/fiscalite_indirecte/droits_douane` (nouveau nœud), `fiscalite_indirecte/index.yaml`.
* Détails :
  - **Verse la redevance de prestations douanières**, de l'article 51 de la loi n° 87-83 (loi de finances pour 1988) et de ses modifications de 1994, 1998, 1999, 2013, 2014 et 2024 : taux sur le montant des droits et taxes liquidés à l'importation (1,5 % au 02/01/1988, 2 % au 01/01/1994, 3 % au 01/01/1998), minimum par article de déclaration à l'importation (1, 5, 10, 20 dinars) et à l'exportation (1 dinar), taux à l'exportation (1,5 % de la valeur en douane), redevance de 100 dinars par déclaration de transit terrestre (01/01/2014).
  - **Verse le minimum de perception en tarif minimum ad valorem** (10 % au 02/01/1987, 15 % au 02/01/1988) et le taux des biens d'équipement (15 % puis 22 %). Pour ces derniers, le texte de 1987 fixe un plafond et celui de 1988 un « minimum de perception » : la note de la feuille le dit, le sens est à établir avant tout calcul.
  - **Verse la taxe de contrôle par scanner** de l'article 42 de la loi de finances pour 2018 : 100 dinars par conteneur de 20 pieds au plus, 200 dinars pour les autres unités de charge, au 01/01/2018.
  - **Dates.** Les lois de finances de 1987 et de 1988 n'ont pas de clause générale d'application : exécutoires un jour franc après la publication du 31 décembre, soit le 02/01. Depuis 1994, la date d'application de la loi de finances est le 1er janvier.
  - **Correction de lecture.** Dès 1988, l'article 51 assoit la redevance à l'importation sur le montant des droits et taxes liquidés (à 1,5 %), la valeur en douane ne valant que pour les exportations d'une liste de produits. La feuille `importation/taux_sur_droits_et_taxes` suit le fascicule lu à l'image.
  - **Pas de calcul.** Aucune variable ne calcule les droits de douane : le nœud ne porte que les paramètres. Les taux par position du tarif, les tables de correspondance de 1987, 1988 et 1994, les bandes de 2004 à 2022 et le calendrier de l'accord d'association avec l'Union européenne restent au relevé du chapitre « Les droits de douane » du précis.
  - Le test `tests/test_droits_douane.py` éprouve, feuille par feuille, la valeur la veille et le jour de chaque date, le début de série, la référence (article, fascicule, page, lien), les notes, les unités et la forme du sous-arbre.

## 0.154 - [#514](https://github.com/openfisca/openfisca-tunisia/pull/514)

* Évolution du système socio-fiscal.
* Périodes concernées : à partir du 23/09/1990 ; paramètre nouveau.
* Zones impactées : `parameters/retraite/rsna/survivants/age_remariage_suspensif` (nouvelle feuille), `rsna/survivants/index.yaml`.
* Détails :
  - **Verse l'âge avant lequel le remariage suspend la pension du conjoint survivant du RSNA**, 55 ans, au 23/09/1990 : article 32 nouveau du décret n° 74-499, rédaction du décret n° 90-1455, article premier (JORT n° 60 du 21 septembre 1990, p. 1358, lu à l'image). Paramètre seulement : aucune formule ne le lit.
  - **Date.** Le décret ne porte pas de date d'effet ; il devient exécutoire un jour franc après la publication, le 23/09/1990.
  - **Avant 1990, pas d'âge.** L'article 32 d'origine (JORT n° 30 de 1974, p. 917, effet au 01/01/1974 par l'article 64) supprime la pension de réversion au premier jour du trimestre civil suivant le remariage, quel que soit l'âge : aucune valeur n'est versée pour cette période, qui est décrite dans la documentation, comme pour les feuilles voisines du RSA, du RACI et du régime complémentaire.
  - **Corrige la documentation du nœud `rsna/survivants`**, qui résumait le décret n° 90-1455 par le seul rétablissement de la pension au décès du nouveau conjoint et omettait la suspension avant 55 ans ; le rétablissement revalorisé et l'interdiction du cumul de pensions de conjoint survivant au titre de mariages successifs y sont décrits.
  - Le test `tests_pension/formulas/test_rsna_remariage.py` éprouve la valeur le jour même, l'absence de valeur la veille, la référence et l'unité. Il est écrit en Python, parce qu'un test YAML ne porte que sur des variables.

## 0.153 - [#513](https://github.com/openfisca/openfisca-tunisia/pull/513)

* Évolution du système socio-fiscal.
* Périodes concernées : à partir du 10/06/2020 ; paramètre nouveau.
* Zones impactées : `parameters/retraite/differentiel_petites_pensions` (nouveau nœud).
* Détails :
  - **Verse le seuil du différentiel complémentaire des petites pensions** du décret-loi n° 2020-30, article premier : 180 dinars de pension mensuelle nette, au 10/06/2020. Les titulaires de pensions de la CNSS et de la CNRPS (loi n° 85-12) dont le montant mensuel net, pension temporaire d'orphelin comprise, est au plus de 180 dinars reçoivent l'écart avec ce montant, à la charge du budget de l'État. Paramètre seulement : aucune formule ne le lit.
  - **Texte et date.** JORT n° 54 du 10 juin 2020, édition arabe, p. 1408 (article premier) ; l'article 17 (p. 1413) fait entrer le décret-loi en vigueur à la date de sa publication, le 10/06/2020. L'édition française n'est pas sur pist.tn.
  - Le décret-loi ne fixe pas de terme, et aucun texte prolongeant, relevant ou abrogeant le seuil n'est établi : la documentation du nœud le dit.
  - Le test `tests_pension/formulas/test_differentiel_petites_pensions.py` éprouve la valeur le jour même, l'absence de valeur la veille, la référence et l'unité. Il est écrit en Python, parce qu'un test YAML ne porte que sur des variables.

## 0.152 - [#512](https://github.com/openfisca/openfisca-tunisia/pull/512)

* Évolution du système socio-fiscal.
* Périodes concernées : à partir du 07/10/1973 ; paramètres nouveaux.
* Zones impactées : `parameters/retraite/cnrps/age_legal/civil` (deux feuilles nouvelles).
* Détails :
  - **Verse la limite d'âge des membres du Tribunal administratif et de la Cour des comptes**, 65 ans, par dérogation au décret n° 59-78 qui fixe 60 ans : `magistrats_tribunal_administratif` et `magistrats_cour_des_comptes`. Paramètres seulement : aucune formule ne les lit.
  - **Textes et dates.** Décret n° 73-459 du 3 octobre 1973, article premier (JORT n° 37, fascicule des 2 et 5 octobre 1973, p. 1532) : premier président, présidents de chambre, commissaire d'État et conseillers du Tribunal administratif, au 07/10/1973. Décret n° 74-820 du 28 août 1974, article premier (JORT n° 55, fascicule du 30 août au 3 septembre 1974, p. 1919) : premier président, présidents de chambre, commissaire du gouvernement et conseillers de la Cour des comptes, au 01/09/1974. Aucun ne fixe de date d'effet : jour franc après la publication (le 5 octobre 1973, le décret étant du 3 ; le 30 août 1974, premier jour du fascicule).
  - Pas de note de série incomplète : avant ces dates s'applique la limite commune du cadre civil, et non un état antérieur de ces paramètres. La survie de ces limites après les lois n° 85-12 et 2019-37 n'est pas établie ; la documentation de chaque feuille le dit.
  - La loi organique n° 2016-34 (article 53) ne fixe ni âge ni durée de retraite anticipée : rien n'est versé à son titre.
  - Le test `tests_pension/formulas/test_limite_age_magistrats.py` éprouve la valeur le jour même, l'absence de valeur la veille, la référence, l'unité et l'ordre du nœud. Il est écrit en Python, parce qu'un test YAML ne porte que sur des variables.

## 0.151 - [#511](https://github.com/openfisca/openfisca-tunisia/pull/511)

* Évolution du système socio-fiscal.
* Périodes concernées : à partir du 17/03/1985 ; paramètres nouveaux.
* Zones impactées : `parameters/prelevements_sociaux/cotisations_sociales/secteur_public/regimes_speciaux/deputes` (nouveau nœud), `regimes_speciaux/index.yaml`.
* Détails :
  - **Verse la retenue pour pension des députés et la contribution de l'État** de l'article 5 de la loi n° 85-16, assises sur les indemnités parlementaires permanentes : deux feuilles, `retenue` et `contribution_etat`. Paramètres seulement : aucune formule ne les lit.
  - **Textes et dates.** Loi n° 85-16 (JORT n° 21 du 15 mars 1985, p. 376), sans clause d'effet, exécutoire un jour franc après sa publication, le 17/03/1985 : 10 % et 15 %. Loi n° 94-71 (p. 1086) : retenue 11 % au 01/07/1994, contribution 16,2 % au 01/07/1995. Loi de finances pour 2002, article 85 (p. 4260) : retenue 11,5, 11,75 et 12 % aux 1ers juillet 2002 à 2004 ; contribution 16,7, 16,95, 17,2, 17,45 et 17,7 % aux 1ers juillet 2002 à 2006. Loi n° 2007-43, article premier (p. 2198) : contribution 18,3, 18,9 et 19,5 % aux 1ers janvier 2007 à 2009 ; retenue 12,4, 12,8 et 13,2 % aux 1ers juillet 2007 à 2009. Loi de finances pour 2026, articles 102 et 103 (édition arabe, p. 4257) : retenue 13,25 % et contribution 20,5 % au 13/03/2023, date énoncée par l'article 103. Toutes les dates postérieures à 1985 sont énoncées par les textes ; les taux intermédiaires sont le cumul des relèvements.
  - **Écarts avec le nœud `gouvernement_deputes_gouverneurs`**, qui n'est pas chargé (fichiers sans extension, #473) et qui n'est pas modifié ici : la série des députés commence au 17/03/1985, non au 01/04/1985 ; les trois paliers employeur de la loi n° 2007-43 sont au 1er janvier (2007, 2008, 2009), non au 1er juillet, et le palier de 2007 y manquait ; elle ne porte ni le point du décret-loi n° 2011-48, qui ne nomme pas la loi n° 85-16, ni les relèvements de la loi n° 2019-37 ; elle porte l'état de 2023.
  - **Série incomplète** : états antérieurs à 1985 non versés (décret-loi n° 74-22 du 2 novembre 1974 et loi n° 77-57 du 3 août 1977, abrogés par l'article 14 de la loi n° 85-16).
  - Le test `tests/test_regime_retraite_deputes.py` couvre les deux feuilles : valeur la veille et le jour de chaque date, références, unité, note de série incomplète. Il est écrit en Python, parce qu'un test YAML ne porte que sur des variables.
## 0.150 - [#510](https://github.com/openfisca/openfisca-tunisia/pull/510)

* Évolution du système socio-fiscal.
* Périodes concernées : à partir du 17/05/1993 ; paramètres nouveaux.
* Zones impactées : `parameters/fiscalite_indirecte/droits_enregistrement` (nœuds `droit_fixe`, `minimum_perception`, `fonds_commerce`, `marches`), `parameters/fiscalite_indirecte/droit_timbre` et `parameters/fiscalite_indirecte/taxe_unique_assurances` (nouveaux), `units.yaml`.
* Détails :
  - **Droit de timbre, droits d'enregistrement hors mutations et taxe unique sur les assurances** : 26 feuilles dans 12 nœuds. Paramètres seulement : rien ne les lit.
  - **Enregistrement** : droit fixe par page (10 dinars au code de 1993, 15 au 01/01/2005, 20 au 25/05/2012, 25 au 01/01/2018, 30 au 01/01/2022) et droit des actes sans tarif (5 → 10 dinars au 01/01/2002, puis aligné) ; minimum de perception des actes et mutations (5, 10, 15, 20 dinars, puis 40, minimum unique, au 01/01/2017) et des jugements par juridiction (5/10/20 dinars en 1993 jusqu'à 20/40/75 au 25/05/2012) ; fonds de commerce, cession 2,5 % et location 1 % ; marchés et concessions, 2,7 % en 1993, droit fixe par page du 01/01/1994 au 31/12/2012 (10, 15, puis 20 dinars), plafonné à 2 % de leur valeur à partir de 2005, 0,5 % depuis le 01/01/2013.
  - **Timbre** : factures (0,200 dinar au 01/01/2004 jusqu'à 1 dinar au 01/01/2023) et factures des grandes surfaces de 50 à 100 dinars et de plus de 100 dinars (1,500 et 2 dinars au 01/01/2026) ; téléphonie, par carte (2006-2012), par tranche de 5 dinars (2007-2017), par dinar (0,080 au 25/05/2012, 0,100 au 27/08/2014, 0,140 au 01/01/2018), supplément de 0,100 dinar par recharge de 5 dinars ou plus au 01/01/2026 ; passeport (21 dinars en 1993 jusqu'à 80 au 01/01/2013) et passeport des étudiants (7 → 25 dinars).
  - **Taxe unique sur les assurances** : 5 % et 10 % au 01/01/1997, 6 % et 12 % au 01/01/2018.
  - **Dates.** Code des droits d'enregistrement et de timbre applicable à compter de la promulgation de la loi n° 93-53, le 17/05/1993 (article 2). Lois de finances : 1er janvier, par leur article d'application. Loi de finances complémentaire pour 2012 : déposée le 19/05/2012, sans clause d'effet ; date retenue, le 25/05/2012, celle des notes communes n° 14/2012, 16/2012 et 25/2012, déjà employée par l'arbre pour d'autres articles de cette loi. Loi de finances complémentaire pour 2014 : déposée le 22/08/2014, exécutoire le 27/08/2014 (loi n° 93-64, article 2).
  - **Séries incomplètes** : états antérieurs à 1993 (droit fixe, minimum de perception, fonds de commerce, taux des marchés, passeport) et à 1997 (taxe unique sur les assurances, qui existe depuis au moins le décret n° 69-114) non versés.
  - **Unités nouvelles** : `currency/page` et `currency/tranche`.
  - Le test `tests/test_droit_timbre_enregistrement.py` couvre les 26 feuilles : valeur la veille et le jour de chaque date, référence, unité, note des séries incomplètes, forme des sous-arbres. Il est écrit en Python, parce qu'un test YAML ne porte que sur des variables.
## 0.149 - [#509](https://github.com/openfisca/openfisca-tunisia/pull/509)

* Évolution du système socio-fiscal. **Rupture d'interface** : une variable d'entrée et une feuille sont supprimées.
* Périodes concernées : à partir du 01/01/1990.
* Zones impactées : `variables/prelevements_obligatoires/impot_revenu/irpp`, `parameters/impot_revenu/regimes_speciaux` (feuille `retenue_liberatoire/taux` supprimée).
* Détails :
  - **Défaut corrigé.** `impot_sur_retenue_liberatoire` multipliait une variable d'entrée indifférenciée, `revenu_soumis_retenue_liberatoire`, par une feuille unique, `regimes_speciaux/retenue_liberatoire/taux`, qui valait 20 % depuis le 01/01/1990 sans texte : le code de 1990 (article 52, p. 11) ne connaît pas de taux libératoire unique, mais 35 % sur les bons de caisse au porteur anonymes et 15 % sur les revenus des non-résidents. La feuille et la variable sont supprimées.
  - **Une variable d'entrée par catégorie**, chacune lue avec la feuille datée de l'article 52 qui en porte le taux, par des formules datées qui ne lisent jamais une feuille hors de sa période :
    - `revenus_titres_porteur_anonymes`, 1990-1996 : `capitaux_mobiliers/retenue_source/taux_titres_porteur_anonymes` (35 %) ;
    - `revenus_obligations_porteur_anonymes`, 1992-1996 : `taux_obligations_porteur_anonymes` (25 %). La loi de finances pour 1992 étant exécutoire le 2 janvier 1992, les taux de 1992 sont lus à cette date ;
    - `revenus_distribues_retenue_liberatoire`, depuis 2015 : `valeurs_mobilieres/revenus_distribues/taux_retenue_source` (5 %, puis 10 % depuis 2018) ;
    - `revenus_capitaux_mobiliers_retenue_liberatoire`, 2021 : `capitaux_mobiliers/retenue_source/taux_liberatoire` (20 %).

    De 1997 à 2014, la variable vaut 0. Avant 1990, elle n'a pas de formule.
  - **Résultats.** Le test existant de 2021 (`tests/formulas/impot_revenu/regimes_speciaux.yaml`) ne change pas : 10 000 dinars de revenus de capitaux mobiliers donnent toujours 2 000 dinars, seule l'entrée change de nom. Hors de 2021, une simulation qui renseignait `revenu_soumis_retenue_liberatoire` doit choisir la catégorie : le résultat suit alors le taux du texte (par exemple 35 % et non 20 % sur des bons anonymes en 1995, 0 en 2010).
  - Nouveau test `tests/formulas/impot_revenu/retenue_liberatoire.yaml` : une table de cas de 1989 à 2026, avec les bornes de chaque taux (1991-1992, 1996-1997, 2014-2015, 2017-2018, 2020-2021-2022).
  - Non couverts : la retenue de 35 % sur les dépôts à terme (10/06/2020 au 31/12/2020), dont la date tombe en cours d'année, et l'impôt libératoire sur la plus-value de cession de titres.

## 0.148 - [#508](https://github.com/openfisca/openfisca-tunisia/pull/508)

* Évolution du système socio-fiscal.
* Périodes concernées : à partir du 01/01/1990 ; paramètres nouveaux et une date ajoutée, sans changement de valeur.
* Zones impactées : `parameters/impot_revenu/retenue_source_non_residents` (nouveau nœud), `parameters/impot_revenu/capitaux_mobiliers/retenue_source/taux_definitif_organismes_exoneres`, `parameters/impot_revenu/capitaux_mobiliers/non_residents`, `parameters/impot_revenu/index.yaml`.
* Détails :
  - **Fonds communs de placement en valeurs mobilières, 2002.** `taux_definitif_organismes_exoneres` reçoit une entrée au 01/01/2002, au même taux de 20 % : la loi de finances pour 2002 (article 21, JORT n° 104 du 28 décembre 2001, p. 4253 ; date d'effet de l'article 97, p. 4261) étend la retenue définitive aux revenus de capitaux mobiliers des fonds communs de placement en valeurs mobilières. L'article était connu par la seule note commune n° 45/2002 ; il est lu au fascicule. La documentation ne date plus de 2022 l'extension aux fonds d'amorçage et aux fonds communs de placement à risque : le code consolidé la rattache à la loi n° 2005-59 (article 5), non lue.
  - **Nouveau nœud `retenue_source_non_residents`**, pour les retenues de l'article 52 sur des sommes servies aux non-résidents qui ne sont pas des revenus de l'épargne :
    - `taux_remunerations` (alinéa b, troisième tiret ; alinéa c en 1990) : 15 % au 01/01/1990 (code, p. 11), au 02/01/1992 (loi de finances pour 1992, article 31, pp. 2084-2085, passage à l'alinéa b) et au 01/01/2003 (loi de finances pour 2003, article 47, p. 2881 : la retenue vise désormais toutes les rémunérations et revenus des non domiciliés ni établis, et non plus les seuls revenus de l'article 3, point 6). Série incomplète : états antérieurs à 1990 non versés ;
    - `taux_etablis_sans_declaration_existence` (paragraphe II, alinéa 4) : 15 % au 01/01/2016 (loi de finances pour 2016, article 28, édition arabe, p. 3604) ;
    - `taux_etablis_sans_declaration_existence_regime_fiscal_privilegie` : 25 % au 01/01/2019 (loi de finances pour 2019, article 50, édition arabe, p. 5456).
  - **Listes des pays à régime fiscal privilégié.** La documentation de `capitaux_mobiliers/non_residents/taux_etats_regime_fiscal_privilegie` date les deux listes : décret n° 2014-3833 (JORT n° 86 du 24 octobre 2014, pp. 2811-2812), exécutoire le 01/11/2014 ; arrêté du ministre des finances du 25 mars 2019 (JORT n° 27 du 2 avril 2019, pp. 867-869), exécutoire le 08/04/2019. Ces dates ne changent pas le taux et la série n'en porte pas d'entrée.
  - Paramètres seulement : aucune formule ne lit ces feuilles. Le test `tests/test_retenue_source_non_residents.py` couvre les trois feuilles nouvelles, et `tests/test_epargne_capital.py` la date de 2002. Ils sont écrits en Python, parce qu'un test YAML ne porte que sur des variables.

### 0.147.1 - [#507](https://github.com/openfisca/openfisca-tunisia/pull/507)

* Évolution du système socio-fiscal.
* Périodes concernées : du 02/05/2019 au 04/05/2019.
* Zones impactées : `parameters/retraite/cnrps/bonifications/cadre_actif/age_terme_article_32`.
* Détails :
  - **Date du passage de 60 à 62 ans du terme de la période bonifiable (article 32, paragraphes 2 et 3, de la loi n° 85-12) : 05/05/2019 au lieu du 02/05/2019.**
  - La loi n° 2019-37 (article 2, JORT n° 35 du 30 avril 2019, p. 1313) n'a pas de clause d'effet. La note appliquait la règle d'avant 1993 (un jour franc après la publication). Depuis la loi n° 93-64 (article 2), une loi est exécutoire cinq jours après le dépôt du fascicule au siège du gouvernorat de Tunis, jour du dépôt non compté : dépôt le 30 avril 2019 (dernière page du fascicule), effet le 5 mai 2019.
  - Aucune formule ne lit ce paramètre : aucun résultat de calcul ne change.

## 0.147 - [#506](https://github.com/openfisca/openfisca-tunisia/pull/506)

* Évolution du système socio-fiscal.
* Périodes concernées : à partir du 01/01/1993 ; paramètres nouveaux.
* Zones impactées : `parameters/sante/tarifs_hospitaliers` (nouveau sous-arbre `sante`), `sous_ensembles`.
* Détails :
  - **Nouveau sous-arbre `sante`**, lu par le système fiscal seul (`SOUS_ARBRES_FISCAL`). Il porte les tarifs des structures sanitaires publiques relevant du ministère de la santé publique : 84 feuilles. Paramètres seulement : aucune formule ne les lit.
  - **`malades_payants`**, tarifs des malades que ne couvrent ni la gratuité, ni les tarifs réduits, ni une convention :
    - consultations (médecine générale et dentaire, spécialité selon le grade) et journée d'hospitalisation par catégorie d'établissement et groupe de spécialités : arrêté du 25 janvier 1993 (articles 2 et 4, p. 201), au 07/02/1993 ; arrêté du 19 décembre 1996 (articles 2 et 4, pp. 2553-2554), au 04/01/1997. Par exemple, médecine générale 5 → 7 dinars, réanimation universitaire 30 → 60 dinars ;
    - majorations (médecin choisi, chambre particulière : 50 %), accompagnant (2/3 ; 1/2 sur indication médicale depuis 1997), hospitalisation de jour (75 %, depuis 1997), réduction conventionnelle plafonnée à 15 % (article 14 de 1996) ;
    - lettres clés : 15 valeurs de l'article 10 de 1996, au 04/01/1997, et de l'article 10 nouveau (arrêté du 7 juillet 2008, pp. 2077-2078), au 17/07/2008 : la lettre Ri disparaît, rattachée à KC, l'échographie (E, 3,600 dinars) entre, avec dix prix par cotation de scanographie (S 10 à S 40) et de résonance magnétique (I 3 à I 25) ;
    - forfaits d'actes de l'article 11 : hémodialyse, lithotripsie, résonance magnétique (close au 17/07/2008 par l'article 2 de l'arrêté de 2008), accouchement normal et par césarienne, scanner, au 04/01/1997, repris par l'arrêté du 17 avril 1998 (p. 874), au 04/05/1998, qui ajoute la fécondation in vitro (250 dinars) et l'insémination (50 dinars) ; correction des troubles réfractifs au laser (arrêté du 29 janvier 2003, p. 331), au 10/02/2003.
  - **`tarifs_reduits`** :
    - montants par consultation externe et par hospitalisation : décret n° 93-529 (article premier, p. 362), au 01/01/1993, date énoncée par son article 5 ; décret n° 94-1738 (articles 2 à 4, p. 1385), au 06/09/1994 ; clos au 08/03/1998 ;
    - depuis le 08/03/1998, décret n° 98-409 (articles 17, 18, 21 et 22, p. 407) : taux de la consultation (20 à 30 % du tarif des malades payants), actes à 20 % plafonnés à 30 dinars, hémodialyse à 1 dinar la séance, prothèses à 20 % plafonnées à 50 dinars, accompagnants (1/2 et 1/3), arrondi à la tranche de 500 millimes. Les montants en dinars de 1998 ne sont pas versés : le décret ne les écrit pas.
  - **Dates.** Seul le décret n° 93-529 porte une clause d'effet. L'arrêté de 1993, antérieur à la loi n° 93-64, est exécutoire un jour franc après sa publication du 5 février 1993. Les autres textes le sont cinq jours après le dépôt du fascicule au gouvernorat de Tunis, dépôt lu sur chaque fascicule : 1er septembre 1994, 30 décembre 1996, 3 mars 1998, 29 avril 1998, 5 février 2003, 12 juillet 2008.
  - **Séries incomplètes** : tarifs des malades payants avant 1993 (arrêté du 13 décembre 1990, que l'arrêté de 1993 abroge) ; tarifs réduits avant 1993, dont le texte antérieur n'est pas identifié ; lettres clés et forfaits avant 1997.
  - Le test `tests/test_sante_tarifs_hospitaliers.py` couvre les 84 feuilles : valeur la veille et le jour de chaque date, référence, unité, note des séries incomplètes, forme du sous-arbre. Il est écrit en Python, parce qu'un test YAML ne porte que sur des variables.

## 0.146 - [#505](https://github.com/openfisca/openfisca-tunisia/pull/505)

* Évolution du système socio-fiscal.
* Périodes concernées : à partir du 04/08/1997 ; paramètres nouveaux.
* Zones impactées : `parameters/fiscalite_indirecte/accises/bieres_vins_alcools`, `parameters/fiscalite_indirecte/accises/index.yaml`, `units.yaml`.
* Détails :
  - **Verse le tarif du droit de consommation sur les bières, vins, alcools et boissons alcoolisées (positions 22-03 à 22-08)** : 25 feuilles dans 6 nœuds nouveaux sous `accises/bieres_vins_alcools`. Paramètres seulement : rien ne les lit.
  - **Textes et dates.** Annexes I à III du décret n° 97-1368 (JORT n° 59 de 1997, p. 1316), exécutoire le 04/08/1997 ; décret n° 2013-929 (pp. 674-675), le 21/02/2013 ; annexe unique du décret gouvernemental n° 2015-1768 (p. 2722), le 24/11/2015. Ces trois décrets n'ont pas de clause d'effet : ils sont exécutoires cinq jours après le dépôt du fascicule au gouvernorat de Tunis (loi n° 93-64, article 2) ; pour 1997, dépôt le 30 juillet selon l'édition arabe, l'édition française portant « 24 juillet ». Tableaux annexés à la loi n° 88-62 par les lois de finances pour 2016 (article 44, au 01/01/2016 selon l'article 92) et 2018 (article 45, au 01/01/2018 selon l'article 67) ; article 20 de la loi de finances pour 2021 (au 01/01/2021 selon l'article 42).
  - **Bières (`bieres`)** : par récipient en 1997 et 2013, sept tranches de contenance (récipient de 0,661 à 1 litre : 1,200 puis 2,040 dinars), bière à pression (0,780 puis 1,330 D/l) et en vrac (0,610 puis 1,040 D/l), closes au 24/11/2015 ; `par_centilitre`, nouvelle unité `currency/cl` : 0,018 dinar au 24/11/2015, 0,024 au 01/01/2021.
  - **Vins (`vins`)** : en vrac livrés aux embouteilleurs, 5 puis 7,5 D/hl ; mousseux, 16 puis 24 dinars la bouteille ; vins de liqueur, mistelles et moûts, 2,5 puis 3,75 dinars ; autres vins par bouteille en 1997 et 2013, quatre tranches (0,751 à 1 litre : 1,200 puis 1,800 dinars), closes au 24/11/2015 ; `autres_vins_par_litre` : 1,8 D/l au 24/11/2015, 2,4 au 01/01/2021.
  - **Taux ad valorem** : vermouths, 200 % en 1997, 50 % en 2015, 100 % en 2018 ; autres boissons fermentées, 25 % ; eaux-de-vie, whiskies et spiritueux non classés, classés, pastis et anisette : 683, 648, 395 et 597 % en 1997, 50 % en 2015, 100 % en 2018. Le décret de 2013 laisse ces positions « sans modification » : pas d'état en 2013.
  - **Alcool éthylique de bon goût destiné aux boissons alcoolisées** : 380 D/hl en 1997, 570 en 2013.
  - **Vins mousseux, loi de finances pour 2016** : l'édition arabe porte 24,000 dinars (p. 3609), l'édition française 4,000 (p. 3150). La valeur versée est celle de l'édition arabe, seule officielle (loi n° 93-64, article premier) ; l'écart est consigné dans la note de la référence.
  - **Série incomplète** : états antérieurs à 1997 non versés (loi n° 88-62, décret n° 91-551, décret n° 93-2090). Non versés non plus : les quatre autres lignes de la position 22-07 (récrites par le décret n° 2002-627), les préparations alcooliques (Ex 21-06, Ex 22-08, Ex 33-02), la capsule fiscale sur les vins.
  - Le test `tests/test_droit_consommation_boissons_alcoolisees.py` couvre les 25 feuilles : valeur la veille et le jour de chaque date, référence, unité, forme du sous-arbre. Il est écrit en Python, parce qu'un test YAML ne porte que sur des variables.

## 0.145 - [#504](https://github.com/openfisca/openfisca-tunisia/pull/504)

* Évolution du système socio-fiscal.
* Périodes concernées : à partir du 01/01/2025.
* Zones impactées : `parameters/prestations/non_contributives/allergie_gluten`, `parameters/prestations/non_contributives/xeroderma_pigmentosum`, `variables/prestations/non_contributives/aides_categorielles`.
* Détails :
  - **Paramètre nouveau `allergie_gluten`** : allocation mensuelle par personne pour les dépenses alimentaires des personnes allergiques au gluten des familles pauvres et à revenu limité inscrites au programme Amen social. 30 dinars au 01/01/2025 (loi de finances pour 2025, articles 26 et 84, JORT n° 149 du 10 décembre 2024, p. 3427 et p. 3456 de l'édition française, p. 6425 et p. 6453 de l'édition arabe) ; 130 dinars au 01/01/2026 (loi de finances pour 2026, articles 35 et 110, JORT n° 148 du 12 décembre 2025, édition arabe seule, p. 4238 et p. 4258). Dates énoncées par les lois.
  - **Paramètre nouveau `xeroderma_pigmentosum`** : allocation mensuelle par personne pour une partie des frais d'équipements de protection, 130 dinars au 01/01/2026 (loi de finances pour 2026, articles 35 et 110).
  - Les arrêtés conjoints du 30 juillet 2025 (JORT n° 99, p. 1977) et du 14 juillet 2026 (JORT n° 70, pp. 1327-1328, exécutoire le 19/07/2026) fixent les conditions et la procédure, non les montants ; ils sont décrits dans la documentation des deux paramètres.
  - **Variables d'entrée nouvelles** (individu, mensuelles, fausses par défaut) : `allergie_gluten`, `xeroderma_pigmentosum`, `couverture_sociale_legale`.
  - **Variables calculées nouvelles** : `menage_amen_social_pauvre_ou_revenu_limite` (carte AMG1 ou AMG2) ; `allocation_allergie_gluten` (à partir de janvier 2025) ; `allocation_xeroderma_pigmentosum` (à partir de janvier 2026, réservée à partir d'août 2026 aux personnes sans régime légal de couverture sociale, premier mois qui commence après le 19/07/2026). Aucun agrégat existant ne les additionne : aucun résultat existant ne change.
  - Tests : `tests/formulas/prestations/non_contributives/`, bornes 12/2024, 01/2025, 12/2025, 01/2026, 07/2026 et 08/2026.

## 0.144 - [#503](https://github.com/openfisca/openfisca-tunisia/pull/503)

* Évolution du système socio-fiscal.
* Périodes concernées : à partir du 30/01/2022 ; paramètres nouveaux.
* Zones impactées : `parameters/marche_travail/temps_travail/travail_domestique`.
* Détails :
  - **Verse le travail domestique de la loi n° 2021-37 du 16 juillet 2021** : nœud nouveau `temps_travail/travail_domestique`, 17 feuilles dans 4 sous-nœuds, au 30/01/2022 (JORT n° 68 du 30 juillet 2021, pp. 2007-2008).
    - `duree` : 48 heures par semaine et 10 heures par jour, heures supplémentaires comprises, chez un seul employeur (article 13) ; 8 heures par jour, 10 avec les heures supplémentaires, chez des employeurs multiples (article 19), sans limite hebdomadaire que la loi fixe pour eux ; pause déjeuner d'une heure dans les deux cas.
    - `conge_annuel` : 1 jour par mois de travail effectif, 15 jours au plus dont 12 ouvrés ; 1,5 jour par mois, 22 jours au plus dont 18 ouvrés, de 18 à 20 ans, âge apprécié au 31 décembre (article 14). La loi écrit « jours ouvrés », là où le code du travail écrit « jours ouvrables » : feuilles `plafond_jours_ouvres_*`, distinctes de `conge_annuel/plafond_jours_ouvrables`.
    - `conges_evenements_familiaux` : décès du conjoint, du père, de la mère ou d'un enfant, 3 jours ; d'un frère, d'une sœur, d'un petit-enfant ou d'un grand-parent, 2 jours ; mariage du travailleur, 7 jours ; circoncision d'un enfant, 1 jour ; mariage d'un enfant, 2 jours (article 14). Le congé de paternité renvoie à la législation (article 15) : `conge_paternite/`.
    - `regime_salaire_minimum` : le salaire ne peut être inférieur au salaire minimum garanti « au régime de 48 heures de travail par semaine » (article 11).
  - **Date d'effet.** L'article 29 fait entrer la loi en vigueur « dans un délai de six mois à compter de sa publication » ; le JORT n° 68 est daté du 30 juillet 2021 et déposé le même jour. Six mois à compter du 30 juillet 2021 : 30 janvier 2022, date retenue ; le 31 janvier 2022 si le jour de la publication n'est pas compté. Le calcul est écrit dans la note de chaque feuille.
  - **Non versé** : la majoration des heures supplémentaires du travail domestique, que la loi ne fixe pas (le code du travail s'applique, article 4) ; le salaire minimum applicable, que l'article 11 renvoie aux secteurs ; les congés de maternité et d'allaitement (article 15), renvoyés à la législation.
  - Aucune formule ne lit ces feuilles. Le test `tests/test_travail_domestique.py` les couvre : valeur la veille et le jour de la date d'effet, référence (article, page, calcul de la date), unité, forme du nœud ; `tests/test_temps_travail.py` laisse ce nœud à ce test.

## 0.143 - [#502](https://github.com/openfisca/openfisca-tunisia/pull/502)

* Évolution du système socio-fiscal.
* Périodes concernées : à partir du 01/06/1973 ; paramètres nouveaux.
* Zones impactées : `parameters/marche_travail/rupture_contrat/periode_essai`.
* Détails :
  - **Verse la période d'essai de la convention collective cadre** sous `periode_essai/convention_cadre/` : `duree_maximale`, 3 mois, et `renouvellements_maximum`, 1 (un « deuxième et dernier essai pour une même période »), au 01/06/1973 (convention du 20 mars 1973 agréée par l'arrêté du 29 mai 1973, article 10, JORT n° 21 des 25-29 mai-1er juin 1973, p. 854 ; entrée en vigueur à l'article 52, p. 859). Aucun texte lu ne clôt la clause : les avenants n° 1 à 3 ne touchent pas l'article 10. La clause n'est pas rangée sous `conventions_collectives/`, dont le générateur du précis lit chaque sous-nœud comme une branche à grilles de salaires : elle vit à côté de la règle légale qu'elle précède, comme `temps_travail/convention_cadre/`.
  - **Feuille nouvelle `periode_essai/delai_notification_rupture`** : 15 jours au 24/05/2025 (loi n° 2025-9, article 1er, article 6-3 nouveau, deuxième alinéa, JORT n° 61 du 23 mai 2025, p. 1675 de l'édition arabe) ; le texte ne tranche pas entre un préavis dû à l'autre partie et un délai de notification avant le terme de l'essai, la documentation de la feuille le dit.
  - **Documentation** du nœud `periode_essai` et de `rupture_contrat` : la clause de 1973 n'est plus « non versée ». Le délai-congé et le calcul de l'indemnité de licenciement, que la convention renvoie aux conventions de branche, restent hors de l'arbre.
  - Aucune formule ne lit ces feuilles. `tests/test_rupture_contrat.py` les couvre : valeur la veille et le jour de chaque date, référence, unité, forme du nœud, et la période d'essai de la loi et de la convention à cinq dates repères.



## 0.142 - [#501](https://github.com/openfisca/openfisca-tunisia/pull/501)

* Amélioration technique.
* Zones impactées : `uv.lock`.
* Détails :
  - **`certifi` passe à 2026.10.19**, version qui retire la racine emSign de l'autorité eMudhra (incident de sécurité de 2026).
  - Aucune valeur, aucune date, aucun résultat ne change.

## 0.141 - [#500](https://github.com/openfisca/openfisca-tunisia/pull/500)

* Évolution du système socio-fiscal.
* Périodes concernées : à partir du 01/01/1990 ; paramètres nouveaux.
* Zones impactées : `parameters/impot_revenu/capitaux_mobiliers`, `parameters/impot_revenu/valeurs_mobilieres`.
* Détails :
  - **Complète les nœuds de la 0.137** : 16 feuilles nouvelles, dont trois sous `capitaux_mobiliers/retenue_source` et quatre nœuds nouveaux. Paramètres seulement : aucune formule ne les lit.
  - **`capitaux_mobiliers.retenue_source`** :
    - `taux_definitif_organismes_exoneres` (article 52, II-2, personnes morales exonérées, puis fonds) : 20 % au 02/01/1992 (loi de finances pour 1992, article 31, p. 2085), vide au 01/01/2021 (loi de finances pour 2021, article 17, p. 3130), 20 % au 01/01/2022 (décret-loi n° 2021-21, article 38, p. 3090).
    - `taux_comptes_epargne_emprunts_obligataires` : 15 % libératoire, et `taux_complementaire_retrait_epargne_emprunts_obligataires` : 10 % en cas de retrait, du 02/01/1992 (loi de finances pour 1992, article 33, p. 2085) au 31/12/1996 (loi de finances pour 1997, article 33, p. 2581).
  - **Nœud nouveau `capitaux_mobiliers.non_residents`** :
    - `taux_revenus_capitaux_mobiliers`, libératoire : 15 % au 01/01/1990 (code, article 52, p. 11) et au 02/01/1992 (loi de finances pour 1992, article 31), 20 % au 01/01/1997 (loi de finances pour 1997, articles 31 et 32). Série incomplète : états antérieurs à 1990 non versés.
    - `taux_interets_prets_banques_non_etablies` (alinéa e) : 2,5 % au 01/01/1995 (loi de finances pour 1995, article 54, p. 2046), 5 % au 01/01/2011 (loi de finances pour 2011, article 43, p. 3476), 10 % au 01/01/2018 (loi de finances pour 2018, article 47, p. 4286).
    - `taux_etats_regime_fiscal_privilegie` : 25 % au 01/01/2014 (loi de finances pour 2014, article 44, p. 3677 : « paradis fiscaux », liste fixée par décret) et au 01/01/2019 (loi de finances pour 2019, article 35, édition arabe, pp. 5449-5450 : pays ou territoire à régime fiscal privilégié, impôt inférieur à 50 % de l'impôt tunisien, liste fixée par arrêté du ministre des finances).
  - **Nœud nouveau `valeurs_mobilieres.jetons_presence`** : `taux_retenue_source`, 15 % au 01/01/1995 (loi de finances pour 1995, articles 50 et 52, p. 2046), 20 % au 01/01/2005 (loi de finances pour 2005, article 69, pp. 3442-3443), 20 % au 01/01/2017 (loi de finances pour 2017, article 30, p. 3837 : rémunérations des membres des conseils, directoires et comités).
  - **Nœud nouveau `valeurs_mobilieres.plus_value_cession_titres.actions_cotees`** (article 38, point 17) : `taux_detention_longue`, 0 au 01/01/2004 (loi de finances pour 2004, article 63, p. 3730) et au 01/01/2011 (loi de finances pour 2011, article 41, pp. 3474-3475) ; `taux_detention_courte`, 0 au 01/01/2004, 10 % au 01/01/2011, 10 % au 01/01/2023 (décret-loi n° 2022-79, article 42, édition arabe, p. 4068) ; `annees_detention`, 1 année civile suivant celle de l'acquisition au 01/01/2011. Ces trois feuilles permettent d'engendrer le tableau des actions cotées du précis.
  - **Nœud nouveau `valeurs_mobilieres.plus_value_cession_titres.non_residents`** : retenue sur le prix de cession en 2011, 5 % (personnes morales) et 2,5 % (personnes physiques) (loi de finances pour 2011, articles 41 et 43), closes au 01/01/2012 ; retenue sur la plus-value (alinéa e bis) à partir du 01/01/2012 (loi de finances pour 2012, article 15, p. 5) : personnes morales 30 %, 25 % au 01/01/2014 (loi de finances pour 2014, article 18, p. 3670), 15 % au 01/01/2021 (loi de finances pour 2021, article 14, p. 3127), 20 % au 01/01/2025 (loi de finances pour 2025, article 37, p. 3431) ; personnes physiques 10 % ; plafonds de 5 % et 2,5 % du prix au 25/05/2012 (loi de finances complémentaire pour 2012, article 12, p. 923).
  - **Dates.** La loi de finances complémentaire pour 2012 n'a pas de clause d'effet ; le fascicule est déposé le 19 mai 2012 et les notes communes n° 14/2012, 16/2012 et 25/2012 fixent son entrée en vigueur au 25 mai 2012, date retenue. Les autres dates sont énoncées par les textes ; celles de la loi de finances pour 1992 suivent la 0.137.
  - **Non versé** : la retenue de 15 % sur les rémunérations de l'article 3, point 6 (redevances) servies aux non-résidents, qui ne sont pas des revenus de capitaux mobiliers ; l'extension de la retenue définitive aux fonds communs de placement par la loi de finances pour 2002 (articles 21 à 28, connus par la note commune n° 45/2002, non relus au fascicule) ; les exonérations de plus-value des SICAV, des fonds et des SICAR.
  - Le test `tests/test_epargne_capital.py` couvre les 16 feuilles nouvelles : valeur la veille et le jour de chaque date, référence, unité, forme des nœuds. Il est écrit en Python, parce qu'un test YAML ne porte que sur des variables.

## 0.140 - [#499](https://github.com/openfisca/openfisca-tunisia/pull/499)

* Évolution du système socio-fiscal.
* Périodes concernées : résultats du 01/01/2000 au 31/12/2016 et du 01/01/2020 au 31/12/2020 ; paramètres seuls à partir du 01/01/1990.
* Zones impactées : `variables/prelevements_obligatoires/impot_revenu/irpp`, `parameters/impot_revenu/deductions/cea_cei`, `parameters/impot_revenu/deductions/assurance_vie`, `parameters/impot_revenu/deductions/interets_comptes_epargne_investissement`, `parameters/impot_revenu/deductions/interets_comptes_speciaux_epargne_cent` (supprimé), `parameters/impot_revenu/deductions/interets_comptes_speciaux_epargne_bancaires`, `parameters/impot_revenu/deductions/interets_emprunts_obligataires`.
* Détails :
  - **Compte épargne en actions (`cea_cei/cea`)** : 0 dinar en 1990, 50 000 au 01/01/2001 et 100 000 au 01/01/2021 → 5 000 dinars au 26/08/1999 (loi n° 99-92, article 4, JORT n° 67 du 20 août 1999, p. 1463 ; exécutoire cinq jours après le dépôt du 21 août 1999), 20 000 au 01/01/2003 (loi de finances pour 2004, article 45, p. 3727 ; revenus 2003 selon la note commune n° 16/2004), 50 000 au 25/04/2011 (décret-loi n° 2011-28, article 4, JORT n° 27 du 19 avril 2011, p. 488 ; dépôt le 20 avril), 100 000 au 01/01/2020 (loi de finances pour 2021, article **16** et non 24, p. 3129 ; revenus 2020 selon la note commune n° 1/2021).
  - **Feuille nouvelle `cea_cei/cea_quote_part`** : la moitié des dépôts est déductible au 26/08/1999, la totalité au 01/01/2003 (loi de finances pour 2004, article 45, qui supprime la limite de 50 %). La déduction du CEA est désormais `min(quote-part × dépôts, plafond)` : un dépôt de 8 000 dinars en 2000 donne 4 000 dinars, et non 8 000 sous un plafond de 50 000.
  - **Compte épargne pour l'investissement (`cea_cei/cei`)** : 0 dinar en 1990, 50 000 au 01/01/2003, sans référence → 20 000 dinars au 01/01/2003 (loi de finances pour 2003, article 21, pp. 2877-2878 ; article 87), 50 000 au 01/01/2017 (loi de finances pour 2018, article 27, p. 4275 ; note commune n° 2/2018).
  - **Intérêts exonérés du CEI (`interets_comptes_epargne_investissement/plaf`)** : 2 000 dinars dès 1990, sans référence → 2 000 au 01/01/2003 (loi de finances pour 2003, article 22, p. 2878), 4 000 au 01/01/2017 (loi de finances pour 2018, article 27, paragraphe 2). Aucune formule ne lit ce paramètre.
  - **Assurance-vie (`assurance_vie/plaf`, `conj_plaf`, `enf_plaf`)** : le plafond unique de 10 000 dinars, et la suppression des majorations pour conjoint et enfants, passent du 01/01/2013 (loi de finances pour 2014, article 24) au 01/01/2011 : ils viennent de la loi de finances complémentaire pour 2012, article 42 (JORT n° 39 du 18 mai 2012, p. 929), que la note commune n° 25/2012 applique aux déclarations échues à partir du 25 mai 2012, soit les revenus de 2011.
  - **Supprime `interets_comptes_speciaux_epargne_cent`.** Sa seule valeur, 1 000 dinars dès 1990, n'avait pas de référence et ne peut pas en avoir : en 1990 et 1991, les intérêts des livrets de la Caisse d'épargne nationale sont exonérés (article 38, point 7, du code), et à partir de 1992 ils entrent dans le sous-plafond commun aux comptes des banques et de la Caisse (loi de finances pour 1992, article 30), porté par `interets_comptes_speciaux_epargne_bancaires`. Aucune formule ne le lisait. Même traitement que `af/plancher_trim` en 0.106.
  - **Article 39, paragraphe II** : les références de 2016 et de 2021 des deux plafonds (`interets_comptes_speciaux_epargne_bancaires`, `interets_emprunts_obligataires`) reçoivent fascicule, page, extrait et lien (loi de finances pour 2017, article 13, JORT n° 105 du 27 décembre 2016, p. 3831 ; loi de finances pour 2022, article 24, JORT n° 119 du 28 décembre 2021, p. 3086), celle de 1992 son lien. Valeurs inchangées.
  - **Formules datées.** `deduction_cea` commence au 26/08/1999 et `deduction_cei` au 01/01/2003 : avant, elles valent 0 sans lire de paramètre, ce qui permet aux séries de commencer à la création des comptes.
  - **Résultats qui changent** :
    - CEA, revenus 2000 : 0 → la moitié des dépôts dans la limite de 5 000 dinars ; revenus 2001 et 2002 : les dépôts dans la limite de 50 000 dinars → la moitié des dépôts dans la limite de 5 000 dinars.
    - CEA, revenus 2003 à 2010 : plafond de 50 000 → 20 000 dinars ; revenus 2011 : 50 000 → 20 000 (le décret-loi est exécutoire le 25 avril, et le calcul annuel lit le paramètre au 1er janvier) ; revenus 2020 : 50 000 → 100 000.
    - CEI, revenus 2003 à 2016 : plafond de 50 000 → 20 000 dinars.
    - Assurance-vie, revenus 2011 et 2012 : plafond majoré (1 200 dinars, plus 600 pour le conjoint et 300 par enfant) → plafond unique de 10 000 dinars.
  - **Tests.** `tests/formulas/impot_revenu/minimum_impot.yaml` (revenus 2020) : `deduction_cea` 50 000 → 100 000 et `revenu_net_imposable` 50 000 → 0, valeurs du texte (note commune n° 1/2021) ; l'impôt reste au minimum de 13 770 dinars. `tests/test_deductions_epargne.py` : les majorations d'assurance-vie sont closes dès 2011, et non 2013. Nouveaux cas : `tests/formulas/impot_revenu/deduction_cea_cei.yaml` (15 cas aux bornes de 1999, 2000, 2002, 2003, 2011, 2012, 2019, 2020 pour le CEA ; 2002, 2003, 2016, 2017 pour le CEI) et quatre cas d'assurance-vie (2010, 2011, 2019, 2020).



## 0.139 - [#498](https://github.com/openfisca/openfisca-tunisia/pull/498)

* Évolution du système socio-fiscal.
* Périodes concernées : à partir du 01/05/1966 ; paramètres nouveaux.
* Zones impactées : `parameters/marche_travail/temps_travail`, `units.yaml`.
* Détails :
  - **Verse la durée du travail, la majoration des heures supplémentaires, le congé annuel payé, les jours fériés payés et le congé de paternité du code du travail**, avec les jours fériés de la convention collective cadre dans un nœud distinct : 42 feuilles dans 14 nœuds nouveaux. Paramètres seulement : rien ne les lit encore.
  - **`duree`** : 48 heures par semaine au plus (article 79, 01/05/1966 ; article 79 nouveau, 31/07/1996) ; réduction jusqu'à 40 heures, par décret puis par convention ou texte réglementaire (article 80, puis article 79 nouveau) ; 9 heures par jour du 01/05/1966 au 30/07/1996, condition que l'article 79 nouveau ne reprend pas ; 60 heures par semaine, heures supplémentaires comprises (article 93) ; présence de 64 heures au plus (article 82 nouveau, 31/07/1996) ; agriculture, 2 700 heures par an pour 300 jours (article 88) ; temps partiel, 70 % de la durée normale au plus (article 94-2, 31/07/1996).
  - **`heures_supplementaires`** : régime de 48 heures, 75 % (article 90, 1966 et 1996) ; régime de 40 heures, de 1966 au 30/07/1996, 25 % au moins pour les huit premières heures supplémentaires et 50 % au-delà ; régimes à plein temps inférieurs à 48 heures, depuis le 31/07/1996, 25 % jusqu'à 48 heures et 50 % au-delà ; temps partiel, 50 % (31/07/1996) ; agriculture, 25 % (article 94).
  - **`conge_annuel`** : 1, 2 et 1,5 jour par mois pour les adultes, les moins de 18 ans et les 18-20 ans ; plafonds de 12, 24 et 18 jours ouvrables, et de 15, 30 et 22 jours (article 113 ; rectificatif du JORT n° 37 de 1966, p. 1298, pour la borne de 20 ans ; article 113 nouveau) ; un jour ouvrable par cinq ans de services, dans la limite de 18 jours ouvrables au total (article 115) ; mois de travail effectif de 24 jours, puis de 26 jours ouvrables (article 114 nouveau) ; indemnité égale au 1/24, au 1/12 et au 1/16 de la rémunération de la période jusqu'au 30/07/1996 (article 119), versée en diviseurs.
  - **`jours_feries`** : nombre et liste des jours de l'article 445 — 4 au 01/05/1966, 5 au 05/06/1988 (loi n° 88-55), 6 depuis mars 1991 (loi n° 91-15), composition modifiée au 16/06/2011 (décret-loi n° 2011-51) et au 15/12/2021 (décret-loi n° 2021-11) ; indemnité du jour férié travaillé égale au salaire (article 109).
  - **`conge_paternite`** : 1 jour, à prendre dans les 7 jours (article 122, 1966) ; 7 jours, 10 jours dans les cas majorés, 3 jours pour un enfant mort-né, à prendre dans les 30 jours (loi n° 2024-44, article 5, 13/08/2024).
  - **`convention_cadre`** : 7 jours fériés au 01/06/1973 (article 29 ; entrée en vigueur à l'article 52), 9 au 17/11/1984 (avenant n° 1), 9, liste refondue, au 15/10/1992 (avenant n° 2) ; majoration de 100 % du jour férié travaillé.
  - **Dates.** Le code entre en vigueur le 1er mai 1966 (loi n° 66-27, article premier). La loi n° 96-62 est exécutoire le 31/07/1996 : dépôt du JORT au gouvernorat de Tunis le 26 juillet 1996, plus cinq jours (loi n° 93-64, article 2). La loi n° 88-55 l'est un jour franc après sa publication du 3 juin 1988 ; le décret-loi n° 2011-51 cinq jours après le dépôt du 11 juin 2011 ; le décret-loi n° 2021-11 et la loi n° 2024-44 le lendemain de leur publication électronique (décret-loi n° 2020-1, article 2). Les avenants de la convention cadre sont datés de leur signature, date d'entrée en vigueur qu'ils énoncent.
  - **Loi n° 91-15.** Le fascicule porte deux dates, « 1er et 5 mars 1991 » : la loi est exécutoire le 3 ou le 7 mars. Les jours fériés légaux sont vides du 03/03/1991 au 06/03/1991, et valent 6 à partir du 07/03/1991, premier jour où la loi est en vigueur dans les deux hypothèses.
  - **Ce qui n'est pas versé** : le congé annuel des activités agricoles (articles 123 et 124) ; les dérogations de l'article 83 ; le repos hebdomadaire ; le travail domestique (loi n° 2021-37) ; les congés pour événements familiaux de la convention cadre ; le décret-loi n° 2020-2, qui suspend et remplace pendant le confinement les premiers alinéas des articles 92 et 117.
  - Un test nouveau, `tests/test_temps_travail.py`, lit chaque feuille la veille et le jour de chaque date, et l'état du droit à onze dates repères ; il contrôle références, unités et forme du sous-arbre. Il est écrit en Python, parce qu'un test YAML ne porte que sur des variables.
  - Deux unités nouvelles dans `units.yaml` : `diviseur` et `jour_ferie`.

## 0.138 - [#497](https://github.com/openfisca/openfisca-tunisia/pull/497)

* Évolution du système socio-fiscal.
* Périodes concernées : à partir du 01/05/1966 ; paramètres nouveaux.
* Zones impactées : `parameters/marche_travail/rupture_contrat`, `units.yaml`.
* Détails :
  - **Verse les grandeurs chiffrées de la rupture du contrat de travail dans le secteur privé** : un nœud nouveau, six sous-nœuds, 14 feuilles, 20 valeurs dont 3 clôtures. Paramètres seulement : rien ne les lit encore.
  - **`preavis`** : `duree`, 1 mois au 01/05/1966 pour les salariés payés au mois (code du travail, article 14, JORT n° 20 des 3-6 mai 1966, p. 718 ; entrée en vigueur au 1er mai 1966 fixée par l'article premier de la loi n° 66-27), 1 mois pour tous au 01/03/1994 (loi n° 94-29, article 14 bis, JORT n° 15 du 22 février 1994, p. 318) ; `duree_salaries_non_mensuels`, 8 jours au 01/05/1966, vide au 01/03/1994.
  - **`gratification_fin_service`** (article 22, « indemnité de licenciement » jusqu'en 1994) : `jours_par_mois_service`, 1 jour de salaire par mois de service, et `plafond`, 3 mois de salaire, aux 01/05/1966 (p. 719) et 01/03/1994 (p. 319) ; `anciennete_minimale`, 6 mois de services au 01/05/1966, vide au 01/03/1994 (la gratification est due après la période d'essai).
  - **`dommages_interets`** (article 23 bis, 01/03/1994, p. 319) : 1 à 2 mois de salaire par année d'ancienneté, plafond de 36 mois (« le salaire de trois années ») ; 1 à 4 mois pour un licenciement fondé sur une cause réelle et sérieuse mais irrégulier en la forme.
  - **`contrat_duree_determinee.duree_maximale_hors_cas_recours`** : 48 mois au 31/07/1996 (loi n° 96-62, article 6-4, paragraphe 2, JORT n° 59 du 23 juillet 1996, p. 1579), vide au 24/05/2025 (loi n° 2025-9, articles 6-2 et 6-4 nouveaux, édition arabe, p. 1675).
  - **`periode_essai`** : `duree_maximale`, 6 mois, et `renouvellements_maximum`, 1, au 24/05/2025 (article 6-3 nouveau).
  - **`entreprises_prestataires.garantie_financiere`** : 20 % du montant du contrat au 24/09/2025 (arrêté du ministre des affaires sociales du 23 septembre 2025, article 2, JORT n° 117, édition arabe, p. 2836).
  - **Dates.** 1966 : clause énoncée. 1994 et 1996 : cinq jours après le dépôt au gouvernorat de Tunis (24 février 1994, 26 juillet 1996), le jour du dépôt non compté (loi n° 93-64, article 2). 2025 : lendemain de la publication électronique (décret-loi n° 2020-1, article 2), fascicules des 23 mai et 23 septembre 2025. Pour les deux textes de 2025, l'édition arabe fait foi ; l'édition française, « traduction française pour information », est citée dans la note.
  - **Série à fenêtre.** Les séries commencent à l'institution de la règle dans le code du travail (1966) ou à la loi qui l'introduit : aucune ne porte de note d'incomplétude.
  - **Unités nouvelles** dans `units.yaml` : `day/month` (jours de salaire par mois de service) et `month/year` (mois de salaire par année d'ancienneté).
  - **Ce qui n'est pas versé** : les clauses des conventions collectives, dont la convention collective cadre de 1973 (période d'essai de trois mois) ; la procédure du licenciement économique ; l'indemnité transitoire de deux mois par année d'ancienneté de la loi n° 2025-9 (article 9) ; les amendes.
  - Un test nouveau, `tests/test_rupture_contrat.py`, lit chaque feuille la veille et le jour de chaque date, et l'état du droit à sept dates repères ; il contrôle références, notes et unités. Il est écrit en Python, parce qu'un test YAML ne porte que sur des variables.

## 0.137 - [#496](https://github.com/openfisca/openfisca-tunisia/pull/496)

* Évolution du système socio-fiscal.
* Périodes concernées : à partir du 01/01/1990 ; paramètres nouveaux.
* Zones impactées : `parameters/impot_revenu/capitaux_mobiliers`, `parameters/impot_revenu/valeurs_mobilieres`.
* Détails :
  - **Verse les taux qui frappent les revenus de l'épargne et du capital d'une personne physique résidente** : 12 feuilles nouvelles dans deux nœuds nouveaux, 19 valeurs et 8 clôtures. Paramètres seulement : rien ne les lit encore.
  - **`capitaux_mobiliers.retenue_source`** (code, article 52) :
    - `taux_imputable` : 15 % au 01/01/1990 (code annexé à la loi n° 89-114, article 52, JORT n° 1 des 2-5 janvier 1990, p. 11) ; 15 % au 02/01/1992 (loi de finances pour 1992, article 31, pp. 2084-2085) ; 20 % au 01/01/1997 (loi de finances pour 1997, articles 30-31, p. 2581, effet à l'article 54) ; vide au 01/01/2021 ; 20 % au 01/01/2022 (décret-loi n° 2021-21, article 38, p. 3090 ; note commune n° 1/2022).
    - `taux_liberatoire` : 20 % du 01/01/2021 au 31/12/2021 (loi de finances pour 2021, article 17, p. 3130 : retenue « définitive et non restituable », que la note commune n° 1/2022 dit libératoire).
    - `taux_comptes_speciaux_epargne` : 10 % au 01/01/1990, 15 % au 02/01/1992 (Caisse d'épargne nationale de Tunisie comprise), vide au 01/01/1997.
    - `taux_obligations_porteur_anonymes` : 25 % libératoire du 02/01/1992 au 31/12/1996.
    - `taux_titres_porteur_anonymes` : 35 % libératoire au 01/01/1990 (bons de caisse au porteur) et au 02/01/1992 (autres capitaux mobiliers au porteur anonymes), vide au 01/01/1997.
    - `taux_depots_terme` et `depots_terme_ecart_taux_marche_monetaire` : 35 % libératoire sur les dépôts à terme rémunérés au-delà du taux du marché monétaire diminué d'un point, du 10/06/2020 au 31/12/2020 (décret-loi n° 2020-30, article 12, édition arabe, p. 1410 ; entrée en vigueur à la publication, article 17, p. 1414).
  - **`valeurs_mobilieres.revenus_distribues`** : `taux_retenue_source`, 5 % au 01/01/2015 (loi de finances pour 2014, article 19, p. 3670), 10 % au 01/01/2018 (loi de finances pour 2018, article 46, p. 4286) ; `plafond_revenus_restitution`, 10 000 dinars au 01/01/2015 (article 19, paragraphe 6, p. 3671).
  - **`valeurs_mobilieres.plus_value_cession_titres`** : `taux`, 10 % au 01/01/2004 (loi de finances pour 2004, articles 61-62, p. 3730) et au 01/01/2023 (décret-loi n° 2022-79, article 42, édition arabe, p. 4068) ; `taux_non_cotes_detention_courte`, 15 % au 01/01/2023 ; `franchise`, 10 000 dinars au 01/01/2004 (article 63), vide au 01/01/2023.
  - **Dates.** La loi de finances pour 1992 n'a pas de clause d'effet : exécutoire un jour franc après sa publication du 31 décembre 1991, le 02/01/1992. Le taux de 5 % sur les revenus distribués est daté du 01/01/2015, date à laquelle l'exonération prend fin (article 19, paragraphe 3), et non du 01/01/2014 de la clause générale (article 95). Les autres dates sont énoncées par les textes.
  - **Série à fenêtre.** `taux_imputable` et `taux_titres_porteur_anonymes` portent la note « Série incomplète : états antérieurs à 1990 non versés. » : les impôts cédulaires sur les revenus de valeurs mobilières et de créances (loi de finances pour 1968, article 13 ; loi de finances pour 1988, article 29) ne sont pas versés. Les autres feuilles commencent à leur institution.
  - **Ce qui n'est pas versé** : les retenues sur les sommes servies aux non-résidents et la plus-value des non-résidents ; la retenue de 20 % définitive des personnes morales exonérées et des fonds ; les jetons de présence ; les comptes d'épargne-emprunts obligataires ; le taux de 25 % des États à régime fiscal privilégié ; les exonérations de la plus-value d'actions cotées.
  - Un test nouveau, `tests/test_epargne_capital.py`, lit chaque feuille la veille et le jour de chaque date, et l'état du droit à onze dates repères ; il contrôle références, notes et unités. Il est écrit en Python, parce qu'un test YAML ne porte que sur des variables.

### 0.136.1 - [#495](https://github.com/openfisca/openfisca-tunisia/pull/495)

* Évolution du système socio-fiscal.
* Périodes concernées : du 02/01/1969 au 31/12/1983 ; à partir du 01/01/1984, rien ne change.
* Zones impactées : `parameters/fiscalite_indirecte/droits_enregistrement/successions/tarif`.
* Détails :
  - **Verse les barèmes successoraux de 1969 et de 1975** dans les quatre barèmes par degré de parenté : six tranches de part nette et six taux chacun.
  - **Du 02/01/1969 au 01/01/1975** (loi n° 68-41, loi de finances pour 1969, article 14, JORT n° 55 du 31 décembre 1968, pp. 1371-1372) : tranches de 0 à 500, 500 à 1 000, 1 000 à 2 000 dinars, puis 2 000 à 6 000 et 6 000 à 12 000 pour les trois derniers degrés, 2 000 à 8 000 et 8 000 à 12 000 pour la ligne directe et les époux, enfin au-delà de 12 000. Taux : 7, 10, 11,5, 14,5, 18 et 23 % en ligne directe et entre époux ; 23 à 65 % entre frères et sœurs ; 47 à 94 % entre oncles à cousins germains ; 62 à 100 % au-delà du quatrième degré et entre non-parents.
  - **Du 02/01/1975 au 31/12/1983** (loi n° 74-101, loi de finances pour 1975, article 29, JORT n° 80 du 31 décembre 1974, p. 2916, édition arabe p. 3221) : tranches communes de 0 à 1 000, 1 000 à 2 000, 2 000 à 3 000, 3 000 à 9 000, 9 000 à 18 000 dinars et au-delà ; taux de 6, 8, 9, 12, 15 et 18 % en ligne directe et entre époux (le premier taux, illisible sur l'édition française tramée, est lu sur l'édition arabe) ; les trois autres barèmes inchangés par rapport à 1969.
  - **Dates.** Ni l'une ni l'autre loi ne fixe de date d'effet : exécutoires un jour franc après leur publication, les 2 janvier 1969 et 1975 (article 3 nouveau du décret du 27 janvier 1883, rédaction du décret du 13 septembre 1956).
  - **Série incomplète.** Les taux anciens du tableau de 1969 (décret n° 68-104 du 20 avril 1968) ne sont pas versés ; la note de chaque barème devient « états antérieurs à 1969 non versés ».
  - **Aucun résultat de calcul ne change.** Aucune formule ne lit ces paramètres ; seules les valeurs antérieures au 01/01/1984, qui étaient absentes, existent désormais. Le test `tests/test_droits_succession.py` remplace « rien avant 1984 » par « rien avant 1969 » et ajoute une table de cas aux bornes (1969-01-02, 1975-01-01, 1975-01-02, 1983-12-31).

## 0.136 - [#494](https://github.com/openfisca/openfisca-tunisia/pull/494)

* Évolution du système socio-fiscal.
* Périodes concernées : à partir du 02/01/1975.
* Zones impactées : `parameters/fiscalite_indirecte/droits_enregistrement/successions`.
* Détails :
  - **Verse le droit d'enregistrement sur les successions**, dans un nœud nouveau `fiscalite_indirecte/droits_enregistrement`, appelé à porter les autres droits d'enregistrement.
  - **Tarif** (`successions/tarif`) : quatre barèmes, un par degré de parenté — ligne directe et époux, frères et sœurs, oncles à cousins, au-delà du quatrième degré et non-parents. Du 01/01/1984 au 16/05/1993, six tranches de part nette, de 6 % à 85 % (loi de finances pour 1984, article 12) ; à partir du 17/05/1993, un taux unique de 5 %, 5 %, 25 % et 35 % (code des droits d'enregistrement et de timbre, article 20, numéro 16), les tranches 2 à 6 étant closes ; à partir du 17/08/1998, 2,5 % en ligne directe et entre époux (loi n° 98-73, article 8). Série incomplète : le tarif de 1975 n'est pas versé.
  - **Abattements** (`successions/abattement`) : 2 000 dinars par enfant, ascendant à charge ou conjoint, plafonnés à 12 000 dinars, à partir du 02/01/1975 (loi de finances pour 1975, article 30 ; repris par le code, article 51, I) ; 5 000 et 30 000 dinars à partir du 17/08/1998 (loi n° 98-73, article 9). Abattement supplémentaire par héritier handicapé : 4 000 dinars à partir du 17/05/1993 (code, article 51, II), 10 000 dinars à partir du 17/08/1998 (article 10).
  - **Habitation principale du défunt** : exonérée dans la limite de 1 000 m2 à partir du 17/05/1993 (code, article 53). **Frais funéraires** : forfait de 500 dinars à défaut de justification, à partir du 17/05/1993 (code, article 49).
  - **Dates.** Le code fixe sa date d'effet à sa promulgation (loi n° 93-53, article 2, I). Les lois de finances pour 1975 et 1984 sont exécutoires un jour franc après leur publication ; la loi n° 98-73, cinq jours après le dépôt du fascicule au siège du gouvernorat de Tunis, le 12 août 1998.
  - **Aucun résultat de calcul ne change.** Aucune formule ne lit ces paramètres. Un test nouveau, `tests/test_droits_succession.py`, lit les valeurs la veille et le jour de chaque date, les tranches du tarif, les références et les unités. Il est écrit en Python, parce qu'un test YAML ne porte que sur des variables.
  - Numéro de version 0.136, la 0.135 étant prise par la #493.

## 0.135 - [#493](https://github.com/openfisca/openfisca-tunisia/pull/493)

* Évolution du système socio-fiscal.
* Périodes concernées : à partir du 01/01/1995 ; paramètres nouveaux.
* Zones impactées : `parameters/impot_revenu/foncier/plus_value_immobiliere`.
* Détails :
  - **Verse la plus-value immobilière** : 6 feuilles nouvelles, 13 valeurs. Paramètres seulement : aucune formule ne les lit.
  - **`taux_avant_seuil`** et **`taux_apres_seuil`** : 10 % et 5 % au 17 août 1998 (loi n° 98-73, article premier, JORT n° 64 du 11 août 1998, p. 1736), 15 % et 10 % au 1er janvier 2013 (loi de finances pour 2013, article 47, paragraphes 2 et 3, p. 13 ; effet à l'article 79, p. 28). La loi n° 98-73 n'a pas de clause d'effet : elle est exécutoire cinq jours après le dépôt du fascicule au siège du gouvernorat de Tunis, le 12 août 1998 (loi n° 93-64, article 2).
  - **`duree_detention_seuil`** : 10 ans au 17 août 1998, 5 ans au 1er janvier 2013 (loi de finances pour 2013, article 47, paragraphe 1).
  - **`taux_retenue_source`** : 2,5 % du prix de cession déclaré au 1er janvier 1995 (loi de finances pour 1995, article 55, p. 2047 ; article 100, p. 2051) ; valeur identique au 1er janvier 2013, avec la loi de finances pour 2013 (article 46), qui récrit l'alinéa et étend la retenue aux droits sociaux des sociétés immobilières et aux fonds de commerce.
  - **`exclusion_logement.superficie_maximum`** : 1 000 m² au 17 août 1998 (loi n° 98-73, article 3, habitation principale) ; valeurs identiques au 1er janvier 2005 (loi de finances pour 2005, article 60 : un seul local, première cession) et au 1er janvier 2014 (loi de finances pour 2014, article 47), avec leur référence.
  - **`exclusion_logement.prix_cession_seuil`** : 500 000 dinars au 1er janvier 2023 (décret-loi n° 2022-79, article 43, édition arabe, p. 4068). L'exclusion vaut pour un prix strictement inférieur.
  - **Série à fenêtre.** Les deux taux et la durée portent la note « Série incomplète : états antérieurs à 1998 non versés. » : l'impôt de 1977, son barème de 1981, le taux unique de 15 % de 1990 et de 1993 ne sont pas versés. La retenue (instituée en 1995), la superficie (instituée en 1998) et le prix (institué en 2023) commencent à leur institution.
  - **Ce qui n'est pas versé** : le taux des biens hérités (5 % au 1er janvier 2005) ; le minimum d'impôt de 2,5 % du prix (1995 à 1998) ; les taux de 25 % et 50 % des lots domaniaux.
  - Un test nouveau, `tests/test_plus_value_immobiliere.py`, lit chaque feuille la veille et le jour de chaque date et contrôle références, notes et unités. Il est écrit en Python, parce qu'un test YAML ne porte que sur des variables.

## 0.134 - [#492](https://github.com/openfisca/openfisca-tunisia/pull/492)

* Évolution du système socio-fiscal.
* Périodes concernées : à partir du 01/01/1997 ; paramètres nouveaux.
* Zones impactées : `parameters/fiscalite_locale`.
* Détails :
  - **Achève le versement de la fiscalité locale** : 27 feuilles nouvelles, 30 valeurs et 5 clôtures, plus une valeur ajoutée à une feuille existante. Paramètres seulement : aucune formule ne les lit.
  - **`taxe_immeubles_batis.penalite_retard`** : `taux_mensuel`, 1,25 % par mois au 1er janvier 1997 (code, article 19), 1 % au 1er janvier 2002 (loi de finances pour 2002, article 87), 0,75 % au 1er janvier 2007 (loi de finances pour 2007, article 54), 1,25 % au 1er janvier 2023 (loi de finances pour 2023, article 59, paragraphe 7) ; `plafond_part_principal`, 1 depuis le 1er janvier 2022 (loi de finances pour 2022, article 68 : les pénalités « ne doivent pas excéder le montant de la créance en principal »). Le texte de 2022 ne touche pas au taux : aucune valeur n'est portée sur le taux à cette date. La pénalité vaut aussi pour la taxe sur les terrains non bâtis (article 34).
  - **`taxe_immeubles_batis.degrevement_partiel`** : 25 % de la taxe pour un immeuble inoccupé une année, du 1er janvier 1997 au 31 décembre 2002 ; valeur vide au 1er janvier 2003 (loi de finances pour 2003, article 77). Le dégrèvement total, que le code énonce sans taux ni seuil, n'est pas versé.
  - **`contribution_fonds_amelioration_habitat.taux`** : 4 % de l'assiette de la taxe sur les immeubles bâtis, immeubles d'habitation, depuis le 1er janvier 2005 (loi de finances pour 2005, article 13). Le prélèvement antérieur, régi par le décret beylical du 23 août 1956, n'est pas versé : son taux n'est pas établi.
  - **`taxe_spectacles`** : `part_recettes_previsionnelles` (50 %, article 48) et `taux` (6 %, article 49) au 1er janvier 1997 ; `prix_entree_exonere_maximum`, 5 dinars au 7 avril 1997 (décret n° 97-530, exécutoire cinq jours après le dépôt du 2 avril 1997).
  - **`contribution_riverains`** : `reduction_maximale`, 50 % du 1er janvier 1997 au 31 juillet 2002, valeur vide au 1er août 2002 — la loi n° 2002-76 (article 3, exécutoire cinq jours après le dépôt du 27 juillet 2002) remplace la réduction par un dégrèvement total ; `avance.minimum` et `avance.maximum`, 10 % et 30 % (article 59), bornes entre lesquelles la collectivité fixe le taux.
  - **`droit_licence`** : `tarif_annuel.categorie_1` à `categorie_3`, 25, 150 et 300 dinars au 13 mars 1997 (décret n° 97-434) ; `retenue_budget_etat`, 10 % (article 62).
  - **`contribution_parkings`** : `bareme_1997`, trois montants par place selon la population (100, 250, 500 dinars ; article 90 du code), clos au 1er janvier 2003 ; `bareme_2003`, neuf montants par place selon la part des places manquantes et la population (250 / 500 / 1 000 ; 375 / 750 / 1 500 ; 565 / 1 125 / 2 250 dinars ; loi de finances pour 2003, article 79). Le montant de 565 dinars, là où la progression des autres tranches donnerait 562,500, est celui des deux éditions du Journal officiel.
  - **`taxe_etablissements.part_impot_auto_entrepreneur`** : 20 % de l'impôt sur le revenu compris dans la contribution unique de l'auto-entrepreneur, depuis le 1er janvier 2023 (loi de finances pour 2023, article 52, paragraphe 3). Avant 2023, le décret-loi n° 2020-33 dispensait l'auto-entrepreneur de la taxe (article 9 initial) : aucune valeur.
  - **`taxe_etablissements.seuil_affectation_excedent`** : une valeur identique (100 000 dinars) est ajoutée au 1er janvier 2021, avec la référence de la loi de finances pour 2021 (article 13), qui affecte l'excédent au fonds d'appui à la décentralisation et supprime le fonds de coopération. La lecture du paramètre ne change à aucune date.
  - **`taxe_hoteliere.part_affectee_fonds`** : valeur et date inchangées ; la description, la note et la documentation sont corrigées après lecture de la loi n° 92-122 (articles 38 et 39). Le fonds y est nommé « Fonds de Protection des zones touristiques », et la part de 50 % ne porte que sur la taxe acquittée par les hôtels des zones touristiques municipales, et non sur tout le produit de la taxe.
  - **Ce qui n'est pas versé** : les taxes et redevances du chapitre VIII autres que les parkings, dont les tarifs sont fixés par décret (n° 98-1428, puis n° 2016-805) ou par arrêté de la collectivité ; les pénalités autres que la pénalité de retard ; les forfaits qui « comprennent » la taxe sur les établissements sans en chiffrer la part.
  - **Dates.** Une date énoncée par le texte est reprise telle quelle. Les décrets n° 97-434 et n° 97-530 et la loi n° 2002-76 n'en énoncent pas : ils sont datés du jour où ils deviennent exécutoires, le calcul étant dans la note.
  - **Ce qui a été lu.** À l'image, dans l'édition française : chaque taux et chaque montant versé du code de 1997 (articles 6, 19, 48, 49, 53, 59, 62 et 90), les articles 87 (2002), 77 et 79 (2003), 13 (2005) et 54 (2007) des lois de finances, le montant de 100 000 dinars de la loi de finances pour 2021, le tarif du droit de licence, le prix d'entrée du décret n° 97-530, l'article 3 de la loi n° 2002-76, les articles 38 et 39 de la loi n° 92-122 ; dans l'édition arabe : les deux passages de la loi de finances pour 2023 et le troisième cas du barème des parkings de 2003. Sur la couche texte seulement : l'article 68 de la loi de finances pour 2022, qui ne porte pas de nombre, et les clauses d'effet. Chaque note dit l'édition lue et ce qui ne l'a pas été.
  - **Effet sur les calculs.** Aucun. `tests/test_fiscalite_locale.py` est étendu aux 27 feuilles nouvelles (forme et ordre des nœuds, comptes, lecture la veille et le jour de chaque date, les cinq clôtures, références, unités, pénalité de retard, barèmes des parkings).
  - Aucun chemin de paramètre existant ne change, aucune unité nouvelle : cinq nœuds s'ajoutent sous `fiscalite_locale`, deux sous `taxe_immeubles_batis`, une feuille sous `taxe_etablissements`.

## 0.133 - [#491](https://github.com/openfisca/openfisca-tunisia/pull/491)

* Évolution du système socio-fiscal.
* Périodes concernées : à partir du 01/01/1997 ; paramètres nouveaux.
* Zones impactées : `parameters/fiscalite_locale/taxe_etablissements`, `parameters/fiscalite_locale/taxe_hoteliere`.
* Détails :
  - **Verse les chapitres III et IV du code de la fiscalité locale** — taxe sur les établissements à caractère industriel, commercial ou professionnel, et taxe hôtelière —, que la version 0.125 avait laissés dehors : 26 feuilles, 60 valeurs et 3 clôtures, toutes à partir du code de 1997. Rien n'est versé pour les lois du 14 mai 1975.
  - **`taxe_etablissements.taux`**, une feuille par assiette : `chiffre_affaires_brut_local` (0,2 %, du 1er janvier 1997 au 31 décembre 2013), `chiffre_affaires_brut` (0,2 % depuis le 1er janvier 2014), `exportation_et_non_residents` (0,1 % depuis le 1er janvier 2014), `produits_prix_homologues` (0,1 % depuis le 1er janvier 2013, marge brute d'au plus 6 %), `impot_regime_1997` (25 % de l'impôt, du 1er janvier 1997 au 31 décembre 2012) et `impot_regime_2013` (25 % de l'impôt depuis le 1er janvier 2013).
  - **Pourquoi deux feuilles pour un taux qui ne change pas.** Ni le 0,2 % ni le 25 % ne changent ; ce sont l'assiette (le mot « local », supprimé par la loi de finances pour 2014) et la liste des redevables taxés sur leur impôt (remplacée par la loi de finances pour 2013) qui changent. Chaque régime qui cesse est clos par une valeur vide à sa date de fin, avec la référence du texte qui y met fin ; la feuille suivante commence à cette date.
  - **`taxe_etablissements.minimum`** : la « taxe par mètre carré de référence », en dinars par mètre carré couvert, `categorie_1` à `categorie_4` puis `taux_8`, `taux_10`, `taux_12`, `taux_14` — seize montants par décret, 48 valeurs : décret n° 97-433 (13 mars 1997), décret n° 2007-1187 (1er janvier 2008), décret gouvernemental n° 2017-395 (1er janvier 2017). Les catégories sont des catégories d'usage (administratif ou commercial, structure légère industrielle, béton industriel, industriel de plus de 5 000 m²), et non les catégories de superficie de la taxe sur les immeubles bâtis ; les colonnes sont les quatre taux de cette dernière. La documentation du nœud dit la correspondance.
  - **`taxe_etablissements.maximum`**, en dinars par année : 50 000 (13 mars 1997, décret n° 97-435), 60 000 (26 juin 2003, décret n° 2003-1345), 100 000 (1er janvier 2007, décret n° 2006-3360), puis valeur vide au 1er janvier 2012 (loi de finances complémentaire pour 2012, article 50, qui supprime le paragraphe III de l'article 38). Le décret de 1997 écrit « par année », ceux de 2003 et de 2006 « montant maximum annuel » ; le code de 1997, lui, ne dit pas la période.
  - **`taxe_etablissements.seuil_affectation_excedent`** : 100 000 dinars par année et par établissement depuis le 1er janvier 2013 (loi de finances pour 2013, article 14), au-delà desquels le produit va à un fonds. Le changement de fonds au 1er janvier 2021 (loi de finances pour 2021, article 13) est dit dans la documentation, sans valeur nouvelle.
  - **`taxe_hoteliere.taux`** (2 % du chiffre d'affaires brut global, code, articles 42 et 43) et **`taxe_hoteliere.part_affectee_fonds`** (la moitié du produit, loi de finances pour 1997, article 53), tous deux au 1er janvier 1997. La part affectée au fonds avant 1997 n'est pas versée.
  - **Dates.** Une date énoncée par le texte est reprise telle quelle. Les décrets n° 97-433, 97-435 et 2003-1345 n'en énoncent pas : ils sont datés du jour où ils deviennent exécutoires, cinq jours après le dépôt du fascicule (8 mars 1997, 21 juin 2003), le calcul étant dans la note. Entre le 1er janvier et le 12 mars 1997, le code est en vigueur sans minimum ni maximum fixés.
  - **Ce qui a été lu.** Les 48 montants du minimum : à l'image dans les deux éditions, recoupés avec la couche texte française. Les trois décrets du maximum : édition française à l'image. Les lois (code, lois de finances) : couche texte de l'édition française. Chaque note dit l'édition lue et ce qui ne l'a pas été.
  - **Effet sur les calculs.** Aucun : aucune formule ne lit ces paramètres. `tests/test_fiscalite_locale.py` est étendu aux 26 feuilles (forme et ordre des nœuds, comptes, lecture la veille et le jour de chaque date, les trois clôtures, références, unités, barèmes croissants d'un décret au suivant) ; le test qui énumérait les feuilles de `fiscalite_locale` les attend en plus des 20 existantes.
  - Aucun chemin de paramètre existant ne change, aucune unité nouvelle : deux nœuds s'ajoutent sous `fiscalite_locale`, dont l'`index.yaml` est mis à jour.

## 0.132 - [#460](https://github.com/openfisca/openfisca-tunisia/pull/460)

* Évolution du système socio-fiscal.
* Périodes concernées : droits ouverts à partir du 01/07/1994.
* Zones impactées : `openfisca_tunisia_pension/regimes/rsna`, `openfisca_tunisia_pension/variables/rsna`.
* Détails :
  - **Le salaire de référence du régime des salariés non agricoles est actualisé.** L'article 18 du décret n° 74-499, dans la rédaction du décret n° 94-1429 (JORT n° 52 du 5 juillet 1994, p. 1141), prévoit que les salaires « sont actualisés selon un barème fixé annuellement par arrêté du ministre des affaires sociales ». Chaque salaire est désormais multiplié par le coefficient de son année au barème applicable à la date d'ouverture du droit (`retraite/rsna/salaire_reference/actualisation`, versé par la 0.95 et la 0.112). Jusqu'ici, la moyenne portait sur les salaires nominaux.
  - **La fenêtre monte de cinq à dix ans.** Cinq années pour les droits ouverts à compter du 1er juillet 1994, sept à compter du 1er juillet 1995, dix à compter du 1er juillet 1996 : ce sont les trois tirets de l'article 18 nouveau, déjà versés dans `retraite/rsna/salaire_reference/duree_mois`. La formule retenait dix années dès 1994.
  - **Les dernières années, et non les meilleures.** L'article 18 nouveau retient « les cinq [sept, dix] dernières années », et l'article 19 nouveau les mois validés « dans leur ordre chronologique », sans compter les périodes sans activité assujettie. La formule prend donc, en remontant, les dernières années de salaire non nul, là où elle prenait les dix plus élevées des quarante dernières. Avec l'actualisation, l'ancienne règle aurait retenu, pour une carrière à salaire nominal constant, les années les plus anciennes, dont les coefficients sont les plus forts. Si l'assuré compte moins d'années que la fenêtre, la moyenne se fait sur celles-ci (article 18, alinéa 2). Cela règle, pour ce seul régime, une partie du ticket openfisca-tunisia-pension#24.
  - **L'année d'ouverture du droit ne compte plus.** L'article 19 nouveau retient les mois « écoulés à la date du 1er janvier de l'année » d'ouverture du droit, et chaque barème donne le coefficient 1 aux salaires de l'année qui précède. La formule comptait l'année d'ouverture elle-même.
  - **La date d'ouverture départage les semestres.** Les variables annuelles lisent leurs paramètres au 1er janvier : la fenêtre de sept ans aurait valu en 1996, celle de dix ans en 1997, et l'exercice 1994 relevait tout entier de la rédaction de 1990, qui s'arrête sur une erreur. La date retenue est désormais la date de liquidation (`rsna_liquidation_date`) quand elle tombe dans l'exercice, le 1er janvier de l'exercice sinon. Un droit ouvert entre le 1er juillet et le 31 décembre 1994 est calculé selon la rédaction de 1994 ; avant le 1er juillet, l'erreur explicite de la rédaction de 1990 demeure.
  - **Pas de barème, pas de calcul.** Aucun arrêté d'actualisation n'est identifié pour 2025 ni pour 2026. Pour un droit ouvert à partir du 1er janvier 2025, le calcul s'arrête sur une `ParameterNotFoundError` qui nomme le coefficient manquant, plutôt que de réemployer le barème de 2024.
  - **Résultats qui changent**, parce que la nouvelle valeur est celle du texte :
    - `tests_pension/formulas/rsna/pension.yaml`, salaire constant de 12 000 D, droit ouvert en 2011 : le salaire de référence passe de 12 000 D à 12 000 × 11,88322 / 10 = 14 259,86 D (années 2001 à 2010, barème de 2011), et la pension de 5 400 D à 6 416,94 D (45 %) ;
    - `tests_pension/formulas/rsna/salaire_de_reference.yaml`, les deux cas « résultat inchangé » de 1995 et de 2011 sont remplacés : le premier comptait l'année d'ouverture et dix années au lieu de cinq, le second ne connaissait pas l'actualisation ;
    - `tests_pension/formulas/test_salaire_reference_rsna_1990.py`, exercice 1995 à salaire constant de 12 000 D : 13 249,99 D au lieu de 12 000 D (cinq années actualisées par le barème de 1995).
  - **Tests nouveaux**, aux bornes : droit ouvert le 15 septembre 1994 (cinq ans, barème de 1994) ; les 30 juin et 1er juillet 1995 (cinq puis sept ans) ; les 30 juin et 1er juillet 1996 (sept puis dix ans) ; 1995 sans date de liquidation ; 2024 avec les coefficients de l'arrêté du 16 juillet 2024, une carrière avec deux années sans salaire, une carrière de trois ans, et une carrière dont les meilleurs salaires sont anciens. Les coefficients sont recopiés en clair dans les tests. Les erreurs attendues — droit ouvert le 30 juin 1994, droits ouverts en 2025 — sont testées en Python dans `tests_pension/formulas/test_salaire_reference_rsna_1994.py`, un test YAML ne sachant pas attendre une exception.
  - Le plafonnement des salaires à six fois le SMIG, prévu par le même article, n'est toujours pas appliqué.
  - Aucune variable ni aucun paramètre n'est ajouté, renommé ou déplacé.
## 0.131 - [#455](https://github.com/openfisca/openfisca-tunisia/pull/455)

* Évolution du système socio-fiscal.
* Périodes concernées : à partir du 01/01/1981.
* Zones impactées : `openfisca_tunisia_pension/variables/survivants`.
* Détails :
  - **Le système des pensions calcule les pensions de survivants du régime des salariés agricoles.** Les paramètres `retraite.rsa.survivants` (#446) n'étaient lus par aucune formule. Loi n° 81-6, articles 60 à 69, en vigueur le 1er janvier 1981 : conjoint à la moitié de la pension du défunt (article 62) ; orphelin au cinquième, aux trois dixièmes s'il est orphelin de père et de mère (article 65) ; total plafonné à la pension du défunt, les pensions d'orphelins étant réduites (article 69).
  - **Remariage** (article 63) : jusqu'au 3 août 1996, il supprime la pension du conjoint ; depuis le 4 août 1996 (loi n° 96-66), il ne la suspend que s'il intervient avant 55 ans (`retraite.rsa.survivants.age_remariage_suspensif`, jusqu'ici lu par aucune formule).
  - Nouvelles variables : `rsa_pension_reference_deces` (entrée), `conjoint_survivant_remarie` et `age_remariage_conjoint_survivant` (entrées, neutres par défaut), `rsa_taux_reversion`, `rsa_pension_de_reversion`, `rsa_pension_orphelins_totale`. La somme des taux d'orphelins est désormais commune au RSNA et au RSA ; le RSNA est inchangé.
  - Tests : `tests_pension/formulas/rsa/survivants.yaml`, dix cas. Aucun test existant ne change.

## 0.130 - [#454](https://github.com/openfisca/openfisca-tunisia/pull/454)

* Évolution du système socio-fiscal.
* Périodes concernées : à partir du 01/04/1961.
* Zones impactées : `variables/prestations/contributives/prestations_familiales`, `parameters/prestations/contributives/prestations_familiales/af/age_limite`.
* Détails :
  - **Les allocations familiales se calculent.** La variable `af` ne se calculait pour aucune période : `prestations_familiales_enfant_a_charge` levait `NameError` (`age_individu`, `salaire_individu`, `smig_48h_mensuel` jamais définis), `af` lisait `parameters.af.taux` sans instant et par un chemin invalide, et `af_nbenf` appliquait un plancher de trois enfants (`max_(…, 3)`). La formule suit désormais les articles 52 à 65 de la loi n° 60-30 et leurs modificatifs.
  - **Montant** (article 61) : pourcentage, par enfant, de la rémunération trimestrielle (assiette des cotisations, article 42) plafonnée ; 15 % pour chaque enfant et 52,500 D au 1er avril 1961 ; 18 / 16 / 14 / 12 % et 72 D au 1er janvier 1976 (loi n° 75-82) ; 122 D au 1er mai 1986 (loi n° 86-75) ; trois rangs au 1er janvier 1989 (loi n° 88-38). Le montant trimestriel est réparti par tiers entre les mois du trimestre, chacun au droit en vigueur le premier du mois (`af_mensuelle`) ; `af`, annuelle, additionne les douze tiers. Lorsque les deux parents ouvrent droit, l'allocation la plus élevée est servie (article 55). L'arrondi à deux décimales, sans texte, est retiré.
  - **Enfants** : limites d'âge de l'article 54 versées comme paramètres datés sous `af/age_limite` (14, 16, 18 et 20 ans en 1961 ; 16, 18 et 21 ans depuis le 4 août 1996, loi n° 96-65, exécutoire cinq jours après le dépôt du 30 juillet 1996) ; rang dans l'ordre de primogéniture, calculé dans le ménage et saisissable (`af_rang_enfant`) ; nombre maximal de rangs utiles (article 52) ; enfant infirme ou handicapé servi quel que soit son rang depuis la loi n° 96-65.
  - **Droits maintenus** : une entrée `af_droit_acquis` (par défaut faux) couvre les articles 127 et 128 de la loi n° 60-30 et l'article 5 de la loi n° 88-38 ; l'enfant servi au-delà du nombre maximal reçoit le taux du quatrième rang (au 31 décembre 1988 depuis 1989).
  - **Régime agricole amélioré** : ses salariés ouvrent droit depuis le 1er octobre 1989 (loi n° 89-73, articles 91 et 92).
  - Nouvelles variables : `af_scolarite_enfant`, `af_apprenti_remuneration_sous_plafond`, `af_fille_remplacant_mere`, `af_enfant_infirme`, `af_droit_acquis`, `af_rang_enfant`, `af_enfant_ouvrant_droit`, `af_remuneration_trimestrielle`, `af_mensuelle`. `af_nbenf` devient mensuelle et entière ; `majoration_salaire_unique` la lit au premier mois de l'année.
  - Tests : `tests/formulas/prestations/contributives/allocations_familiales.yaml`, 25 cas aux bornes de 1961, 1975-1976, 1986, 1988-1989 et 1995-1997, valeurs écrites depuis les taux et les plafonds. Aucun test existant ne change.
## 0.129 - [#490](https://github.com/openfisca/openfisca-tunisia/pull/490)

* Évolution du système socio-fiscal.
* Périodes concernées : du 01/01/1975 au 31/05/1993 ; paramètres nouveaux.
* Zones impactées : `parameters/marche_travail/conventions_collectives/assurances`.
* Détails :
  - **Verse, dans deux nœuds à part, les grilles de la convention collective des assurances antérieures au 1er juin 1993**, que la version 0.126 avait laissées dehors : 1 787 valeurs, en dinars par mois, sur sept grilles.
  - **`assurances.salaire_base_avant_1993`**, frère de `salaire_base` et de même forme (`echelle_1` à `echelle_21` et `echelle_exceptionnelle`, puis `echelon_1` à `echelon_12`) : les grilles du 1er janvier 1975 (convention ; 21 échelles, 252 valeurs), du 1er janvier 1983 (convention révisée ; 263 valeurs), du 1er janvier 1989 (avenant n° 1 ; 216 valeurs), du 1er juin 1990 (avenant n° 2, grille n° 2 ; 264 valeurs), du 1er juin 1991 et du 1er juin 1992 (avenant n° 2 ; 264 valeurs chacune), soit 1 523 valeurs. La ligne « Exceptionnel » commence en 1983 : la grille de 1975 ne la porte pas.
  - **Pourquoi à part.** Les grilles du 1er juin 1993 et suivantes comprennent l'indemnité complémentaire provisoire ; aucune des grilles antérieures ne dit la comprendre — celles de 1989 à 1992 portent une note de bas de grille qui l'exclut, celle de 1983 n'en porte aucune mention, celle de 1975 est antérieure aux décrets n° 81-437 et n° 82-501. Les deux séries ne mesurent pas la même grandeur : **chaque case de `salaire_base_avant_1993` porte une valeur vide au 1er juin 1993**, avec une note qui renvoie à `salaire_base`, et rien ne s'y lit au-delà du 31 mai 1993.
  - **`assurances.salaire_base_avant_1993_grille_1_de_1990`** : l'avenant n° 2 publie deux grilles au 1er juin 1990, et un paramètre n'a qu'une valeur par date. La grille n° 2 (entreprises ayant servi les augmentations des circulaires du Premier ministre n° 31 et n° 84 de 1988 et du décret n° 88-1889), que prolongent les grilles de 1991 et de 1992, est la valeur du nœud principal ; la grille n° 1 (« entreprises ayant appliqué l'avenant n° 1 ») a son nœud, de même forme : 264 valeurs au 1er juin 1990, une valeur vide au 1er juin 1991, date à laquelle une seule grille s'applique à toutes les entreprises.
  - **49 cases illisibles, sans valeur** : 48 dans la grille de 1989 (télécopie dégradée reproduite par les deux éditions), dont toute l'échelle 1, et l'échelle 6, échelon 5, dans celle de 1983. Elles portent une valeur vide à leur date, la note en dit la raison, rien n'est déduit ni reporté. 21 cases n'ont qu'une lecture, sans recoupement (8 de 1983, 13 de 1989) : leur note le dit.
  - **Échelle 16, échelon 12, de 1990 à 1992** : les deux éditions du journal divergent ; la valeur de l'édition française est retenue (407,658 pour la grille n° 1 ; 422,393 ; 448,400 ; 474,407), et la note dit que l'édition arabe imprime 14,175 de moins. **1975, échelle 4 (IV, catégorie F), échelon 9** : valeur du rectificatif (103,680 ; JORT n° 80 du 21 décembre 1976, p. 3083), la note cite la valeur imprimée d'origine (109,680).
  - **Ces grilles ne forment pas une suite continue** : aucune grille n'est lue entre 1975 et 1983, et un protocole du 8 juin 1984 sur les salaires, que vise l'avenant n° 1, n'est pas lu. La documentation des nœuds le dit ; une valeur s'y lit jusqu'à la veille de la date suivante sans qu'il soit établi qu'elle ait valu tout ce temps.
  - **Aucune lecture de `salaire_base` ne change** : ses 308 cases rendent les mêmes valeurs à toutes leurs dates. La documentation des nœuds `conventions_collectives`, `assurances` et `assurances.salaire_base` renvoie aux deux nœuds nouveaux.
  - **Effet sur les calculs.** Aucun : aucune formule ne lit ces paramètres. `tests/test_conventions_collectives.py` est étendu aux 528 cases nouvelles (forme, comptes par grille, clôtures de 1991 et 1993, les deux grilles de 1990, réserves dites dans les notes, grilles croissantes) ; le test qui affirmait que `assurances` n'a qu'un enfant, `salaire_base`, en attend trois.
  - Aucun chemin de paramètre existant ne change : deux nœuds s'ajoutent.

## 0.128 - [#489](https://github.com/openfisca/openfisca-tunisia/pull/489)

* Évolution du système socio-fiscal.
* Périodes concernées : à partir du 01/05/1994 (colonne de stage et échelons 1 à 16) et du 01/05/1999 (échelons 17 à 20) ; paramètres nouveaux.
* Zones impactées : `parameters/marche_travail/conventions_collectives/textile`.
* Détails :
  - **Verse en entier la grille des salaires mensuels de base de la convention collective du textile** (agents payés au mois), nœud nouveau `textile.salaire_base.agents_payes_au_mois` : dix-huit lignes — `categorie_1a`, `categorie_1b`, `categorie_2` à `categorie_17` —, chacune avec sa colonne de stage `stage` et ses échelons `echelon_1` à `echelon_20`, soit 378 cases ; 10 853 valeurs, en dinars par mois, et 127 cases illisibles.
  - **Trente dates d'effet, du 1er mai 1994 (avenant n° 5) au 1er janvier 2026 (avenant n° 18)**, les mêmes que la grille horaire. Chaque valeur porte à sa date l'avenant et son arrêté d'agrément, le fascicule du *Journal officiel*, la page de la grille mensuelle et l'édition lue.
  - **La colonne de stage est nommée `stage`, et non `echelon_0`.** Dans cette grille la confirmation est l'échelon 1, et la colonne qui la précède est celle du stage ; dans la grille horaire, l'échelon 0 est celui de la confirmation. Le nom évite de confondre les deux.
  - **Les échelons 17 à 20 commencent le 1er mai 1999**, date d'effet de la première grille qui les porte (avenant n° 7) : ils n'ont aucune valeur antérieure.
  - **Une case illisible n'a pas de valeur.** 127 cases portent une valeur vide à leur date : une au 1er mai 1994, 42 au 1er mai 1999 et 30 au 1er mai 2000 (lignes imprimées pâles), 18 à chacun des 1er mai 2002, 2003 et 2004 (l'échelon 18 des dix-huit lignes, sous une bande blanche de la numérisation). La note de la date dit « case illisible sur le fascicule » et la cause ; aucune valeur n'est déduite ni reportée, et la lecture ne rend rien jusqu'à la première grille où la case est lue.
  - **Six cases lues sans contrôle croisé** (la même case est illisible aux dates voisines) le disent dans leur note.
  - **Le 1er janvier 2026 porte la valeur de la grille de l'avenant n° 18**, comme dans la grille horaire.
  - **La grille horaire ne change pas** : ses sept fichiers sont intacts, octet pour octet. Aucune valeur existante n'est modifiée.
  - La documentation de `textile.salaire_base` dit désormais que les deux grilles sont versées en entier et que leurs colonnes ne se numérotent pas de la même façon.
  - **Effet sur les calculs.** Aucun résultat ne change. `tests/test_conventions_collectives.py` est étendu aux 378 cases : nombre de dates et de dates sans valeur par case, références, unité, 10 853 valeurs, liste exacte des 127 cases illisibles et leur raison, les six cases sans contrôle croisé, grille croissante à chaque date, colonne de stage égale à l'échelon 1 jusqu'en 2007 et inférieure depuis 2008.
  - Aucun chemin de paramètre existant ne change : un nœud s'ajoute.

## 0.127 - [#488](https://github.com/openfisca/openfisca-tunisia/pull/488)

* Évolution du système socio-fiscal.
* Périodes concernées : à partir du 01/05/1996 (grille mensuelle, et lignes de la grille horaire) et du 01/05/2008 (niveaux I et II de l'ouvrier hautement qualifié) ; paramètres nouveaux.
* Zones impactées : `parameters/marche_travail/conventions_collectives/batiment`.
* Détails :
  - **Verse en entier la grille des salaires horaires du personnel occasionnel de la convention collective du bâtiment et des travaux publics**, dont seules deux lignes étaient versées (`manoeuvre_ordinaire`, `chef_equipe_3e_degre`). Sous `batiment.salaire_base.personnel_occasionnel`, neuf lignes nouvelles : `manoeuvre_specialise`, `aide_ouvrier`, `ouvrier_qualifie_1re_categorie`, `ouvrier_qualifie_2e_categorie`, `ouvrier_hautement_qualifie`, `ouvrier_hautement_qualifie_1`, `ouvrier_hautement_qualifie_2`, `chef_equipe_1er_degre`, `chef_equipe_2e_degre`. Vingt-six dates d'effet, du 1er mai 1996 (avenant n° 5) au 1er janvier 2024 (avenant n° 16) ; 248 valeurs, en dinars par heure, aucune case illisible.
  - **L'ouvrier hautement qualifié change de forme le 1er mai 2008** (avenant n° 9) : la ligne unique `ouvrier_hautement_qualifie` vaut du 1er mai 1996 au 30 avril 2008 et porte une valeur vide au 1er mai 2008 ; les niveaux I et II (`ouvrier_hautement_qualifie_1`, `ouvrier_hautement_qualifie_2`) commencent à cette date, sans valeur antérieure. La ligne unique ne se prolonge dans aucun des deux.
  - **Verse en entier la grille des salaires mensuels du personnel administratif et technique**, nœud nouveau `batiment.salaire_base.personnel_administratif_technique` : dix-neuf catégories (`categorie_1` à `categorie_19`), onze échelons chacune (`echelon_1` à `echelon_11`), soit 209 cases aux mêmes vingt-six dates ; 5 418 valeurs, en dinars par mois, et seize cases illisibles.
  - **Une case illisible n'a pas de valeur.** Seize cases de la grille mensuelle portent une valeur vide à leur date (sept au 1er mai 1996, cinq au 1er mai 1998, une à chacun des 1er mai 2001, 2002, 2003 et 2004) : la note de la date dit « case illisible sur le fascicule » et la cause ; aucune valeur n'est déduite ni reportée, la lecture ne rend rien jusqu'à la grille suivante.
  - **Les trois grilles de l'avenant n° 16** (1er décembre 2021, 1er janvier 2023, 1er janvier 2024) sont lues sur la reproduction d'un site tiers, le fascicule n° 132 de 2022 n'étant pas servi par pist.tn : la note de chaque valeur le dit et ne donne pas de lien, comme le faisaient déjà les deux lignes versées.
  - **Chaque case en cours porte une valeur vide au 1er janvier 2026**, comme les deux lignes déjà versées : le décret n° 2026-68 relève de 5 % les dernières grilles annexées, et aucun texte ne publie de grille du bâtiment qui en résulte.
  - **Les deux lignes déjà versées ne changent pas** : leurs fichiers sortent identiques, octet pour octet. Aucune valeur existante n'est modifiée.
  - La documentation des nœuds du bâtiment dit désormais que les deux grilles sont versées en entier ; celle de la grille horaire dit que l'ouvrier hautement qualifié n'a qu'une ligne du 1er mai 1996 au 1er mai 2007 (elle disait « de 1999 à 2007 »).
  - **Effet sur les calculs.** Aucun résultat ne change. `tests/test_conventions_collectives.py` est étendu aux 220 cases du bâtiment : nombre de dates et de dates sans valeur par case, références, unité (par heure ou par mois selon la grille), 248 et 5 418 valeurs, cases illisibles et leur raison, reproduction de l'avenant n° 16, grilles croissantes à chaque date.
  - Aucun chemin de paramètre existant ne change : seuls des frères s'ajoutent.

## 0.126 - [#487](https://github.com/openfisca/openfisca-tunisia/pull/487)

* Évolution du système socio-fiscal.
* Périodes concernées : à partir du 01/06/1993 (échelons 1 à 12) et du 01/06/1999 (échelons 13 et 14) ; paramètres nouveaux.
* Zones impactées : `parameters/marche_travail/conventions_collectives/assurances`.
* Détails :
  - **Verse en entier la grille des salaires mensuels de base de la convention collective des assurances**, dont seules quatre cases étaient versées (`echelle_1.echelon_1`, `echelle_21.echelon_12`, `echelon_13` et `echelon_14`). Sous `assurances.salaire_base` : vingt-deux lignes — `echelle_1` à `echelle_21`, et `echelle_exceptionnelle` pour la ligne que les grilles intitulent « Exceptionnel », rangée comme sur la grille entre `echelle_3` et `echelle_4` —, chacune avec ses échelons `echelon_1` à `echelon_14`, soit 308 cases et 8 359 valeurs, en dinars par mois. Vingt fichiers nouveaux ; les deux fichiers existants reçoivent leurs autres échelons.
  - **Vingt-huit dates d'effet, du 1er juin 1993 (avenant n° 3) au 1er juin 2021 (avenant n° 15)**, chacune étant la date que la grille énonce. Chaque valeur porte à sa date l'avenant et son arrêté d'agrément, le fascicule du *Journal officiel*, la page et l'édition lue, comme les quatre cases déjà versées.
  - **La série commence au 1er juin 1993, comme les cases déjà versées.** Les grilles de 1983 à 1992 ne comprennent pas l'indemnité complémentaire provisoire, que les grilles comprennent depuis le 1er juin 1993 : elles ne mesurent pas la même grandeur, et ne sont pas versées, non plus que la grille de 1975. Les deux grilles du 1er juin 1990 restent donc hors du modèle.
  - **Les échelons 13 et 14 commencent le 1er juin 1999**, date à laquelle l'avenant n° 5 les crée : ils n'ont aucune valeur antérieure. Les échelons 1 à 12 ont vingt-huit dates de grille, les échelons 13 et 14 vingt-deux.
  - **Une case illisible n'a pas de valeur** : `echelle_4.echelon_1` porte une valeur vide au 1er juin 1996 (partie entière effacée sur la numérisation, JORT n° 60 du 26 juillet 1996, édition arabe, p. 1755). La note de la date en dit la raison ; aucune valeur n'est déduite ni reportée, une lecture entre le 1er juin 1996 et le 31 mai 1997 ne rend rien, et la valeur reprend à la grille du 1er juin 1997.
  - **Chaque case porte une valeur vide au 1er janvier 2026**, comme les quatre cases déjà versées : le décret n° 2026-68 relève de 5 % les dernières grilles annexées, et aucun texte ne publie de grille des assurances qui en résulte.
  - **Les quatre cases déjà versées ne changent pas** : leurs blocs sortent identiques, octet pour octet. Aucune valeur existante n'est modifiée.
  - La documentation des nœuds des assurances dit désormais que la grille est versée en entier, décrit la ligne « Exceptionnel » et nomme la case illisible ; celle de `conventions_collectives` dit qu'une case illisible porte une valeur vide.
  - **Effet sur les calculs.** Aucun résultat ne change. `tests/test_conventions_collectives.py`, qui affirmait que seules quatre cases des assurances existaient, est mis à jour : il énumère les 308 cases, leur nombre de dates, leurs références et leur unité, compte 8 359 valeurs, vérifie que la case illisible ne rend rien et dit sa raison, et que la grille est croissante par échelon et par ligne à chaque date.
  - Aucun chemin de paramètre existant ne change : seuls des frères s'ajoutent.

## 0.125 - [#485](https://github.com/openfisca/openfisca-tunisia/pull/485)

* Évolution du système socio-fiscal.
* Périodes concernées : à partir du 01/01/1997 (assiette, taux et seuils fixés par le code de la fiscalité locale) et du 13/03/1997 (prix de référence et tarif par mètre carré fixés par décret) ; paramètres nouveaux.
* Zones impactées : `parameters/fiscalite_locale`, `sous_ensembles`, `units`.
* Détails :
  - **Sous-arbre nouveau `fiscalite_locale/`, premier versement : les deux taxes sur les immeubles du code de la fiscalité locale** (loi n° 97-11 du 3 février 1997, JORT n° 11 du 7 février 1997, pp. 173 à 181). Vingt feuilles, chacune datée à l'entrée en vigueur et portant à chaque date sa référence : texte, article, fascicule du *Journal officiel*, page, lien vers l'édition française et vers l'édition arabe, et ce qui a été lu à l'image.
  - **`taxe_immeubles_batis.taux_assiette`** : 2 % du prix de référence du mètre carré couvert, au 1er janvier 1997 (code, article 4, paragraphe I, p. 174).
  - **`taxe_immeubles_batis.taux`** : quatre paliers selon le nombre de services dont l'immeuble bénéficie, au 1er janvier 1997 (code, article 5, paragraphe I, p. 174) — `un_ou_deux_services` 8 %, `trois_ou_quatre_services` 10 %, `plus_de_quatre_services` 12 %, `plus_de_quatre_services_et_autres_services` 14 %.
  - **`taxe_immeubles_batis.seuils_superficie`** : `categorie_1` 100 m², `categorie_2` 200 m², `categorie_3` 400 m², au 1er janvier 1997 (code, article 4, paragraphe II, p. 174). Trois feuilles scalaires et non un barème : chaque seuil est le plafond de sa catégorie, borne comprise (« ne dépasse pas »), alors qu'un barème range la borne dans la tranche supérieure ; et le texte ne donne aucun montant par tranche.
  - **`taxe_immeubles_batis.prix_reference.categorie_{1,2,3,4}.{minimum,maximum}`** (dinars par mètre carré couvert) : 100-150, 151-200, 201-250, 251-300 au 13 mars 1997 (décret n° 97-431, JORT n° 19 du 7 mars 1997, p. 389) ; 100-162, 163-216, 217-270, 271-324 au 1er janvier 2008 (décret n° 2007-1185, article 3, JORT n° 40 du 18 mai 2007, pp. 1646-1647) ; 100-178, 163-238, 217-297, 271-356 au 1er janvier 2017 (décret gouvernemental n° 2017-397, article 3, JORT n° 26 du 31 mars 2017, pp. 1191-1192).
  - **`taxe_terrains_non_batis.taux_valeur_venale`** : 0,3 % de la valeur vénale réelle, au 1er janvier 1997 (code, article 33, premier paragraphe, p. 176).
  - **`taxe_terrains_non_batis.tarif_m2.{haute_densite,moyenne_densite,basse_densite}`** (dinars par mètre carré) : 0,300, 0,090 et 0,030 au 13 mars 1997 (décret n° 97-432, JORT n° 19 de 1997, p. 389) ; 0,318, 0,095 et 0,032 au 1er janvier 2008 (décret n° 2007-1186, article 3, JORT n° 40 de 2007, p. 1647) ; 0,385, 0,115 et 0,040 au 1er janvier 2017 (décret gouvernemental n° 2017-396, article 3, JORT n° 26 de 2017, pp. 1190-1191).
  - **Dates.** Le 1er janvier 1997 est la date énoncée par l'article 3 de la loi n° 97-11 ; le 1er janvier 2008 et le 1er janvier 2017, celles de l'article 3 de chaque décret, reprises telles quelles — la seconde est antérieure à la publication. Les deux décrets de 1997 n'ont pas de clause d'effet : fascicule déposé au gouvernorat de Tunis le 8 mars 1997, exécutoire cinq jours après, jour du dépôt non compté (loi n° 93-64, article 2), soit le 13 mars 1997. **Du 1er janvier au 12 mars 1997, les prix de référence et le tarif par mètre carré n'ont pas de valeur** : le code est en vigueur, aucun barème ne l'est encore.
  - **Deux unités nouvelles** dans `units.yaml` : `m2` et `currency/m2`.
  - **`sous_ensembles.py`** : `fiscalite_locale` est déclaré dans `SOUS_ARBRES_FISCAL`. Le système des pensions ne le lit pas. Le dossier est ajouté à l'ordre de `parameters/index.yaml`.
  - **Effet sur les calculs.** Aucun résultat ne change et aucun test existant ne bouge : ces paramètres sont nouveaux. Un test nouveau, `tests/test_fiscalite_locale.py`, lit les paramètres : valeurs la veille et le jour de chaque date d'effet, absence de valeur avant la date d'effet, référence complète à chaque date, unités enregistrées, liste exacte des feuilles. Il est écrit en Python, parce qu'un test YAML ne porte que sur des variables.
  - Aucun chemin de paramètre existant ne change.

## 0.124 - [#484](https://github.com/openfisca/openfisca-tunisia/pull/484)

* Évolution du système socio-fiscal.
* Périodes concernées : du 20/05/2020 au 24/05/2020 (onze feuilles de l'Amen social n'ont plus de valeur) ; du 09/12/2022 au 13/12/2022 (les trois feuilles de l'appui d'urgence n'ont plus de valeur) ; à partir du 09/11/2025 (allocation familiale des 6 à 18 ans, paramètre nouveau) ; à partir du 01/01/2026 (montant de base du transfert monétaire permanent : 280 D au lieu de 260 D).
* Zones impactées : `parameters/prestations/non_contributives/allocation_familiale_6_18`, `parameters/prestations/non_contributives/amen_social/allocation_base`, `parameters/prestations/non_contributives/amen_social/supplements`, `parameters/prestations/non_contributives/amen_social/aides_ponctuelles`.
* Détails :
  - **Paramètre nouveau : `prestations.non_contributives.allocation_familiale_6_18`**, 30 dinars par mois et par enfant à charge à partir du 9 novembre 2025. Le décret n° 2025-426 du 2 octobre 2025 (JORT n° 121 du 3 octobre 2025, p. 2518 ; édition arabe p. 2944) institue l'allocation « à compter du 1er janvier 2025 » (article 2) et renvoie son montant à un arrêté ; l'arrêté conjoint du 3 novembre 2025 (JORT n° 132 du 4 novembre 2025, p. 2963 ; édition arabe p. 3415) le fixe à son article 2, sans clause d'effet. La date retenue est celle où l'arrêté devient exécutoire : dépôt du fascicule le 4 novembre 2025, plus cinq jours, jour du dépôt non compté (loi n° 93-64, article 2). La documentation du paramètre dit l'autre lecture (le 1er janvier 2025, en combinant les deux textes) et ce que les textes ne règlent pas : pas de majoration pour handicap, pas de plafond du nombre d'enfants, pas de règle de cumul avec le supplément de 10 dinars. Rien n'est versé pour 2022 à 2024, où aucun texte publié ne fonde l'aide alors servie. C'est une feuille sœur de `allocation_familiale` (moins de six ans), qui n'est ni déplacée ni modifiée.
  - **`amen_social.allocation_base` : palier de 280 dinars au 1er janvier 2026**, par l'arrêté conjoint du 21 avril 2026, article 2 (JORT n° 40 du 21 avril 2026, p. 786 ; édition arabe p. 852). La série s'arrêtait à 260 dinars.
  - **`amen_social.allocation_base` : le premier palier (180 dinars) commence le 25 mai 2020, et non plus le 20.** Le 20 mai est le jour de la publication de l'arrêté conjoint du 19 mai 2020, qui n'a pas de clause d'effet : dépôt le 20 mai 2020, exécutoire le 25. Les paliers de 2022 à 2025 gardent leur date, qui est celle que chaque arrêté énonce : 1er janvier 2022 (arrêté du 1er avril 2022, dans l'alinéa même), 1er janvier 2023 (arrêté du 3 avril 2023, article 2), 1er janvier 2024 (arrêté du 28 février 2024, article 2), 1er janvier 2025 (arrêté du 29 janvier 2025, article 2).
  - **Références de `allocation_base` refaites, palier par palier** : texte, article, fascicule, pages des deux éditions, citation, lien pist.tn. Sont retirés un « arrêté conjoint 2020-931 » (l'arrêté ne porte pas de numéro), l'article 2 de la loi organique n° 2019-10 et le décret gouvernemental n° 2020-317, qui ne fixent pas ce montant. La documentation attribuait le palier de 2025 à un arrêté du « 29 août 2025 » : il est du 29 janvier 2025.
  - **Les cinq feuilles de `amen_social/supplements/` commencent le 25 mai 2020**, pour le même motif (`enfant_a_charge` 10 D, `handicap` 2, `age_min_enfant` 0, `limite_age_enfant` 18, `limite_age_etudiant` 25 ; valeurs inchangées). Chacune porte l'article 2 de l'arrêté du 19 mai 2020 (JORT n° 45 du 20 mai 2020, p. 1097 ; édition arabe p. 1251) et, au 1er février 2022, l'alinéa 2 nouveau qu'y substitue l'arrêté du 1er avril 2022 (JORT n° 38 du 8 avril 2022, article premier p. 973 ; édition arabe p. 989). `age_min_enfant` citait la p. 972, où l'arrêté commence. La documentation de `limite_age_enfant`, qui disait la borne basse absente, est réécrite ; elle signale que la rédaction passe de « âgé de moins de 18 ans » (2020) à « ne dépassant pas l'âge de 18 ans » (2022), la valeur restant 18. `age_min_enfant` entre dans l'ordre d'affichage de `supplements`.
  - **Les cinq aides ponctuelles de 2020 commencent le 25 mai 2020, et leur second fondement est daté du 14 décembre 2022** (au lieu des 20 mai 2020 et 9 décembre 2022, jours de publication) : ni l'arrêté conjoint du 19 mai 2020 ni celui du 8 décembre 2022 n'a de clause d'effet. Valeurs inchangées (60, 60, 60, 50, 120 D). Pages corrigées : l'article 4 de l'arrêté de 2020 est à la p. 1098, dernière page du fascicule ; l'arrêté de 2022 occupe les pp. 3447-3448 (édition arabe pp. 3789-3790), non 3446-3447.
  - **Les trois feuilles de l'appui d'urgence commencent le 14 décembre 2022**, et non plus le 9 (`montant_min` 60 D, `montant_max` 200 D, `nombre_max_par_an` 4 ; valeurs inchangées). Leur référence citait l'article 3, qui définit le cas ; les montants et le nombre de versements sont au dernier tiret de l'article 4.
  - **Effet sur les calculs.** `amen_social_enfants_a_charge` et `amen_social_enfants_handicapes_a_charge` lisent `limite_age_enfant` et `limite_age_etudiant` au premier jour du mois : le mois de mai 2020 n'était déjà pas calculable (valeur au 20), il ne l'est toujours pas ; juin 2020 reste le premier mois calculable. Aucun autre résultat ne change : aucune formule ne lit `allocation_familiale_6_18`, les aides ponctuelles ni l'appui d'urgence, et `transfert_monetaire_permanent`, seule formule à lire `allocation_base`, n'aboutit à aucune date (elle demande une feuille `supplements.amen_social_enfants_a_charge` qui n'existe pas) — défaut antérieur, laissé tel quel. Aucune formule n'est modifiée.
  - **Tests.** Aucun test YAML ne change de résultat. Dans `tests/test_prestations_assistance.py`, quatre tests Python lisaient les valeurs au jour de la publication et sont redatés, sans changement de valeur attendue : `test_amen_social_supplements` et `test_aides_ponctuelles_datees_de_2020_et_non_de_2019` (absence le 24 mai 2020, valeurs le 25), `test_amen_allocation_de_base_prend_effet_a_la_publication`, renommé `test_amen_allocation_de_base_executoire_le_25_mai_2020`, et `test_appui_urgence_est_un_intervalle_et_non_un_montant` (absence le 13 décembre 2022, valeur le 14). Deux tests nouveaux : les cinq paliers de la base, la veille et le jour de chaque date d'effet, jusqu'à 280 D au 1er janvier 2026 ; l'allocation des 6 à 18 ans, absente jusqu'au 8 novembre 2025 et valant 30 D le 9. Ils sont en Python, selon la convention de ce fichier, parce qu'ils lisent des paramètres qu'aucune formule ne lit et attendent des absences de valeur.
  - **Chemins.** Un chemin nouveau : `prestations.non_contributives.allocation_familiale_6_18`. Aucun chemin existant n'est déplacé ni renommé.

### 0.123.1 - [#483](https://github.com/openfisca/openfisca-tunisia/pull/483)

* Évolution du système socio-fiscal.
* Périodes concernées : du 01/01/2020 au 24/05/2020 (les huit seuils n'ont plus de valeur) ; à partir du 25/05/2020 (seuil majoré d'une personne seule lourdement handicapée).
* Zones impactées : `parameters/prestations/non_contributives/amen_social/eligibilite`.
* Détails :
  - **Les huit seuils de revenu de l'Amen social commencent le 25 mai 2020, et non plus le 1er janvier 2020.** Ils portaient pour seule référence « Décret 2020-317 du 19 mai 2020 », sans article ni fascicule : un décret du 19 mai ne produit pas d'effet au 1er janvier. Le décret gouvernemental n° 2020-317 (JORT n° 45 du 20 mai 2020, pp. 1092-1096 de l'édition française, pp. 1247-1250 de l'édition arabe) ne porte pas de clause d'effet ; il devient exécutoire cinq jours après le dépôt du fascicule au siège du gouvernorat de Tunis, jour du dépôt non compté (loi n° 93-64, article 2). Le fascicule porte un dépôt le 20 mai 2020 : exécutoire le 25 mai 2020. La valeur du 1er janvier 2020 disparaît, sans remplacement.
  - **Le seuil majoré d'une personne seule passe de 1,25 à 7/6 du salaire minimum** (`handicap_lourd.un_membre`). L'article 5 ne donne pas de barème pour le handicap lourd : il majore le seuil « d'un demi salaire minimum ». Deux tiers plus un demi font sept sixièmes (1,1667) ; 1,25 ne se déduit d'aucune lecture du texte. Les trois autres seuils majorés (1,5 ; 2 ; 2,5) valaient déjà le seuil de droit commun plus un demi et ne changent pas.
  - **La majoration est lue comme uniforme sur les quatre paliers**, et la documentation de chaque paramètre dit pourquoi : l'article 7 du même décret appelle « deuxième alinéa de l'article 5 » le paragraphe qui suit les quatre tirets, ce qui range les tirets dans le premier alinéa, celui que vise la majoration. Elle dit aussi ce que le texte ne règle pas : l'édition arabe, qui fait foi, vise un membre de la famille « à charge », mots absents de l'édition française, et ne dit pas si la majoration vaut pour la personne seule elle-même lourdement handicapée.
  - **Avant le 25 mai 2020, ces seuils n'existent pas, et la documentation des paramètres le dit.** La loi organique n° 2019-10 (JORT n° 11 du 5 février 2019) crée le programme sans condition de ressources : elle renvoie les conditions de bénéfice à un décret gouvernemental (article 8) et maintient entre-temps les programmes d'aides sociales existants, « exécutoires jusqu'à leur adaptation » (article 23). Le décret du 19 mai 2020 n'est ni rétroactif ni assorti d'une disposition transitoire sur ces conditions. L'aide permanente relève jusque-là du programme national d'aide aux familles nécessiteuses, dont aucun texte publié ne fixe les conditions de ressources ; aucun document consulté n'atteste une application anticipée des seuils de l'article 5. La date du 1er janvier 2020 venait de la PR #174 de décembre 2024, qui a créé ces paramètres : un choix de modélisation, aligné sur les formules ouvertes en 2020, sans source.
  - Le seuil d'une personne est écrit avec toute la précision de deux tiers (0,6666666666666666 au lieu de 0,6666666) : l'écart est de trois cent-millièmes de dinar.
  - Chaque paramètre porte l'article, le fascicule, les pages, la citation dans les deux éditions et le lien pist.tn. Les libellés de `plus_de_cinq_membres` disent « cinq personnes ou plus », comme le texte ; le chemin ne change pas. `eligibilite` entre dans l'ordre d'affichage de `amen_social`.
  - **Effet sur les calculs.** `amen_social_eligible`, et ce qui en dépend, lève désormais une erreur de paramètre introuvable pour les mois de janvier à mai 2020 — mai compris, le paramètre étant lu au premier jour du mois —, au lieu de rendre un résultat sur un droit qui n'existait pas. À partir de juin 2020, un seul cas change : la personne seule lourdement handicapée dont le revenu est compris entre 7/6 et 1,25 fois le salaire minimum (entre 470,288 et 503,880 D en juin 2020) n'est plus éligible. Aucune formule n'est modifiée.
  - **Tests.** Aucun test existant ne change de résultat. Seize cas YAML nouveaux éprouvent les huit seuils en juin 2020, un dinar en dessous et un dinar au-dessus ; un seul échouait avant la correction, celui de la personne seule à 471,288 D. Dans les familles, le handicap lourd y est porté par un enfant à charge ; les deux cas de la personne seule reposent sur la lecture retenue. Un test Python lit les paramètres dans `tests/test_prestations_assistance.py`, selon la convention de ce fichier : absence de valeur la veille du 25 mai 2020, valeurs du texte le jour même — ce qu'un test YAML ne sait pas attendre.
  - Aucun chemin de paramètre ne change.

## 0.123 - [#486](https://github.com/openfisca/openfisca-tunisia/pull/486)

* Évolution du système socio-fiscal.
* Périodes concernées : à partir du 01/05/1994 (échelons 0 à 16) et du 01/05/1999 (échelons 17 à 20) ; paramètres nouveaux.
* Zones impactées : `parameters/marche_travail/conventions_collectives/textile`.
* Détails :
  - **Verse en entier la grille des salaires horaires de base de la convention collective du textile** (agents payés à l'heure), dont seules deux cases étaient versées (`categorie_1.echelon_0`, `categorie_4_2.echelon_0`). Sous `textile.salaire_base.agents_payes_a_l_heure` : sept catégories — `categorie_1`, `categorie_2`, `categorie_3_1`, `categorie_3_2`, `categorie_3_3`, `categorie_4_1`, `categorie_4_2` —, chacune avec ses échelons `echelon_0` à `echelon_20`, soit 147 cases et 4 270 valeurs, en dinars par heure. Cinq fichiers nouveaux ; les deux fichiers existants reçoivent leurs échelons 1 à 20.
  - **Trente dates d'effet, du 1er mai 1994 (avenant n° 5) au 1er janvier 2026 (avenant n° 18)**, chacune étant la date que la grille énonce. Chaque valeur porte à sa date l'avenant et son arrêté d'agrément, le fascicule du *Journal officiel*, la page et l'édition lue, comme les deux cases déjà versées.
  - **Les échelons 17 à 20 commencent le 1er mai 1999**, date d'effet de la première grille qui les porte (avenant n° 7) : ils n'ont aucune valeur antérieure, et une lecture avant cette date ne rend rien. Les échelons 0 à 16 ont trente valeurs, les échelons 17 à 20 vingt-cinq.
  - **Le 1er janvier 2026 porte la valeur de la grille de l'avenant n° 18**, comme pour les deux cases déjà versées : le décret n° 2026-68 relève de 5 % les dernières grilles annexées, et aucun texte ne publie de grille du textile qui en résulte.
  - **Les deux cases déjà versées ne changent pas** : leurs blocs sortent identiques, octet pour octet. Aucune valeur existante n'est modifiée.
  - La documentation des nœuds du textile dit désormais que la grille horaire est versée en entier, donne la date à laquelle elle passe de 17 à 21 échelons (1er mai 1999) et l'en-tête d'ancienneté des colonnes. La grille des agents payés au mois reste à lire.
  - **Effet sur les calculs.** Aucun résultat ne change. `tests/test_conventions_collectives.py`, qui affirmait que seules deux cases du textile existaient, est mis à jour : il énumère les 147 cases, leur nombre de dates, leurs références et leur unité, compte 4 270 valeurs et vérifie que la grille est croissante par échelon et par catégorie à chaque date.
  - Aucun chemin de paramètre existant ne change : seuls des frères s'ajoutent.


## 0.122 - [#482](https://github.com/openfisca/openfisca-tunisia/pull/482)

* Évolution du système socio-fiscal.
* Périodes concernées : à partir du 01/05/1994 (textile), du 01/05/1996 (bâtiment et travaux publics) et du 01/06/1993 (assurances) ; paramètres nouveaux.
* Zones impactées : `parameters/marche_travail/conventions_collectives`, `units`.
* Détails :
  - **Verse les premières cases des grilles de salaires de trois conventions collectives sectorielles**, à chaque date d'effet énoncée par l'avenant, avec à chaque date l'avenant, le fascicule du *Journal officiel*, la page et l'édition lue. Sous-arbre nouveau `marche_travail/conventions_collectives/<branche>/salaire_base/`, qui reprend la structure de la grille : la grille quand la convention en a plusieurs, un fichier par catégorie ou par échelle, et ses échelons en enfants `echelon_N` — la forme de `fonction_publique/<corps>/<grade>/traitement_de_base.yaml`. Chaque grille est versée en partie : seules les cases lues ont une entrée, et l'index de chaque grille dit lesquelles ; demander une case non versée est une erreur.
  - **`textile.salaire_base.agents_payes_a_l_heure`** (dinars par heure) : `categorie_1.echelon_0` (catégorie I, échelon 0, le salaire le plus bas de la grille) et `categorie_4_2.echelon_0` (catégorie IV-2, échelon 0, l'entrée de la catégorie la plus élevée). Du 1er mai 1994 (avenant n° 5) au 1er janvier 2026 (avenant n° 18) : 30 dates d'effet, 30 valeurs dans chaque case. La grille du 1er janvier 2026 est la dernière valeur.
  - **`batiment.salaire_base.personnel_occasionnel`** (dinars par heure, grille sans échelon) : `manoeuvre_ordinaire` et `chef_equipe_3e_degre`, le salaire le plus bas et le plus élevé de la grille. Du 1er mai 1996 (avenant n° 5) au 1er janvier 2024 (avenant n° 16) : 26 dates d'effet, 26 valeurs dans chaque case. Les trois grilles de l'avenant n° 16 sont lues sur une reproduction du journal par un site tiers, ce que leur note dit.
  - **`assurances.salaire_base`** (dinars par mois, une seule grille de 21 échelles) : `echelle_1.echelon_1` et `echelle_21.echelon_12`, du 1er juin 1993 (avenant n° 3) au 1er juin 2021 (avenant n° 15), 28 valeurs chacun ; `echelle_21.echelon_13` et `echelon_14`, créés le 1er juin 1999, 22 valeurs chacun. La ligne des trois derniers échelons de l'échelle 21 est complète depuis 1999. La grille du 1er juin 2014 ne paraît pas avec l'avenant n° 11 mais à part, au JORT n° 4 du 13 janvier 2015 (édition arabe, p. 151).
  - **Seules dates sans valeur : le 1er janvier 2026 pour le bâtiment et les assurances.** Le décret n° 2026-68 relève alors de 5 % les dernières grilles annexées aux conventions sectorielles, et aucun texte ne publie les grilles qui en résultent : une valeur vide y arrête la dernière grille conventionnelle, pour qu'elle ne se prolonge pas à tort. Le textile garde la grille de l'avenant n° 18, fixée pour le 1er janvier 2026.
  - **Chaque série commence à la première grille de son segment continu.** Les conventions d'origine (1974, 1975) et les grilles de 1983 à 1992, qui ne comprennent pas l'indemnité complémentaire provisoire, ne sont pas versées : elles ne mesurent pas la même grandeur, ou rien ne les relie à la suite.
  - **Deux unités nouvelles** dans `units.yaml` : `currency/heure` et `currency/mois`.
  - **Effet sur les calculs.** Aucun résultat ne change et aucun test existant ne bouge. Le système des pensions, qui lit `marche_travail/` en entier, charge lui aussi le sous-arbre nouveau. Un test nouveau, `tests/test_conventions_collectives.py`, lit les paramètres : valeurs la veille et le jour d'une date d'effet, dates sans valeur, début de chaque série, référence à chaque date, cases présentes et erreur sur une case absente. Il est écrit en Python, parce qu'un test YAML ne porte que sur des variables.
  - Aucun chemin de paramètre existant ne change.

## 0.121 - [#480](https://github.com/openfisca/openfisca-tunisia/pull/480)

* Évolution du système socio-fiscal.
* Périodes concernées : du 01/07/1988 au 31/12/2020 (taux normal, réduit et nul, jusque-là sans valeur avant 2021) ; à partir du 01/07/1988 (taux majoré) et du 01/01/1995 (taux intermédiaire), paramètres nouveaux.
* Zones impactées : `parameters/fiscalite_indirecte/tva`.
* Détails :
  - **La grille des taux de la TVA est datée et sourcée, de 1988 à aujourd'hui.** Les trois paramètres existants ne portaient qu'une valeur au 1er janvier 2021, sans référence. Cette date, qui n'est celle d'aucun texte, disparaît ; chaque valeur commence à la date d'effet énoncée par son texte et porte sa référence au *Journal officiel*.
  - **`taux_normal.taux`** : 17 % au 1er juillet 1988 (code de la TVA, article 7 ; décret n° 88-1109, article premier), 18 % au 1er janvier 1998 (loi n° 97-88, articles 25 et 90), 19 % au 1er janvier 2018 (loi n° 2017-66, articles 43 et 67).
  - **`taux_reduit.taux`** : 6 % au 1er juillet 1988 (article 7, numéro 1, tableau « B »), 7 % au 1er janvier 2018 (loi n° 2017-66, articles 43 et 67).
  - **`taux_nul.taux`** : 0 à compter du 1er juillet 1988. Le code ne fixe aucun taux de 0 % ; la valeur tient lieu de l'exonération de l'article 4 (tableau « A »), et la note le dit.
  - **Paramètre nouveau `taux_intermediaire.taux`** : 10 % au 1er janvier 1995, créé hors du code (loi n° 94-127, articles 56 à 58 et 100) ; même taux incorporé à l'article 7 du code au 1er janvier 2002 (loi n° 2001-123, articles 82 à 84 et 97) ; 12 % au 1er janvier 2007 (loi n° 2006-80, articles 17 et 19) ; 13 % au 1er janvier 2018 (loi n° 2017-66, articles 43 et 67). Sans valeur avant 1995.
  - **Paramètre nouveau `taux_majore.taux`** : 29 % du 1er juillet 1988 au 31 décembre 2006 (article 7, numéro 2, tableau « C ») ; sans valeur à compter du 1er janvier 2007, date de sa suppression (loi n° 2006-80, articles 13 et 19).
  - Les descriptions et libellés des nœuds ne portent plus de valeur (« Taux 19% » devient « Taux normal »).
  - **Effet sur les calculs.** Aucune variable du système fiscal ni du système des pensions ne lit ces paramètres : aucun résultat ne change, aucun test existant ne bouge. Pour qui les lit directement, les trois taux existants ont désormais une valeur du 1er juillet 1988 au 31 décembre 2020, là où la lecture échouait ; la valeur lue à partir de 2021 est inchangée (19 %, 7 %, 0). Avant 2018, elle n'est pas celle de 2021 : 18 % et 6 % de 1998 à 2017, 17 % et 6 % de 1988 à 1997. Les listes `produits`, datées de 2021, ne sont pas touchées : elles restent sans valeur avant cette date.
  - Aucun chemin de paramètre existant ne change.

## 0.120 - [#479](https://github.com/openfisca/openfisca-tunisia/pull/479)

* Évolution du système socio-fiscal.
* Périodes concernées : du 01/10/1969 au 31/10/1969 et du 01/02/1977 au 30/04/1977 (SMAG) ; du 01/05/1971 au 31/12/1973 (SMIG) ; du 01/04/1981 au 06/04/1981, puis à partir du 01/02/1982 (indemnité complémentaire provisoire) ; du 01/02/1982 au 15/03/1982 (majoration du SMIG de 1982).
* Zones impactées : `parameters/marche_travail`.
* Détails :
  - **SMAG : deux dates d'effet.** 550 millimes à compter du 1er octobre 1969, et non du 1er novembre (décret n° 69-344, article 8, JORT n° 38 de 1969, p. 1162) ; 1,200 dinar à compter du 1er février 1977, et non du 1er mai (décret n° 77-116, article 6, JORT n° 9 de 1977, p. 294). Lus à l'image.
  - **SMIG de mai 1971 à décembre 1973 : le minimum n'a pas changé.** Le décret n° 71-164 sert, « en sus du salaire minimum », une indemnité de cherté de vie de 0,020 dinar l'heure ou de 4 dinars par mois, qui n'entre ni dans l'assiette des cotisations ni dans celle des prestations de sécurité sociale (articles 2 et 5, JORT n° 20 de 1971, p. 536, lu à l'image). Le décret n° 74-63 l'intègre au SMIG au 1er janvier 1974 (article premier). La valeur du 1er mai 1971, qui comptait l'indemnité dans le minimum, disparaît : de mai 1971 à décembre 1973, le SMIG redevient celui du décret n° 65-561 — 84 millimes l'heure, 17,472 dinars (48 heures) et 14,560 dinars (40 heures) par mois, au lieu de 104 millimes, 21,632 et 18,026 dinars. L'indemnité est versée à part, dans deux paramètres nouveaux : `indemnite_cherte_de_vie_horaire` et `indemnite_cherte_de_vie_mensuelle`. Le montant horaire tombe à zéro au 1er janvier 1974, date à laquelle le décret n° 74-63 l'intègre au SMIG ; le montant mensuel, dont ce décret ne dit rien, n'a plus de valeur à cette date. C'est le même motif que celui des indemnités spéciales de 1989-1991 (#403).
  - **Indemnité complémentaire provisoire : 1er avril 1981**, date d'effet du décret n° 81-437 (article 10), et non le 7 avril, date de sa signature. **Elle reste de 10 dinars après le 1er février 1982** : le décret n° 82-501 (articles 2 et 3) décompose le SMIG en SMIG de 1980, indemnité complémentaire provisoire de 10 dinars et majoration de 20,368 dinars (48 heures) ou 20 dinars (40 heures). La valeur de 30 dinars portée au 1er février 1982 comptait cette majoration une seconde fois. Les majorations commencent le 1er février 1982 (article 13), et non le 16 mars, date de la signature. Les deux décrets ont été lus à l'image.
  - **Références.** Intitulés corrigés pour les décrets n° 61-145, 65-561, 68-97 (« du 15 avril 1968 », et non 1969) et 74-63, avec les articles et les valeurs lus ; les deux zones de 1961 et 1966 sont décrites, seule la première étant représentée. SMIG et SMAG 2019 : liens vers le JORT n° 43 du 28 mai 2019 sur pist.tn au lieu d'un dépôt tiers. SMAG 2012 : référence complète du décret n° 2012-1982 pour les deux paliers. SMIG 2016 : seule l'édition arabe est citée, l'adresse française de pist.tn servant le même fichier.
  - **Effet sur les calculs.** Toute formule qui lit le SMIG à une date comprise entre le 1er mai 1971 et le 31 décembre 1973 voit la valeur baisser. Les pensions minimales de la CNRPS et du RSNA, exprimées en SMIG du régime de 40 heures et lues au 1er janvier, sont les premières concernées ; leurs paramètres ne sont pas complets en 1972 et 1973, si bien qu'aucun calcul aboutissant sur ces années n'a été identifié. Aucune formule ne lit `indemnite_complementaire_provisoire`, les majorations ni les indemnités de cherté de vie. Aucun test existant ne change de résultat. Un test nouveau, `tests/test_marche_travail_dates.py`, lit les paramètres la veille et le jour de chaque date. Il est écrit en Python, parce qu'un test YAML ne porte que sur des variables.
  - Aucun chemin de paramètre existant ne change.

## 0.119 - [#478](https://github.com/openfisca/openfisca-tunisia/pull/478)

* Évolution du système socio-fiscal.
* Périodes concernées : à partir du 01/01/1967 (taxe de formation professionnelle) et du 01/08/1977 (contribution au FOPROLOS).
* Zones impactées : `parameters/prelevements_sociaux/autres`, `variables/prelevements_obligatoires/autres_prelevements_salaires`, `variables/prelevements_obligatoires/cotisations_sociales`.
* Détails :
  - **Verse les taux de la taxe de formation professionnelle (TFP)** : 2 % pour tous les secteurs à compter du 1er janvier 1967 (décret n° 66-527, articles premier et 2) ; à compter des salaires de janvier 1989, 1 % pour les industries manufacturières et 2 % pour les autres secteurs (loi n° 88-145, articles 29 et 30). Le taux fixé en 1957 n'est pas établi : aucune valeur n'est posée avant 1967, et la taxe vaut zéro avant cette date.
  - **Verse le taux de la contribution au fonds de promotion du logement pour les salariés (FOPROLOS)** : 2 % à compter du 1er août 1977 (loi n° 77-54, articles 2 et 10), 1 % à compter des salaires de janvier 1989 (loi n° 88-145, article 35).
  - **Verse les paramètres de l'avance sur la TFP** (crédit d'impôt formation, à compter du 1er janvier 2009) : 60 % au plus de la taxe de l'année précédente, pour une taxe annuelle d'au moins 1 000 dinars (décret n° 2009-292, articles 2 et 3 ; loi n° 2007-69, articles 27 et 31). Aucune formule ne les lit : l'avance se calcule par entreprise, sur l'année précédente.
  - **Nouvelles variables** : `taxe_formation_professionnelle` et `contribution_foprolos`, assises sur `assiette_cotisations_sociales` ; leur somme `autres_prelevements_employeur` ; et trois variables d'entrée. `employeur_industrie_manufacturiere` vaut faux par défaut. `employeur_redevable_tfp` et `employeur_redevable_foprolos` prennent une valeur par défaut déduite du régime du salarié, et se saisissent pour tout autre cas : TFP pour le seul régime des salariés non agricoles, FOPROLOS pour ce régime et pour les agents affiliés à la CNRPS. Sans régime renseigné, rien ne change.
  - **`salaire_super_brut` change** : il comprend désormais `autres_prelevements_employeur`. Pour un salarié du régime des salariés non agricoles payé 1 000 DT, il augmente de 20 DT par mois de 1967 à juillet 1977, de 40 DT d'août 1977 à décembre 1988, puis de 30 DT (20 DT dans les industries manufacturières). Pour un agent affilié à la CNRPS, il augmente du seul FOPROLOS. `cotisations_employeur` ne change pas : ces prélèvements ne sont pas des cotisations de sécurité sociale.
  - Tests : `tests/formulas/cotisations/autres_prelevements_salaires.yaml`, aux bornes de 1967, 1977 et 1989, par secteur et par régime.

## 0.118 - [#470](https://github.com/openfisca/openfisca-tunisia/pull/470)

* Évolution du système socio-fiscal.
* Périodes concernées : à partir du 01/04/1999.
* Zones impactées : `parameters/prelevements_sociaux/atmp_avant_transfert`.
* Détails :
  - **Verse les taux de l'article premier nouveau du décret n° 95-538**, dans la rédaction du décret n° 99-1010 du 10 mai 1999. Ce sont les taux de cotisation au régime de réparation des accidents du travail et des maladies professionnelles, fixés par secteur d'activité **avant** le transfert d'un point des cotisations du régime général. `atmp` portait déjà les taux de l'article 2 nouveau, ceux d'après le transfert : les deux échelles sont désormais présentes.
  - Le nœud `atmp_avant_transfert` reprend exactement l'arborescence et les noms de feuilles d'`atmp`. Il compte 82 taux, de 0,50 % (services de bureaux) à 6 % (transports terrestres, manutention et entreposage, auto-écoles).
  - **Lecture sur pièce.** Les taux ont été lus à l'image dans les deux éditions du JORT n° 40 du 18 mai 1999 : pp. 732-733 de l'édition française, pp. 896-897 de l'édition arabe. Ils concordent. Ils s'appliquent à compter du 1er avril 1999 (article 2 du décret n° 99-1010).
  - **Aucun résultat de calcul ne change.** Aucune formule ne lit ces paramètres. Un test nouveau, `tests/test_atmp_avant_transfert_99_1010.py`, lit huit taux, vérifie que l'arborescence est celle d'`atmp`, et qu'aucun taux d'avant le transfert n'est inférieur au taux d'après. Il est écrit en Python, parce qu'un test YAML ne porte que sur des variables.

## 0.117 - [#469](https://github.com/openfisca/openfisca-tunisia/pull/469)

* Évolution du système socio-fiscal.
* Périodes concernées : du 01/01/1995 au 31/03/1999.
* Zones impactées : `parameters/prelevements_sociaux/atmp_1995`.
* Détails :
  - **Verse l'échelle des taux de cotisation des accidents du travail et des maladies professionnelles de 1995**, fixée par le décret n° 95-538 du 1er avril 1995. Elle compte dix-huit classes d'activité, dont quatre subdivisées, soit 40 taux. Le nœud est propre à cette échelle, parce que ses classes ne recoupent pas les secteurs de 1999 portés par `atmp`.
  - **Deux séries.** `atmp_1995/avant_transfert` porte les taux de l'article premier, de 0,60 % (services de bureaux) à 7,20 % (grandes industries chimiques, industries extractives). `atmp_1995/apres_transfert` porte ceux de l'article 2, qui s'appliquent aux employeurs affiliés à la CNSS une fois transféré un point des cotisations du régime général : de 0,50 % à 5 %.
  - **Dates.** Les taux s'appliquent du 1er janvier 1995, date d'entrée en vigueur du décret (article 28), au 31 mars 1999. Le décret n° 99-1010 abroge et remplace les articles 1er et 2 à compter du 1er avril 1999. Aucun texte modifiant l'échelle entre-temps n'a été identifié : ni le répertoire des textes du Journal officiel, ni le visa du décret n° 99-1010, qui cite le décret n° 95-538 sans « tel que modifié », n'en font paraître.
  - **Lecture sur pièce.** Les taux ont été lus dans les deux éditions du JORT n° 30 du 14 avril 1995, pp. 690-691 : la couche texte de l'édition française, et l'image de l'édition arabe. Ils concordent.
  - **Aucun résultat de calcul ne change.** Aucune formule ne lit ces paramètres. Un test nouveau, `tests/test_atmp_95_538.py`, lit neuf taux de chaque série la veille et le jour de chaque borne. Il est écrit en Python, parce qu'un test YAML ne porte que sur des variables.

## 0.116 - [#468](https://github.com/openfisca/openfisca-tunisia/pull/468)

* Évolution du système socio-fiscal.
* Périodes concernées : du 01/01/1995 au 31/03/1995.
* Zones impactées : `parameters/prelevements_sociaux/cotisations_sociales/secteur_prive/rsna/cotisations_employeur/accident_du_travail`, `parameters/prelevements_sociaux/cotisations_sociales/secteur_prive/rsna/cotisations_salarie/accident_du_travail`.
* Détails :
  - **Le point d'accidents du travail transféré du régime général commence le 1er janvier 1995, et non le 1er avril 1995.** Le décret n° 95-538 opère ce transfert à son article 2. Il est signé le 1er avril 1995, mais son article 28 le fait entrer en vigueur « à compter du 1er janvier 1995 ». L'article a été lu dans les deux éditions du JORT n° 30 du 14 avril 1995 : p. 693 de l'édition française, et à l'image p. 693 de l'édition arabe, qui porte « بداية من أول جانفي 1995 ». La date retenue jusqu'ici était celle de la signature.
  - **Les résultats changent de janvier à mars 1995.** Pour un salaire de base de 1 000 DT, `accident_du_travail_salarie` passe de 0 à 2,778 DT, et `accident_du_travail_employeur` de 0 à 7,222 DT. Quatre cas nouveaux de `tests/formulas/cotisations/cotisation_accident_du_travail.yaml` lisent décembre 1994, janvier, mars et avril 1995.
  - Aucune autre branche du régime général ne change au 1er avril 1995 dans les paramètres : le point transféré ne se retranche donc d'aucune branche, ni à l'ancienne date ni à la nouvelle.
  - Aucun chemin de paramètre ne change.

## 0.115 - [#465](https://github.com/openfisca/openfisca-tunisia/pull/465)

* Évolution du système socio-fiscal.
* Périodes concernées : du 01/04/1999 au 31/07/2004.
* Zones impactées : `parameters/prelevements_sociaux/atmp`.
* Détails :
  - **Les 82 taux de cotisation des accidents du travail et des maladies professionnelles commencent le 1er avril 1999, et non le 1er août 2004.** Ce sont les taux de l'article 2 nouveau du décret n° 95-538, dans la rédaction de l'article premier du décret n° 99-1010 du 10 mai 1999 : ceux des employeurs affiliés à la CNSS, une fois opéré le transfert d'un point des cotisations du régime général au régime de réparation. Le décret entre en vigueur « à compter du 1er avril 1999 » (article 2). L'`index.yaml` portait déjà cette référence et cette date ; les taux, eux, ne portaient ni l'une ni l'autre, et commençaient au 1er août 2004 sans texte.
  - **Lecture sur pièce.** Les 37 secteurs et leurs sous-secteurs ont été lus à l'image dans les deux éditions du JORT n° 40 du 18 mai 1999 : pp. 733-734 de l'édition française, pp. 897-898 de l'édition arabe, qui fait foi. Les taux concordent d'une édition à l'autre, et **les 82 valeurs déjà versées sont toutes celles du décret** : aucune ne change. Chaque taux porte désormais sa référence, avec le numéro de son point dans l'article 2 nouveau.
  - **Aucun texte modifiant cette échelle après 1999 n'a été identifié** dans le répertoire des textes du Journal officiel ; cela n'en prouve pas l'absence. Aucun texte de taux daté de 2004 n'a été identifié non plus.
  - **Aucun résultat de calcul ne change.** Aucune formule ne lit ces paramètres. Un test nouveau, `tests/test_atmp_99_1010.py`, lit onze taux la veille et le jour de l'entrée en vigueur, et au 1er août 2004. Il est écrit en Python, parce qu'un test YAML ne porte que sur des variables.
  - **Un intitulé diffère d'une édition à l'autre.** Le point 14-3 est « industrie du cuir » dans l'édition française, « صناعة الأحذية » (industrie de la chaussure) dans l'édition arabe, qui fait foi. Le taux est le même ; le nom du paramètre, `industrie_du_cuir`, suit l'édition française et n'est pas changé ici.
  - Aucun chemin de paramètre ne change.
  - Numéro de version 0.115, pour suivre la 0.114 de la #460.

## 0.113 - [#461](https://github.com/openfisca/openfisca-tunisia/pull/461)

* Évolution du système socio-fiscal.
* Périodes concernées : du 19/07/1995 au 18/10/1996, et du 01/01/1998 au 30/11/1998.
* Zones impactées : `parameters/retraite/rtns/revenu_reference/jours_annuels_smag`.
* Détails :
  - **Le retour à 300 jours date du 1er janvier 1998, et non du 1er décembre 1998.** Le décret n° 96-1797 fixe la durée de travail à laquelle le SMAG est rapporté pour les non-salariés agricoles. Son article premier a été lu à l'image dans les deux éditions du JORT n° 82 du 11 octobre 1996. L'édition arabe (p. 2315) porte « 300 يوما في السنة بداية من غرة جانفي 1998 » ; l'édition française (p. 2021) porte « à compter du 1er décembre 1998 ». L'édition arabe fait foi : l'article premier de la loi n° 93-64 du 5 juillet 1993 publie les décrets en langue arabe, et dans une autre langue « uniquement à titre d'information ». Du 1er janvier au 30 novembre 1998, le paramètre passe donc de 260 à 300 jours, et la documentation perd les onze mois « sans texte ».
  - **Les 180 jours commencent le 19 octobre 1996, et non le 19 juillet 1995.** Le décret n° 96-1797 n'a pas de clause d'effet et ne dit pas à partir de quand les 180 jours s'appliquent. La date retenue est donc celle où il devient exécutoire : le fascicule a été déposé au siège du gouvernorat de Tunis le 14 octobre 1996, d'où le 19 octobre 1996 (loi n° 93-64, article 2).
  - **Du 19 juillet 1995 au 18 octobre 1996, la valeur est de 300 jours, celle du décret n° 95-1166.** Ce n'est pas une valeur reconduite sans source. L'article 7, alinéa 3 (p. 1487) et l'article 25 (p. 1488) du décret n° 95-1166 rapportent le SMAG à 300 jours par an. Ils ont été lus dans l'édition française et, à l'image, dans l'édition arabe (JORT n° 55 du 11 juillet 1995, pp. 1479-1480). Le décret est exécutoire le 19 juillet 1995. Sur cette période, le paramètre passe de 180 à 300 jours.
  - Chaque date porte désormais ses références dans les deux éditions, avec l'extrait du texte.
  - **Aucun résultat de calcul ne change.** Aucune formule ne lit ce paramètre. Un test nouveau, `tests_pension/formulas/test_rtns_jours_annuels_smag.py`, le lit la veille et le jour de chaque borne, et aussi au 1er décembre 1998. Il est écrit en Python, parce qu'un test YAML ne porte que sur des variables.
  - Aucun chemin de paramètre ne change.

## 0.112 - [#459](https://github.com/openfisca/openfisca-tunisia/pull/459)

* Évolution du système socio-fiscal.
* Périodes concernées : du 01/01/2016 au 31/12/2017, et du 01/01/2019 au 31/12/2019.
* Zones impactées : `parameters/retraite/rsna/salaire_reference/actualisation`.
* Détails :
  - **Verse les barèmes d'actualisation des salaires de 2016, 2017 et 2019**, que la 0.95 disait introuvables. Ce sont trois arrêtés du ministre des affaires sociales, que le répertoire des textes du Journal officiel ne connaît que sous leur intitulé arabe. Celui du 1er mars 2016 (JORT n° 20 du 8 mars 2016, p. 686) donne 55 coefficients, de 1961 à 2015. Celui du 10 avril 2017 (JORT n° 32 du 21 avril 2017, pp. 1497-1498) en donne 56, de 1961 à 2016. Celui du 5 mars 2019 (JORT n° 21 du 12 mars 2019, p. 783) en donne 58, de 1961 à 2018. Au total, 169 coefficients s'ajoutent aux 1 319 de la 0.95, soit 1 488.
  - **Chaque arrêté s'applique, selon son article 2, aux pensions dont le droit est ouvert à compter du 1er janvier de son année.** C'est la convention déjà suivie pour les autres barèmes. Jusqu'ici, le barème de 2015 valait pour 2016 et 2017, et celui de 2018 pour 2019. Les salaires de 2015 ont désormais un coefficient dès 2016, ceux de 2016 dès 2017 et ceux de 2018 dès 2019 : ils n'en avaient pas avant 2018, 2018 et 2020.
  - **Lecture sur pièce.** Les trois barèmes ont été lus à l'image, et leur couche texte concorde. L'édition française de 2016 imprime « 1l.77057 », « 1l.30686 » et « 1l.21149 » pour 1968, 1969 et 1970 ; l'édition arabe porte 11.77057, 11.30686 et 11.21149. **Aucune édition française du JORT n° 21 de 2019 n'a été trouvée** : l'adresse de l'édition française sur pist.tn sert le fascicule arabe. La référence renvoie donc à l'édition arabe, et l'intitulé français est une traduction.
  - **Contrôle croisé.** D'un arrêté au suivant, on compare le rapport des coefficients de deux années voisines. De 2015 à 2016, de 2017 à 2018 et de 2018 à 2019, tous les coefficients sont multipliés par un même facteur, à 2·10⁻⁵ près : aucune faute de lecture. De 2016 à 2017, les rapports changent pour la plupart des années. L'arrêté de 2017 est un recalcul : pour les salaires antérieurs à 2011, il revient aux rapports des barèmes de 2011 et de 2012, et il modifie ceux des salaires de 2012 et de 2013. La documentation disait que ce retour avait lieu en 2018 ; elle est corrigée.
  - **Il reste 2025 et 2026 sans arrêté identifié.** Ni l'intitulé dans le répertoire des textes, ni une recherche en plein texte dans les fascicules locaux de ces deux années n'en ont fait paraître un, ce qui n'en prouve pas l'absence. Le barème de 2024 continue donc de s'appliquer, et la documentation le dit.
  - **Aucun résultat de calcul ne change.** Aucune formule ne lit encore le barème : le salaire de référence du régime, depuis 1994, est la moyenne des meilleurs salaires bruts, sans actualisation. Un test nouveau, `tests_pension/test_actualisation_rsna_2016_2019.py`, lit les coefficients la veille et le jour de chaque date d'effet. Il est écrit en Python, parce qu'un test YAML ne porte que sur des variables.
  - Aucun chemin de paramètre ne change.
  - Numéro de version 0.112, pour suivre la 0.111 de la #458.

## 0.111 - [#458](https://github.com/openfisca/openfisca-tunisia/pull/458)

* Évolution du système socio-fiscal.
* Périodes concernées : revenus du 01/01/1983 au 31/12/1985.
* Zones impactées : `parameters/impot_revenu/contribution_personnelle_etat/plafond_cotisation`.
* Détails :
  - **La contribution personnelle d'État n'a pas de plafond pour les revenus de 1983 à 1985.** Le paramètre portait 60 % au 1er janvier 1983 et citait un « article 8 (nouveau) § II » de la loi n° 82-91. Or son article 9, lu à l'image (JORT n° 84 du 31 décembre 1982, pp. 2877-2878), réécrit l'article 8 du décret du 31 mars 1932 sans clause de plafonnement. Le tarif de 1983 atteint d'ailleurs 60,76 % puis 62,29 % de taux global. Le décret n° 84-1265, qui fixe le barème par tranches de 20 dinars, n'en rétablit pas. La valeur devient nulle au 1er janvier 1983 : c'est l'absence de plafond, non un plafond nul.
  - **Le plafond de 60 % est rétabli par l'article 8 de la loi n° 85-109** (loi de finances pour 1986, JORT n° 91 du 31 décembre 1985, p. 1731, paragraphe 2, lu à l'image). La loi, sans clause d'application aux revenus, est exécutoire le 2 janvier 1986, un jour franc après sa publication. Dans la convention du paramètre (années de revenus), le plafond vaut donc à compter des revenus de 1986 : **1er janvier 1986**, la date que porte déjà le tarif de la même loi dans `bareme`.
  - Aucune formule ne lit ce paramètre. Le test `tests/test_contribution_personnelle_etat.py::test_plafond_de_cotisation` change, parce que la nouvelle valeur est celle du texte : 1983 et 1985 lèvent désormais `ParameterNotFoundError` au lieu de rendre 0,60, 1986 rend 0,60, et 1982 garde 0,55.

## 0.110 - [#457](https://github.com/openfisca/openfisca-tunisia/pull/457)

* Évolution du système socio-fiscal.
* Périodes concernées : du 01/07/1982 au 18/07/1995.
* Zones impactées : `parameters/retraite/rtns/avant_1995`, `parameters/retraite/rtns/index`.
* Détails :
  - **Nouveau nœud `retraite/rtns/avant_1995`, les régimes des non-salariés antérieurs à la fusion de 1995**, en deux sous-nœuds par secteur. Les valeurs ont été lues à l'image au JORT n° 66 des 19-22 octobre 1982 (pp. 2193-2197) et au JORT n° 70 du 20 octobre 1989 (pp. 1653-1654). Elles valent du 1er juillet 1982, date d'effet énoncée par les deux décrets de 1982, au 19 juillet 1995. À cette date, le décret n° 95-1166 les abroge (article 39) et elles deviennent nulles.
  - **Secteur non agricole** (`non_agricole`, décret n° 82-1359) : âge de 65 ans, départ dès 60 ans avec une réduction de 0,5 % par trimestre (article 18) ; taux de 30 % à 120 mois, majoré de 0,5 % par période de trois mois, plafond de 80 % (article 20) ; invalidité à 30 % après 60 mois (article 21) ; minimum égal à la moitié du SMIG rapporté à 2 400 heures (article 22). Le décret n° 89-1611 remplace le 22 octobre 1989 (exécutoire un jour franc après sa publication du 20 octobre) les six classes en dinars (660 à 15 000 D, `classes_dinars`) par neuf classes en multiples du SMIG (2/3 à 15, `classes_smig`).
  - **Secteur agricole** (`agricole`, décret n° 82-1360) : âge de 65 ans et salaire de référence égal au SMAG de 300 jours (article 8) ; coefficients 1, 1,5 et 2 des trois catégories (article 5) ; allocation de vieillesse dès 10 trimestres en période transitoire (article 17). Le taux, la majoration, le plafond et le stage ne sont pas versés : le décret ne les énonce pas, ils viennent de la loi n° 81-6 par renvoi.
  - Aucun chemin existant ne change : les feuilles du régime fusionné restent au premier niveau de `retraite/rtns`, qui ajoute `avant_1995` à son ordre et récrit le paragraphe qui disait les régimes de 1982 « non versés ».
  - Aucun résultat ne change : rien ne lit ces paramètres. Un test nouveau, `tests_pension/formulas/test_rtns_avant_1995.py`, lit chaque paramètre la veille et le jour de chaque borne.

## 0.109 - [#456](https://github.com/openfisca/openfisca-tunisia/pull/456)

* Évolution du système socio-fiscal.
* Périodes concernées : du 01/04/1959 au 11/09/1985.
* Zones impactées : `parameters/retraite/cnrps/survivants`, `parameters/retraite/cnrps/maximum_annuites_liquidables`, `parameters/retraite/cnrps/pension_minimale`, `units.yaml`.
* Détails :
  - **Réversion et orphelins de la CNRPS sous la loi n° 59-18.** `survivants/taux_conjoint` commence le 1er avril 1959 à 50 % (article 31, § I, lu à l'image au JORT n° 8 de 1959, p. 97), avant les 75 % du 1er mai 1981 (loi n° 81-70) ; `survivants/taux_orphelin` commence le 1er avril 1959 à 10 % (article 31, § III), valeur que la loi n° 85-12 reprend. Le 1er avril 1959 est la date d'application aux fonctionnaires (article 52, rédaction de la loi n° 59-100), non la date de signature.
  - **Nouveau paramètre `retraite/cnrps/maximum_annuites_liquidables`** : 40 annuités du 1er avril 1959 (article 20, § III) au 11 septembre 1985 ; valeur nulle au 12 septembre 1985, la loi n° 85-12 (articles 35 et 38, lus à l'image) ne fixant aucun maximum.
  - **Nouveau nœud `retraite/cnrps/pension_minimale/indice_100`**, le plancher antérieur au SMIG : la pension ne peut être inférieure au traitement de l'indice 100 pour trente annuités, ni, en deçà, à 4 % du traitement par annuité dans la même limite (loi n° 59-18, article 22, § II) ; puis 60 % des émoluments globaux indiciaires de l'indice 100 au 1er juillet 1970 (décret-loi n° 70-1, article 22, § II nouveau et article 2, lus à l'image) ; valeurs nulles au 1er mai 1981, où la loi n° 81-70 exprime le plancher en SMIG. Unité nouvelle : `remuneration_indice_100`, enregistrée dans `units.yaml`.
  - La documentation de `survivants/plafond_cumul` et de `survivants/taux_partage_5_orphelins` ne dit plus la loi n° 59-18 « non lue » : elle décrit le plafond de 1959, assis sur la pension nette et résorbé sur les orphelins, qui n'est pas antéposé. La description de `pension_minimale` ne dit plus « en part de Smig ». Dans le même nœud, `minimum_garanti` renvoie à `indice_100` pour l'état antérieur au 1er mai 1981, et `allocation_vieillesse` et `duree_service_allocation_vieillesse` disent que la loi n° 59-18 ne connaît pas d'allocation de vieillesse, seulement le remboursement des retenues (article 49, § I), au lieu de la dire « non lue ».
  - Aucun chemin existant ne change. Aucun résultat ne change : les pensions de survivants de la CNRPS lisent aussi `plafond_cumul` et `taux_partage_5_orphelins`, qui commencent le 12 septembre 1985 ; un calcul antérieur échoue toujours, désormais sur ces deux paramètres au lieu de `taux_conjoint` et `taux_orphelin`. Aucun test existant ne change ; un test nouveau, `tests_pension/formulas/test_cnrps_avant_1985.py`, lit les paramètres la veille et le jour de chaque borne.

## 0.108 - [#453](https://github.com/openfisca/openfisca-tunisia/pull/453)

* Changement mineur.
* Détails :
  - **La documentation de `retraite/rsa/pension_min` rend compte de la recherche de sa source, sans en trouver.** La valeur de 0,4 SMAG n'est établie par aucun texte : ni les articles 45 à 88 de la loi n° 81-6, ni son rectificatif du 17 avril 1981, ni ses modificatifs (lois n° 89-73, 95-102, 96-66, 97-61 et 2007-43), ni aucun intitulé du Journal officiel ne portent de minimum de pension pour le régime des salariés agricoles. La valeur n'est pas modifiée : elle est lue par le calcul de la pension du régime, dont la revue doit décider s'il garde un plancher.
  - Aucune valeur, aucune date, aucun résultat ne change.

## 0.107 - [#452](https://github.com/openfisca/openfisca-tunisia/pull/452)

* Évolution du système socio-fiscal.
* Périodes concernées : du 01/02/1959 au 31/03/1959 ; du 12/03/2002 au 06/05/2002 ; du 31/12/2002 au 04/05/2003.
* Zones impactées : `parameters/retraite/rtfr`, `parameters/retraite/raci`, `parameters/prelevements_sociaux/cotisations_sociales/secteur_prive/rtfr`, `parameters/prelevements_sociaux/cotisations_sociales/secteur_prive/raci`, `parameters/retraite/cnrps/bareme_annuite`.
* Détails :
  - **Les textes de 2002 et 2003 deviennent exécutoires selon la loi n° 93-64, non selon la règle d'avant 1993.** Aucun des quatre textes ne porte de clause d'entrée en vigueur ; chacun devient exécutoire cinq jours après le dépôt de son fascicule au siège du gouvernorat de Tunis, le jour du dépôt n'étant pas compté (loi n° 93-64, article 2). Dépôts lus sur la dernière page de chaque fascicule : loi n° 2002-32 (RTFR), JORT n° 22/2002, déposé le 16 mars 2002, exécutoire le **21 mars 2002** ; décret n° 2002-916, JORT n° 35/2002, déposé le 2 mai, exécutoire le **7 mai 2002** ; loi n° 2002-104 (RACI), JORT n° 106/2002, déposé le 31 décembre 2002, exécutoire le **5 janvier 2003** ; décret n° 2003-894, JORT n° 34/2003, déposé le 30 avril, exécutoire le **5 mai 2003**.
  - **Pensions du RTFR** (`retraite/rtfr`, 14 paramètres) : du 17 au 21 mars 2002 — le 17 appliquait le jour franc d'avant 1993.
  - **Pensions du RACI** (`retraite/raci`, 26 paramètres) : les valeurs de la loi passent du 2 au 5 janvier 2003, celles du décret du 1er au 5 mai 2003 (taux, classes de revenu, heures annuelles du SMIG, référence du minimum).
  - **Cotisations du RTFR** : du 12 mars 2002, date de signature de la loi, au **7 mai 2002**. Les quatre valeurs par branche et par payeur croisent la clé employeur / salarié de la loi (article 7) et la ventilation par branche du décret (article 14) : elles n'existent qu'une fois les deux textes en vigueur. Conséquence mesurée : une simulation RTFR d'avril ou de mai 2002 rendait 3,226 D de cotisations salariales et 4,301 D de cotisations patronales pour un salaire de 1 000 D ; elle rend désormais 0 (un mois se lit au premier du mois). Juin 2002 est inchangé.
  - **Cotisations du RACI** : du 31 décembre 2002, date de publication, au **5 janvier 2003**. Conséquence mesurée : une simulation RACI de janvier 2003 rendait 110 D de cotisations salariales pour un revenu de 1 000 D ; elle rend désormais 0. Février 2003 est inchangé.
  - **Barème d'annuités de la CNRPS de 1959** (`retraite/cnrps/bareme_annuite`) : du 1er février, date de signature de la loi n° 59-18, au **1er avril 1959**, date à laquelle elle s'applique aux fonctionnaires (article 52, rédaction de la loi n° 59-100 du 20 août 1959). La référence cite désormais l'article 22, § I (2 % par annuité), l'article 20, § III (maximum de 40 annuités) et l'article 52, ainsi que la loi n° 59-100. Le barème rejoint le plafond du taux de 60 % (#444), qui commence le même jour. Aucun calcul de pension de la CNRPS n'aboutissant avant le 12 septembre 1985, aucun résultat ne change.
  - Aucun chemin de paramètre ne change. Aucun test existant ne change. Un test YAML nouveau, `tests/formulas/cotisations/dates_effet_rtfr_raci.yaml`, encadre les deux bornes de cotisation au mois près (mai et juin 2002, janvier et février 2003).

## 0.106 - [#450](https://github.com/openfisca/openfisca-tunisia/pull/450)

* Évolution du système socio-fiscal.
* Périodes concernées : du 01/01/1960 au 31/12/1975.
* Zones impactées : `parameters/prestations/contributives/prestations_familiales/af`.
* Détails :
  - **Le plafond trimestriel d'origine des allocations familiales est de 52,500 dinars, non de 500.** L'article 61, 2e alinéa, de la loi n° 60-30, lu à l'image dans les deux éditions du JORT n° 57 des 13-16 décembre 1960 (p. 1607 en français, p. 1945 en arabe), exclut du calcul « les parties des salaires, rémunérations ou gains […] dépassant 52 D, 500 par trimestre » ; l'édition arabe écrit « 500ر52 دينارا ». Le « 52 D, 500 » avait été lu comme une bande de 52 à 500 dinars. `af/plaf_trim` passe de 500 à 52,5 ; le passage à 72 dinars en 1976 (loi n° 75-82) est une hausse du plafond, non une baisse.
  - **Supprime `af/plancher_trim`.** Sa seule valeur, 52 dinars, venait de la même lecture ; aucun texte lu ne fonde un plancher d'assiette. Le paramètre n'est lu par aucune formule.
  - **La loi n° 60-30 entre en vigueur le 1er avril 1961 pour ses articles 52 et 61**, et non le 1er janvier 1960, date antérieure au texte lui-même. Son article 130 (p. 1612) fixe cette date, sauf pour les articles 1 à 33, 119, 124 à 126 et 129, d'application immédiate. Le plafond, les quatre taux de 15 % (`af/taux/enf1` à `enf4`) et le nombre maximal de quatre enfants (`af/nb_enfants_max`) commencent donc le 1er avril 1961 ; avant cette date, ils n'ont plus de valeur, le régime antérieur n'étant pas établi. La référence à l'article 61 cite la p. 1607 au lieu de la p. 1606.
  - Aucun résultat de calcul ne change : la variable `af` ne se calcule aujourd'hui pour aucune période. Le contrôle des valeurs reste dans `tests/test_prestations_familiales.py`, mis à jour aux bornes du 31 mars et du 1er avril 1961, du 31 décembre 1975 et du 1er janvier 1976.

## 0.105 - [#448](https://github.com/openfisca/openfisca-tunisia/pull/448)

* Évolution du système socio-fiscal.
* Périodes concernées : du 13/07/1995 au 18/07/1995.
* Zones impactées : `parameters/retraite/rtns`.
* Détails :
  - **Le décret n° 95-1166 prend effet le 19 juillet 1995, et non le 13.** Sans clause d'entrée en vigueur, il devient exécutoire cinq jours après le dépôt du fascicule au siège du gouvernorat de Tunis (loi n° 93-64, article 2) ; le JORT n° 55 du 11 juillet 1995 porte un dépôt le 14 juillet. La date du 13 appliquait le jour franc d'avant 1993. Les 23 paramètres du régime passent au 19 juillet : stage, âges, décote, taux, majoration, plafond, plancher, invalidité, dix classes, heures annuelles du SMIG et première valeur des jours annuels du SMAG.
  - **Le régime n'est pas né en 1995.** La documentation le disait « institué » par le décret n° 95-1166 ; les non-salariés sont couverts depuis le 1er juillet 1982 par les décrets n° 82-1359 (non agricole) et 82-1360 (agricole), que le décret de 1995 fusionne et abroge. La documentation décrit l'état de 1982 de chaque secteur, sans le verser : les deux secteurs différaient, et une valeur commune serait fausse pour l'un d'eux.
  - **Le plancher n'a pas été la seule indexation avant 2002**, contrairement à ce qu'écrivait sa documentation : depuis le décret n° 89-1611, le revenu de référence du secteur non agricole suit le SMIG jusqu'à la liquidation, et la pension est révisée par arrêté en cas de majoration du SMIG. Le plancher lui-même succède, au secteur non agricole, à un minimum de la moitié du SMIG (1982) ; il est créé en 1995 au secteur agricole.
  - Aucun calcul ne change : le régime des non-salariés n'est pas calculé.

## 0.104 - [#447](https://github.com/openfisca/openfisca-tunisia/pull/447)

* Évolution du système socio-fiscal.
* Périodes concernées : du 09/02/1997 au 15/02/1997.
* Zones impactées : `parameters/retraite/complementaire/survivants`.
* Détails :
  - **L'arrêté du 27 janvier 1997 prend effet le 16 février 1997, et non le 9.** Sans clause d'entrée en vigueur, il devient exécutoire cinq jours après le dépôt du fascicule au siège du gouvernorat de Tunis (loi n° 93-64, article 2) ; le JORT n° 11 du 7 février 1997 porte un dépôt le 11 février. La date du 9 appliquait le jour franc d'avant 1993. L'âge de 55 ans en deçà duquel le remariage suspend la pension du conjoint survivant commence donc le 16 février.
  - **La documentation des survivants décrit l'état de 1978 au passé**, et détaille les quatre articles récrits en 1997 : conjoint survivant, lien de mariage au décès, suspension, rétablissement et non-cumul, plafond égal à la pension du défunt.
  - Aucun calcul ne change : le régime complémentaire n'est pas calculé.

## 0.103 - [#446](https://github.com/openfisca/openfisca-tunisia/pull/446)

* Évolution du système socio-fiscal.
* Périodes concernées : à partir du 01/01/1981.
* Zones impactées : `parameters/retraite/rsa/survivants`.
* Détails :
  - **Verse les pensions de survivants du régime des salariés agricoles**, que l'arbre ne portait pas : loi n° 81-6, articles 60 à 69, en vigueur le 1er janvier 1981 (article 88), lus à l'image. Conjoint : 50 % de la pension du défunt (article 62). Orphelin : 20 %, 30 % s'il est orphelin de père et de mère (article 65).
  - **Âges des orphelins** (article 64) : 16 ans sans condition ; 21 ans en études, second degré ou supérieur. La loi n° 97-61, avec effet au 1er mai 1997 (article 2), distingue le secondaire, technique ou professionnel (21 ans) du supérieur sans bourse (**25 ans**). La loi n° 2007-43 (exécutoire le 2 juillet 2007) récrit le droit de la fille et supprime le mot « mineur » sans changer ces âges : ses références sont attachées sans valeur nouvelle.
  - **Remariage** : en 1981, il supprime la pension quel que soit l'âge (article 63) ; la loi n° 96-66, exécutoire le 4 août 1996 (dépôt le 30 juillet), ne la suspend plus qu'en cas de remariage avant **55 ans**, avec rétablissement. Le paramètre commence donc en 1996.
  - **Ce qui n'est pas une valeur est décrit dans la documentation du nœud** : veuve et veuf invalide devenus conjoint survivant, mariage antérieur à l'ouverture du droit devenu lien existant au décès, plafond du cumul passé de la « pension de référence du mari » à la pension du défunt (loi n° 96-66), fille sans ressources (lois n° 97-61 et 2007-43).
  - Aucun calcul ne change : ces paramètres sont nouveaux.

## 0.102 - [#445](https://github.com/openfisca/openfisca-tunisia/pull/445)

* Évolution du système socio-fiscal.
* Périodes concernées : le 01/07/2007.
* Zones impactées : `parameters/retraite/cnrps/depart_anticipe/sur_demande/cadre_commun`, `parameters/retraite/raci/survivants`, `parameters/retraite/rtfr/survivants`.
* Détails :
  - **La loi n° 2007-43 prend effet le 2 juillet 2007, et non le 1er.** Elle n'a pas de clause d'entrée en vigueur ; le fascicule n° 51 du 26 juin 2007 porte en dernière page son dépôt au siège du gouvernorat de Tunis le 27 juin 2007. Elle devient donc exécutoire cinq jours après, le jour du dépôt non compté (loi n° 93-64, article 2) : le 2 juillet. La date du 1er juillet prenait le dépôt à la date de publication.
  - **Départ anticipé sur demande de la CNRPS** : 57 ans et 37 ans de services à compter du 2 juillet 2007 (article 30 nouveau de la loi n° 85-12). Le 1er juillet 2007 relève encore de 55 ans et 35 ans.
  - **Orphelins des artistes (RACI) et des travailleurs à faibles revenus (RTFR)** : les références à la loi, attachées sans valeur nouvelle, étaient datées du 28 juin 2007, par la règle du jour franc qui ne vaut plus depuis 1993. Elles passent au 2 juillet. Leur intitulé est rétabli (« dans les secteurs public et privé et des régimes spéciaux »). Pour le RACI, seul l'article 3 est cité : l'article 4, qui supprime le mot « mineur », ne vise que la loi n° 81-6 et la loi n° 2002-32.
  - **Les paliers de cotisation de la loi** (article 1er, au 1er janvier et au 1er juillet 2007 à 2009) ont leur propre date énoncée et ne bougent pas.
  - **Aucun calcul ne change** : les variables du système des pensions sont annuelles et lisent les paramètres au 1er janvier ; l'exercice 2007 relevait déjà de 55 ans et 35 ans, l'exercice 2008 de 57 ans et 37 ans. Des tests YAML le fixent aux bornes, et un test Python lit les paramètres aux instants du 1er et du 2 juillet 2007.

## 0.101 - [#444](https://github.com/openfisca/openfisca-tunisia/pull/444)

* Évolution du système socio-fiscal.
* Périodes concernées : jusqu'au 11/09/1985.
* Zones impactées : `parameters/retraite/cnrps/plaf_taux_pension`, `parameters/retraite/cnrps/age_legal/civil/cadre_commun`, `parameters/retraite/cnrps/age_legal/civil/cadres_actifs`.
* Détails :
  - **Plafond du taux de pension CNRPS avant 1981** : 60 % à partir du 1er avril 1959 (loi n° 59-18, art. 22 § II), 80 % à partir du 1er juillet 1970 (décret-loi n° 70-1, art. 22 § II nouveau et art. 2). Le paramètre commençait au 1er mai 1981 ; la valeur de 1981 (loi n° 81-70) est conservée avec sa référence, comme reconduction.
  - **Âge du cadre commun** : la valeur de 60 ans datée du 1er février 1959, sans article, part désormais du 1er avril 1959, date à laquelle l'article 52 de la loi n° 59-18 ouvre les droits des fonctionnaires ; le 5 février 1959 est la date de signature. Références : article 9 § I (soixante ans d'âge et trente années de services) et décret n° 59-78 (limite d'âge de soixante ans), plus la loi n° 85-12, article 24, attachée au 12 septembre 1985 sans valeur nouvelle.
  - **Âge des cadres actifs** : la valeur de 55 ans datée du 1er février 1959 n'avait pas de texte — l'article 10 de la loi n° 59-18 ne permet qu'une réduction « de cinq ans au maximum », par décret de classement non lu. Elle part désormais du 12 septembre 1985, avec l'article 29 de la loi n° 85-12.
  - Aucun calcul ne change : les calculs CNRPS antérieurs au 12 septembre 1985 n'aboutissent toujours pas (openfisca/openfisca-tunisia-pension#36), et la formule du taux ne lit pas le plafond.

## 0.100 - [#443](https://github.com/openfisca/openfisca-tunisia/pull/443)

* Évolution du système socio-fiscal.
* Périodes concernées : jusqu'au 31/12/1994.
* Zones impactées : `openfisca_tunisia_pension/regimes/rsna`, `openfisca_tunisia_pension/variables/rsna`, `parameters/retraite/rsna/salaire_reference`.
* Détails :
  - **Le salaire de référence du régime des salariés non agricoles suit ses deux rédactions antérieures à 1994.** La formule unique (moyenne des dix meilleures années sur quarante, année courante comprise) s'appliquait à toutes les périodes ; elle ne vaut plus qu'à partir du 1er juillet 1994, et ses résultats y sont inchangés.
  - **Rédaction de 1974** (décret n° 74-499, art. 18 et 19, lus à l'image) : les salaires des trois ou des cinq années écoulées au 1er janvier de l'année d'ouverture du droit, divisés par 36 ou 60 mois, la période la plus avantageuse étant retenue. Quatre paramètres : `periode_courte_annees` (3), `periode_longue_annees` (5), `diviseur_court_mois` (36), `diviseur_long_mois` (60).
  - **Rédaction de 1990** (décret n° 90-1455, exécutoire le 23 septembre 1990) : l'article 18 nouveau retient dix années (`periode_annees`), l'article 19, non modifié, divise toujours par 36 ou 60 mois. Les deux articles ne se concilient pas : le calcul s'arrête sur une erreur explicite pour les exercices 1991 à 1994, plutôt que de rendre une valeur qu'aucun texte n'établit.
  - Les exercices étant annuels et datés du 1er janvier, l'exercice 1990 relève de la rédaction de 1974, les exercices 1991 à 1994 de celle de 1990, et l'exercice 1995 de celle de 1994.
  - **Résultats qui changent** : tout salaire de référence RSNA des exercices 1974 à 1994. Aucun test existant ne portait sur ces exercices.
  - **Avant 1974, le salaire de référence vaut désormais zéro**, faute de formule : le régime de pensions du décret n° 74-499 ne prend effet qu'au 1er janvier 1974, et le décret n° 71-452 qui le précédait servait un forfait, sans salaire de référence. La formule unique rendait jusqu'ici une moyenne pour ces exercices aussi.
  - La limite de six SMIG par année n'est appliquée par aucune des trois rédactions du calcul : c'est une correction distincte.
  - Tests : `tests_pension/formulas/rsna/salaire_de_reference.yaml` (sept cas, dont 1995 et 2011, identiques avant et après) ; `tests_pension/formulas/test_salaire_reference_rsna_1990.py` pour l'erreur des exercices 1991 à 1994, qu'un test YAML ne sait pas attendre.

## 0.99 - [#442](https://github.com/openfisca/openfisca-tunisia/pull/442)

* Évolution du système socio-fiscal.
* Périodes concernées : à partir du 01/01/1974.
* Zones impactées : `parameters/retraite/rsna/salaire_reference/limite_multiple_smig`, `parameters/retraite/rsna/salaire_reference/limite_heures_annuelles`.
* Détails :
  - **Verse la limite dans laquelle les salaires entrent dans le salaire moyen de référence du régime des salariés non agricoles** : six fois le SMIG rapporté à une durée d'occupation annuelle de 2 400 heures (décret n° 74-499, art. 18, lu à l'image). Deux paramètres, le multiple (unité `smig`) et la durée (unité `heure`), datés du 1er janvier 1974.
  - La valeur ne change pas ensuite : le décret n° 90-1455 (23 septembre 1990) et le décret n° 94-1429 (1er juillet 1994, qui précise le SMIG du régime de 48 heures) reprennent la limite ; leurs références sont attachées sans valeur nouvelle.
  - Aucun calcul ne change : le salaire de référence calculé par le système des pensions n'applique pas encore cette limite, et la cotisation au régime complémentaire, dans le système fiscal, garde sa constante (voir #399).

## 0.98 - [#440](https://github.com/openfisca/openfisca-tunisia/pull/440)

* Évolution du système socio-fiscal.
* Périodes concernées : à partir du 01/01/1974.
* Zones impactées : `openfisca_tunisia_pension/variables/survivants`.
* Détails :
  - **Le système des pensions calcule les pensions de survivants du régime des salariés non agricoles**, qu'il ne calculait pas : seules celles de la CNRPS existaient. Les paramètres `retraite.rsna.survivants` étaient versés et datés, mais aucune formule ne les lisait.
  - Nouvelles variables : `rsna_taux_reversion`, `rsna_pension_de_reversion` et `rsna_pension_orphelins_totale`, et deux variables d'entrée, `rsna_pension_reference_deces` (la pension dont le défunt bénéficiait ou aurait dû bénéficier) et `nombre_orphelins_pere_et_mere_eligibles` (défaut 0). Les entrées `age_deces`, `conjoint_survivant_eligible` et `nombre_orphelins_eligibles`, déjà utilisées pour la CNRPS, sont reprises.
  - **1974** (décret n° 74-499, art. 31, 34 et 38) : la moitié au conjoint, un cinquième par orphelin, trois dixièmes pour l'orphelin de père et de mère ; le total ne dépasse pas la pension de l'assuré, les pensions d'orphelins étant réduites.
  - **À partir du 19 février 1981** (décret n° 81-188, art. 2, art. 31 al. 2 ajouté ; exécutoire un jour franc après sa publication du 17 février) : le taux du conjoint est relevé « à concurrence de 75 % » tant que le total des pensions du conjoint et des orphelins ne dépasse pas la pension de l'assuré. Sans orphelin, 75 % ; avec un orphelin (30 %), 70 % ; avec deux orphelins ou plus, la moitié, et les orphelins sont réduits. La lecture du texte est discutée dans la PR.
  - Aucun résultat existant ne change : les variables sont nouvelles, et les nouvelles entrées ont des valeurs par défaut neutres.
  - Tests : `tests_pension/formulas/rsna/survivants.yaml`, dix cas, dont la borne de février-mars 1981.

## 0.97 - [#449](https://github.com/openfisca/openfisca-tunisia/pull/449)

* Évolution du système socio-fiscal.
* Périodes concernées : à partir du 01/01/1974.
* Zones impactées : `parameters/retraite/rsna/invalidite`.
* Détails :
  - **Verse les paramètres de la pension d'invalidité du régime des salariés non agricoles**, que l'arbre ne portait pas, alors que quatre régimes à renvoi (non-salariés, Tunisiens à l'étranger, faibles revenus, artistes) portaient déjà les leurs. Section 4 du décret n° 74-499, lue à l'image.
  - Stage de 60 mois depuis 1974 (art. 21 b)) ; la condition de six mois au cours des douze derniers, présente en 1974, disparaît avec le décret n° 81-188 : référence attachée sans valeur nouvelle.
  - Taux de base : 40 % au 1er janvier 1974 (art. 22 al. 1), 50 % au 19 février 1981 (décret n° 81-188, exécutoire un jour franc après sa publication).
  - Majoration : 2 % par période entière de 12 mois au-delà de 120 mois en 1974 (art. 22 al. 2) ; 0,5 % par période de 3 mois au-delà de 180 mois au 22 juillet 1982 (décret n° 82-1030, art. 4). La majoration de 1974 se compte par années entières, et n'est donc pas versée comme 0,5 % par trimestre : elle est décrite par deux paramètres, `majoration` et `periode_majoration_mois`.
  - Plafond de 80 % depuis 1974, reconduit en 1982 ; bonification de 20 % pour tierce personne (art. 23).
  - Aucun calcul ne change : le système des pensions ne calcule pas la pension d'invalidité du régime.

## 0.96 - [#439](https://github.com/openfisca/openfisca-tunisia/pull/439)

* Évolution du système socio-fiscal.
* Périodes concernées : du 01/01/1974 au 31/12/2002.
* Zones impactées : `parameters/prelevements_sociaux/cotisations_sociales/secteur_prive/rsna/cotisations_employeur/retraite`, `parameters/prelevements_sociaux/cotisations_sociales/secteur_prive/rsna/cotisations_salarie/retraite`.
* Détails :
  - **La branche pensions du régime des salariés non agricoles commence en 1974, et non plus en 2003.** Elle additionne deux ressources du décret n° 74-499 : la cotisation propre de l'article 9 et la quote-part de l'article 5 b), prélevée sur le taux global des régimes de la loi n° 60-30. Avant cette version, toute cotisation de retraite RSNA antérieure au 1er janvier 2003 valait zéro.
  - **La quote-part**, en vingtièmes de « la masse des cotisations patronales et ouvrières » : 1,25/20e au 1er janvier 1974, 4,25/20e au 1er janvier 1988 (décret n° 88-1137, art. 2), 6,25/20e au 1er janvier 1994 (décret n° 94-1429, art. 2), 7,25/20e au 1er janvier 2003 (valeur existante). Toutes ces dates sont énoncées par les textes.
  - **La cotisation propre** : 3,75 % en 1974, dont 2,5 % patronaux et 1,25 % ouvriers. Le décret n° 94-1429 la porte à 5,75 %, mais ne rend la part ouvrière exigible que par paliers : 1,75 %, 2,25 % et 2,75 % aux 1er juillet 1994, 1995 et 1996. Ce sont ces taux exigibles qui sont versés. Le décret n° 97-555 récrit l'article 9 à 5,25 %, dont 2,75 % ouvriers, avant l'échéance du palier de 3,25 % prévu au 1er juillet 1997, qui n'a donc jamais couru. Ce décret ne change aucune valeur : il est cité, avec sa date exécutoire au plus tôt le 9 avril 1997.
  - **Partage de la quote-part.** Aucun texte ne le fixe : la quote-part est prélevée sur une masse commune. Jusqu'en 1997, le taux global est de 15 points patronaux et 5 points ouvriers, et le partage versé est celui de la masse (trois quarts, un quart). Depuis la loi n° 97-4 (18 %, 13/5), la quote-part est lue « en points », comme la valeur de 2003 et comme la caisse la lit, et répartie selon la clé 13/18. La documentation chiffre la lecture littérale (6,25/20 × 18 = 5,625 points de 1997 à 2002, 6,525 points depuis 2003, soit 11,775 % pour la branche au lieu de 12,5 %).
  - Valeurs de la branche, employeur / salarié : 3,4375 / 1,5625 % en 1974 ; 5,6875 / 2,3125 % en 1988 ; 7,1875 / 2,8125 % au 1er janvier 1994 ; part salariale à 3,3125, 3,8125 et 4,3125 % aux 1er juillet 1994, 1995 et 1996 ; 7,0139 / 4,4861 % au 4 février 1997 ; inchangé depuis 2003.
  - **Un résultat existant change** : le test « Premier mois d'application » de la réduction conventionnelle (octobre 1996) attendait une cotisation patronale nulle, plancher compris, parce que la branche pensions était vide avant 2003. Elle vaut désormais 64,097 dinars pour 1 000 dinars de salaire — fonds spécial de l'État, accidents du travail et pensions, moins les deux points de la réduction. Le test est renommé et sa valeur écrite en clair. Le commentaire de la formule, qui justifiait le plancher par l'absence de la branche pensions, est mis à jour.
  - Tests de bornes ajoutés dans `tests/formulas/cotisations/cotisation_retraite.yaml`, de décembre 1973 à janvier 2003.

## 0.95 - [#438](https://github.com/openfisca/openfisca-tunisia/pull/438)

* Évolution du système socio-fiscal.
* Périodes concernées : à partir du 01/07/1994.
* Zones impactées : `parameters/retraite/rsna/salaire_reference/actualisation`.
* Détails :
  - **Verse le barème d'actualisation des salaires du régime des salariés non agricoles** : 28 arrêtés annuels du ministre des affaires sociales, du 17 novembre 1994 au 16 juillet 2024, soit 1 319 coefficients. Un paramètre par année de salaire, de 1961 à 2023 ; ses valeurs successives sont celles des arrêtés successifs, chacun applicable aux pensions dont le droit est ouvert à compter du 1er janvier de son année — le premier à compter du 1er juillet 1994.
  - **Lecture sur pièce.** Vingt-six barèmes viennent de la couche texte des fascicules, dont six à police décalée, décodée. Celui de 1996, sans couche texte, et celui de 2024, inséré en image, ont été lus à l'image ; l'océrisation du second avait changé 2,74285 en 2,14285. Celui de 1994 a été relu à l'image. Un contrôle croisé compare, d'un arrêté au suivant, le rapport des coefficients de deux années voisines : aucun écart isolé, signe d'une faute de lecture, ne subsiste.
  - **Le barème n'est pas une simple chaîne** : il a été recalculé en 2004, 2011 et 2013, et les valeurs sont versées telles que publiées. La documentation le décrit.
  - **Aucun arrêté retrouvé pour 2016, 2017, 2019 et 2025** : les valeurs du barème précédent sont conservées, et la documentation le signale.
  - Numéro de version 0.95, pour suivre la 0.94 de la #437.

## 0.94 - [#437](https://github.com/openfisca/openfisca-tunisia/pull/437)

* Évolution du système socio-fiscal.
* Périodes concernées : à partir du 01/01/1974.
* Zones impactées : `parameters/retraite/rtns`, `parameters/retraite/rtte`, `parameters/retraite/rtfr`, `parameters/retraite/raci`, `parameters/retraite/rsaa`, `parameters/retraite/complementaire`, `units.yaml`.
* Détails :
  - **Verse les paramètres de pension de six régimes du secteur privé dont l'arbre ne portait que les cotisations**. D'abord quatre régimes à renvoi : les travailleurs non salariés (décret n° 95-1166), les travailleurs tunisiens à l'étranger (décret n° 89-107), les travailleurs à faibles revenus (loi n° 2002-32) et les artistes, créateurs et intellectuels (loi n° 2002-104, décret n° 2003-894). Tous les textes sont lus sur pièce : plusieurs fascicules ont une couche texte décalée, décodée ; celui de 1989 n'en a pas, et a été océrisé puis relu à l'image.
  - **Le renvoi au régime non agricole est partiel, et ce sont ses exceptions qui sont versées.** L'article premier du décret rend applicables les articles 20 à 38, 46 à 52, 54 et 57 du décret n° 74-499, mais l'article 22 réserve les dispositions particulières des articles 23 à 31. Les survivants et la liquidation viennent donc du régime non agricole, et ne sont pas recopiés. La pension de vieillesse, elle, est propre au régime : stage de 40 trimestres, âge de 65 ans, départ possible dès 60 ans avec une décote de 0,5 % par trimestre, taux de 30 % majoré de 0,5 % par trimestre au-delà de 40, plafond de 80 %.
  - **Deux valeurs diffèrent de celles que le renvoi aurait importées.** La pension d'invalidité est de 30 %, et non de 50 % comme au régime non agricole ; le plancher est de 30 % du salaire minimum annuel, et non des deux tiers.
  - **Le calcul part d'une classe, non d'un salaire.** Dix classes de revenus, de coefficient 1 à 18, multiplient le SMIG du régime de 48 heures rapporté à 2 400 heures par an, ou le SMAG rapporté à un nombre de jours qui a varié. Le barème est le même pour les deux secteurs : ses coefficients n'ont donc pas d'unité. Une unité `heure` est enregistrée pour les 2 400 heures.
  - **Le nombre de jours du SMAG est une série.** Le décret n° 96-1797 fixe 180 jours jusqu'au 31 décembre 1996, 260 jours en 1997, et 300 jours à compter du 1er décembre 1998. Il ne dit rien du 1er janvier au 30 novembre 1998 : aucune valeur n'est inventée pour ces onze mois, et la documentation le signale.
  - **Deux incohérences du texte sont versées telles quelles**, après relecture sur deux extractions du fascicule. L'article 27 ouvre l'invalidité à 20 trimestres mais ne la majore qu'au-delà de 40 ; l'article 28 renvoie aux « articles 23 et 26 » pour un stage que porte l'article 27.
  - **Ce qui n'est pas versé** : la revalorisation, qui est une règle — un arrêté de 1998, puis une indexation automatique depuis le décret n° 2002-3018 — et les tableaux de conversion des anciens régimes des travailleurs indépendants (articles 37 et 38).
  - **Les travailleurs tunisiens à l'étranger** (à partir du 19 janvier 1989) : même technique de renvoi que les non-salariés, six ans plus tôt — survivants et liquidation viennent du régime non agricole. Propres au régime : 65 ans ou 60 avec décote de 0,5 % par trimestre, 30 % à 120 mois, majoration de 0,5 % par trimestre, plafond de 80 % ; invalidité à 60 mois ; **plancher à la moitié du SMIG annuel**. Quatre classes, de coefficient 2, 4, 6 et 9 du SMIG, lues à l'image : l'océrisation les avait perdues.
  - **Les travailleurs à faibles revenus** (à partir du 17 mars 2002) : 65 ans, 120 mois de cotisations, 30 % du salaire minimum du secteur, majoration de 0,5 % par trimestre et plafond de 80 % — ces deux derniers sur le salaire de cotisation, qui n'est que les deux tiers du salaire minimum : deux bases distinctes, que la documentation distingue. Invalidité à 60 mois et 30 %, avec 20 % pour tierce personne. Survivants propres : 50 % au conjoint, remariage suspensif avant 55 ans, 30 % collectifs aux orphelins jusqu'à 16, 21 ou 25 ans. La loi n° 2007-43 récrit l'article des orphelins sans en changer les âges : ses références sont attachées sans valeur nouvelle.
  - **Les artistes, créateurs et intellectuels** : l'âge (65 ans), le stage (40 trimestres) et le minimum viennent de la loi, à partir du 2 janvier 2003 ; le taux (30 %) et les classes, du décret, à partir du 1er mai 2003. **Le minimum est un montant fixe, 200 dinars par mois**, seul plancher en dinars des pensions du secteur privé. Dix classes propres au régime, de coefficient 2 à 18, qui ne multiplient que le SMIG : elles portent l'unité `smig`.
  - **Une phrase de la loi des artistes n'est pas versée**, faute de pouvoir se lire sans interprétation : l'article 20 majore le taux du conjoint « de 75 % de la pension [...] en cas d'existence d'enfants bénéficiaires ». La documentation en cite le texte et les deux lectures possibles.
  - **Le régime agricole amélioré** (à partir du 1er octobre 1989, loi n° 89-73) renvoie au régime des salariés agricoles « dans la mesure où il n'y est pas dérogé » : âge, stage, taux et plafond viennent de `retraite.rsa`. Ses dérogations sont versées : un trimestre est validé à 50 fois le SMAG journalier, le salaire de référence est limité à 6 fois le SMAG annuel de 300 jours, et le plancher est de la moitié de ce SMAG annuel.
  - **Le régime complémentaire** (à partir du 1er janvier 1974, règlement publié par arrêté du 18 novembre 1978) : seules ses valeurs stables sont versées — cotisation contractuelle de 18 % du salaire de base, due au minimum sur un salaire égal à la moitié du SMIG, réversion de 50 %, 20 % par orphelin, 30 % par orphelin de père et de mère. **Le salaire de référence et la valeur du point, qui font la pension, ne le sont que pour la période initiale** : de 0,342 dinar en 1961 à 0,838 en 1976 pour le salaire de référence, 0,116 dinar au premier semestre 1977 pour le point (annexe I, lue à l'image). Au-delà, ils sont fixés chaque année par décision du directeur général de la CAVIS, puis de la CNSS, qui ne paraît pas au Journal officiel : une valeur nulle marque la fin de chaque série publiée. Les séries reprennent en 2009 d'après une source secondaire, secu.tn, citée comme telle : point de 0,356 dinar en 2009 à 0,414 depuis 2019, salaire de référence de 2,495 dinars en 2009 à 2,782 depuis 2022 ; de 1977 à 2009, aucune valeur n'est connue. L'arrêté du 27 janvier 1997 est versé aussi : le remariage du conjoint survivant ne supprime plus la réversion, il la suspend s'il intervient avant 55 ans.

## 0.93 - [#434](https://github.com/openfisca/openfisca-tunisia/pull/434)

* Amélioration technique.
* Zones impactées : `parameters/retraite`, `openfisca_tunisia_pension`, `openfisca_tunisia/sous_ensembles.py`.
* Détails :
  - **openfisca-tunisia-pension rejoint ce dépôt.** Un seul arbre de paramètres, sous `openfisca_tunisia/parameters/`, et deux systèmes socio-fiscaux qui n'en lisent chacun qu'une partie : le système fiscal tout sauf `retraite`, le système des pensions `retraite` et `marche_travail`. Les listes sont déclarées dans `openfisca_tunisia/sous_ensembles.py`, et un test refuse tout sous-arbre qu'aucun système ne lit.
  - **L'histoire de la pension est conservée** : `git log --follow` retrouve chacun de ses fichiers jusqu'à son premier commit.
  - **Aucune valeur ne change.** Des références prises avant la fusion le vérifient : les 29 359 feuilles du système fiscal et les 93 de `retraite` sont identiques, à 32 dates. Le système fiscal lit désormais une liste explicite de sous-arbres au lieu du répertoire entier, sans quoi il aurait lu `retraite` en silence ; les 31 195 nœuds et feuilles qu'il charge ont gardé leurs noms, leurs types et leurs métadonnées.
  - **Un défaut réel corrigé au passage.** La pension lisait `marche_travail` dans un openfisca-tunisia 0.80, figé par son propre verrou : sa CI testait contre un SMIG vieux de douze versions — en 2026, 528,32 dinars pour le SMIG 48 h mensuel au lieu de 554,736. Elle lit maintenant le même arbre que le système fiscal.
  - **Chaque système garde ses entités.** Elles portent les variables, et les deux `age` ne se définissent pas de la même façon : mensuel et calculé côté fiscal, annuel et saisi côté pension. Un test construit les deux systèmes dans un même processus et vérifie qu'aucun ne capture les entités de l'autre.
  - **Installation.** `pip install 'openfisca-tunisia[pension]'` apporte numba, en version 0.67 au moins : les versions antérieures plafonnent numpy sous 2.5, et 0.67 permet aux deux systèmes de partager numpy 2.5.3. Sans l'extra, le système fiscal fonctionne seul, et importer la pension échoue avec un message qui dit quoi installer.
  - **Trois corrections d'outillage.** Les métadonnées de paquet de la pension sont lues sur la distribution `openfisca-tunisia` : openfisca-core les cherchait sous le nom du paquet d'import et aurait annoncé une version 0.0.0. `tools.py` est exclu de la réécriture des assertions de pytest, qui empêchait numba de le compiler. Le test d'API, qui se terminait par `exit $?` après `kill` et ne pouvait donc jamais échouer, vérifie désormais les deux systèmes et renvoie le résultat de ses contrôles.
  - L'ancien CHANGELOG de la pension est conservé sous `docs/pension/CHANGELOG.md`.

## 0.92 - [#433](https://github.com/openfisca/openfisca-tunisia/pull/433)

* Amélioration technique.
* Zones impactées : `parameters/impot_societes`.
* Détails :
  - **Rétablit ce que la #430 avait retiré et que la #432 a réintroduit en fusionnant.** La #432 était coupée d'une branche antérieure à la #430 ; sa passe de casse a touché les deux mêmes fichiers, de sorte que sa version — celle d'avant la #430 — l'a emporté à la fusion. `impot_societes/index.yaml` a retrouvé son paragraphe sur les trois entités du modèle, et `taux/pme.yaml` sa phrase sur la formule qui ne lirait pas les seuils. Les deux repartent, cette fois en bas de casse.
  - **Deux tests garantissent que cela ne se reproduise pas**, dans `tests/test_parametres_lisibles.py`. Le premier refuse toute mention d'une variable, d'une formule ou d'une entité dans la prose d'un paramètre ; le second refuse l'emphase par capitales. Les deux ont été éprouvés sur la régression réelle avant d'être versés : ils échouent sur elle, et passent une fois corrigée.
  - Les deux tests ne lisent que la **prose** — blocs `documentation` et champs `note`. Les `title`, les `description` et les valeurs portent des codes qui sont des données, et restent hors de leur portée.

## 0.91 - [#432](https://github.com/openfisca/openfisca-tunisia/pull/432)

* Amélioration technique.
* Zones impactées : `parameters`.
* Détails :
  - **L'emphase par capitales quitte la prose des paramètres.** Un millier de mots, dans 105 fichiers, criaient une rubrique — « DATE CORRIGÉE », « SANS TEXTE », « PARAMÈTRE AJOUTÉ » — ou ouvraient un paragraphe en majuscules. C'est une convention de commentaire de code, non de notice : elle n'a pas sa place dans un magasin de valeurs, où le lecteur vient chercher le droit et non le ton de celui qui l'a versé.
  - **Seule la casse change.** Un contrôle programmatique compare chaque fichier avant et après en bas de casse intégrale : aucun écart. Aucun mot n'est ajouté, retiré ni déplacé, et les 2 447 fichiers de paramètres restent valides.
  - **La portée est la prose seule** : les blocs `documentation` et les champs `note`. Les `title`, les `description` et les valeurs portent des codes qui sont des données — `C/D`, `HU`, `A1+300/A2+270`, la mention « NON sommee » des grilles de la fonction publique — qu'une mise en bas de casse aurait abîmés.
  - **Les sigles et les chiffres romains sont préservés**, y compris sous élision : `l'IRPP`, `d'IS`, `L'URL`, `JORT`, `SMIG`, `CNSS`, `C.N.R.P.S`, `l'article 49 § II`.

## 0.90 - [#431](https://github.com/openfisca/openfisca-tunisia/pull/431)

* Amélioration technique.
* Zones impactées : `parameters/impot_revenu`, `parameters/prelevements_sociaux`, `parameters/prestations`.
* Détails :
  - **Douze fichiers de paramètres cessent de se documenter par le modèle**, après les deux de la PR #430. Un arbre de paramètres est un magasin de valeurs datées : il doit pouvoir vivre comme une base indépendante des formules, et se lire avec le seul texte de droit. Aucune valeur, aucune date d'effet, aucune référence et aucune description ne sont modifiées — seuls les blocs `documentation` changent.
  - **Pourquoi ces phrases sont un risque et non un service.** Elles nomment des variables, des entités et des formules, c'est-à-dire l'état du modèle à une date ; le droit qu'elles entourent, lui, ne bouge pas. L'issue openfisca-tunisia-pension#46 est née de six mentions du même genre, dont cinq étaient devenues fausses après qu'une version eut branché les formules qu'elles disaient absentes.
  - **Rien de substantiel n'est perdu.** Chaque fait qui décrivait un défaut du modèle était déjà suivi par une issue, et la documentation y renvoie désormais plutôt que de le décrire : #389 pour le nom trompeur de `interets_emprunts_obligataires/plaf.yaml`, qui porte en réalité le plafond global de l'article 39 § II ; #387 pour la coïncidence des deux seuils de 5 000 dinars ; #391 pour le plafond de rang des allocations familiales.
  - **Le fait juridique, lui, est conservé ou renforcé** : l'abrogation du paragraphe V de l'article 40 aux revenus de 2014, la clôture du seuil d'exonération aux revenus de 2017, la correction de la valeur de 1990 de la majoration d'assurance vie, la nature trimestrielle de la prise d'effet de la réduction conventionnelle — autant de choses qui se disent sans nommer une variable.
  - **Le déplacement de 0,0278 point** entre pensions et prestations familiales du RSNA reste documenté et reste sans texte : c'est la valeur versée qui le porte, et non « le modèle ».

## 0.89 - [#430](https://github.com/openfisca/openfisca-tunisia/pull/430)

* Amélioration technique.
* Zones impactées : `parameters/impot_societes`.
* Détails :
  - **Deux paramètres cessent de se documenter par le modèle.** Un fichier de paramètre porte une valeur du droit : il doit pouvoir se lire avec le texte seul, sans rien savoir des formules ni des entités. Aucune valeur, aucune date d'effet et aucune référence ne sont modifiées.
  - `impot_societes/index.yaml` affirmait qu'« aucune variable ne lit cet arbre » et énumérait les trois entités du modèle. Le fait est exact, mais il décrit le modèle et non le droit — et une telle phrase se périme : l'issue openfisca-tunisia-pension#46 est née de six mentions du même genre, dont cinq étaient devenues fausses après qu'une version eut branché les formules qu'elles disaient absentes. Le fait est désormais consigné dans l'issue #429.
  - `impot_societes/taux/pme.yaml` justifiait de ne pas verser les seuils de chiffre d'affaires par le fait qu'« aucune formule ne les lirait ». Le motif juridique suffit et demeure : les seuils qualifient la société et non la date, et sont énoncés avec le taux qu'ils conditionnent.

## 0.88 - [#428](https://github.com/openfisca/openfisca-tunisia/pull/428)

* Évolution du système socio-fiscal.
* Périodes concernées : à partir du 01/01/1990.
* Zones impactées : `parameters/impot_societes`.
* Détails :
  - Verse l'**impôt sur les sociétés** sous `impot_societes` : six taux et quatre paramètres de minimum d'impôt, là où le modèle n'en portait aucun.
  - **Un magasin de valeurs, sans formule ni entité.** Le modèle n'a pas d'entité « société » et n'en acquiert pas ici. Un arbre de paramètres est un stock de valeurs datées, indépendant des variables : ces paramètres sont versés comme référence sourcée, et aucun résultat existant ne change.
  - **Le taux de droit commun, sur trente-cinq ans** : **35 %** à l'origine (code annexé à la loi n° 89-114, art. 49 § I), **30 %** pour les bénéfices à compter de 2007 (loi n° 2006-80, article premier § 1, date d'effet fixée par son art. 19), **25 %** à compter de 2014 (loi n° 2013-54, art. 18 § 1), **15 %** à compter de 2021 (loi n° 2020-46, art. 14 §§ 1 et 28), **20 %** à compter de 2024 (loi n° 2024-48, art. 37 § 1).
  - **Le palier de 15 % est invisible dans le code consolidé**, une valeur postérieure l'ayant recouvert : seul le texte de la loi de finances pour 2021 l'atteste. Lire la série 25 % → 20 % comme une baisse continue serait doublement faux — le taux a d'abord chuté de dix points, puis remonté de cinq.
  - **Le taux réduit de 10 % n'a jamais bougé** depuis 1990. Ce qui a changé est son champ, que l'art. 23 de la loi n° 2015-53 limite aux bénéfices de l'activité principale : un périmètre se resserre à taux constant, ce qui se porte en documentation et non en valeur datée.
  - **Un taux de 20 % pour les petites et moyennes sociétés**, sous seuils de chiffre d'affaires de 1 million et 500 mille dinars, a vécu trois exercices — 2018 à 2020. Institué par la loi n° 2017-66 (art. 15), il est abrogé par la loi n° 2020-46 (art. 14 § 2) : le paramètre est donc **clos par une valeur nulle** en 2021, ce qui est un fait de droit et non une lacune.
  - Deux niveaux majorés : **35 %** sectoriel (neuf secteurs énumérés par la loi n° 2006-80, art. 1er § 2 — la valeur ne change pas en 2007, sa nature si : de droit commun elle devient sectorielle) et **40 %** pour les banques et les assurances, à compter des bénéfices de 2024. Ce 40 % est l'œuvre de la loi n° 2024-48 (art. 37 § 2), **non** de la loi n° 2018-56 : la refonte de 2018 maintenait expressément les banques et les assurances au niveau de 35 %.
  - **Un taux qui n'est pas versé parce qu'il n'a jamais existé en fait** : celui de **13,5 %**. Créé par la loi n° 2018-56 (art. 14) pour une douzaine d'industries, étendu aux services à forte valeur ajoutée par la loi n° 2019-78 (art. 26), il était différé aux bénéfices de 2021 par l'art. 18 de la loi n° 2018-56 — et la loi n° 2020-46 l'a abrogé (art. 14 §§ 3 et 16) pour ces mêmes bénéfices de 2021. Institué, étendu, abrogé, puis applicable : il est mort avant sa date d'entrée en vigueur et n'a régi **aucun** exercice.
  - **Un taux d'option sur le prix de cession**, pour la plus-value de l'article 45 § II : **10 %** pour les plus-values réalisées à partir de 2021 (loi n° 2020-46, art. 14 § 11), **15 %** à partir de 2024 (loi n° 2024-48, art. 37 § 1, dont le § 16 fixe l'effet aux bénéfices réalisés à compter du 1er janvier 2024). Son état antérieur à 2021 n'est pas versé : un taux de 15 % existait alors, mais ni le texte qui l'a institué ni sa date d'effet n'ont été établis.
  - **Le minimum d'impôt de l'article 49 § II**, assis sur le chiffre d'affaires : taux de 0,1 % jusqu'en 2013, dédoublé en 0,2 % / 0,1 % par la loi n° 2013-54 (art. 48 § 2) ; planchers portés de 250 et 100 dinars à 350 et 200 (loi n° 2010-58, art. 38) puis à 500 et 300, où ils sont restés. L'article 16 de la loi n° 2018-56 a réécrit les deux minima d'un même geste — son § 3 celui de l'article 49 § II, son § 1 celui de l'article 44 § II — en supprimant des deux côtés le mot « local » de l'assiette.
  - **Trois homonymes dont la documentation avertit**, faute de quoi ils seront reconfondus : le minimum de l'art. 49 § II n'est ni celui de l'**art. 12 bis de la loi n° 89-114** (plafond des avantages fiscaux, seul modélisé jusqu'ici, assis sur l'impôt théorique), ni celui de l'**art. 44 § II** (son équivalent côté impôt sur le revenu) ; et le passage de 10 % à 12 % de la loi n° 2006-80, art. 17, est un taux de **TVA**, non d'impôt sur les sociétés.
  - **Ce qui n'est pas versé, et pourquoi.** Le régime d'admission en bourse de la loi n° 2010-29 dépend de la date d'admission de chaque société et du taux d'ouverture de son capital, non de la seule date d'exercice. Il n'est pas mort, contrairement à ce que la seule loi n° 2020-46 (art. 14 §§ 24 à 26) laisserait croire : l'article 37 de la loi n° 2024-48 le MODIFIE de nouveau (§§ 12 et 13), et l'on ne modifie pas un texte abrogé. Les exonérations de minimum d'impôt sont écartées pour un motif semblable. L'état du minimum antérieur à 2006 n'a pas été lu : les séries commencent à l'état attesté, plutôt que de faire courir une valeur supposée.
  - **Provenance des valeurs.** Chaque valeur a été lue dans le texte de la loi qui la porte, au Journal officiel, dans son édition française — deux d'entre elles par océrisation de fascicules sans couche texte (JORT 1990 n° 1 pour l'origine de l'art. 49, JORT 1985 n° 91 pour la filiation). **Aucune ne provient d'un état consolidé du code.** Les valeurs de 2024 reposent sur l'article 37 de la loi n° 2024-48, pages 3429-3431 de l'édition française du fascicule n° 149 : celle-ci n'est pas en ligne sur pist.tn, mais son texte français est conservé au corpus local, et c'est lui qui a été lu. Les dates d'effet de 2006 et 2011 sont présumées selon l'usage des lois de finances, leurs clauses d'application n'ayant pas été lues.

<!-- -->

## 0.87 - [#427](https://github.com/openfisca/openfisca-tunisia/pull/427)

* Évolution du système socio-fiscal.
* Périodes concernées : à partir du 01/07/1988.
* Zones impactées : `parameters/fiscalite_indirecte/accises`, `units.yaml`.
* Détails :
  - Verse les **tarifs spécifiques du droit de consommation sur les produits pétroliers** sous `fiscalite_indirecte/accises/produits_petroliers` : dix-sept paramètres, positions 27-09 à 27-11.
  - **Une technique que les accises ne portaient pas.** Les branches existantes ne contiennent que des taux *ad valorem*, rangés par taux et non par position tarifaire. Un tarif spécifique s'exprime par unité de volume ou de masse : il ne pouvait pas s'y loger, d'où un sous-arbre propre.
  - Trois états datés, chacun lu au Journal officiel et porteur de sa référence : **01/07/1988** (tableau annexé à la loi n° 88-62, JORT n° 39, p. 849), **05/02/1991** (article premier du décret n° 91-550, JORT n° 29, p. 936) et **22/04/1999** (décret n° 99-894, JORT n° 33, p. 624-625).
  - Déclare trois unités dans `units.yaml` : `currency/hl`, `currency/100kg` et `currency/tonne`. Les unités suivent la source **sans conversion** — le tarif est imprimé par hectolitre, par cent kilogrammes ou par tonne selon le produit.
  - **Ce qui n'est pas versé, et pourquoi.** L'état consolidé de 2023 n'a pas de date d'effet établie ; lui en attribuer une serait inventer. Deux lignes y portent pourtant une valeur différente de 1999 — l'essence super sans plomb et le gaz-oil : leur documentation le signale et avertit que la valeur de 1999 y court au-delà de sa validité réelle. Les deux lignes nées après 1999, le gaz-oil à teneur réduite en soufre et le gaz naturel carburant, sont écartées pour la même raison.
  - **Aucun résultat existant ne change** : ces paramètres ne sont lus par aucune formule, et ne peuvent pas l'être en l'état. Un tarif au volume suppose des quantités, quand les enquêtes de consommation portent des dépenses. Ils sont versés comme référence datée et sourcée.
  - Valeurs engendrées depuis le relevé du précis de la législation socio-fiscale, puis relues depuis openfisca : 44 valeurs, aucun écart.

<!-- -->

## 0.86 - [#417](https://github.com/openfisca/openfisca-tunisia/pull/417)

* Évolution du système socio-fiscal.
* Périodes concernées : à partir du 01/08/1989.
* Zones impactées : `variables/marche_travail`.
* Détails :
  - Expose la **rémunération minimale effectivement servie** — salaire minimum légal **plus indemnité spéciale** — par trois variables calculées : `remuneration_minimale_servie_48h_mensuel`, `remuneration_minimale_servie_40h_mensuel` et `remuneration_minimale_servie_agricole_journaliere`. Les paramètres `marche_travail/indemnite_speciale_smig` et `indemnite_speciale_smag`, posés par la PR #404, n'étaient lus par **aucune formule** : d'août 1989 à avril 1992, une rémunération minimale simulée était inférieure de 3 à 5 dinars par mois à ce qui était servi.
  - **Une variable calculée plutôt qu'une variable d'entrée** : la grandeur ne dépend d'aucune situation individuelle, elle se déduit entièrement de deux paramètres et de la date.
  - **Ces variables ne sont branchées sur aucune assiette, et c'est le point.** L'article 5 du décret n° 89-1551 dispose qu'« à titre exceptionnel, l'indemnité spéciale n'est pas prise en compte pour la détermination de l'assiette des cotisations et des prestations de sécurité sociale », et son article 4 suspend à son titre les retenues d'impôt sur les traitements et salaires, de contribution personnelle d'État, de contribution de solidarité et au profit du FOPROLOS ; les décrets n° 89-1552, n° 91-1316 et n° 91-1317 disent la même chose. Les brancher sur `assiette_cotisations_sociales`, `salaire_imposable` ou `revenu_assimile_salaire` contredirait ces textes. **Aucun résultat existant ne change.**
  - Les formules commencent au **1er août 1989**, faute de paramètre d'indemnité avant cette date. Le **décret n° 92-1299** (art. 3) et le **décret n° 92-1300** (art. 3) intègrent l'indemnité au SMIG et au SMAG au **1er mai 1992** : les paramètres valent alors zéro et la rémunération servie se confond avec le minimum légal.
  - Six cas de test couvrent les quatre dates qui comptent, de la veille de l'institution au mois de l'intégration.

<!-- -->

## 0.85 - [#416](https://github.com/openfisca/openfisca-tunisia/pull/416)

* Évolution du système socio-fiscal.
* Périodes concernées : du 01/10/1996 au 30/06/2007.
* Zones impactées : `variables/prelevements_obligatoires/cotisations_sociales`, `parameters/prelevements_sociaux/cotisations_sociales/secteur_prive/rsna`.
* Détails :
  - Modélise la **réduction conventionnelle de deux points** de la cotisation employeur du régime général. L'article 41 (nouveau) de la loi n° 60-30, issu de la **loi n° 97-4 du 3 février 1997** (JORT n° 10, p. 154), met 13 % à la charge de l'employeur et ouvre, à son paragraphe 2, une réduction aux employeurs « qui assurent à leurs salariés ainsi qu'à leurs ayants droit, une couverture totale ou partielle des soins de santé dans le cadre d'un régime conventionnel ». L'**article 2** l'applique à compter du **1er octobre 1996** ; le **décret n° 97-1645 du 25 août 1997** en fixe les conditions ; l'**article 16 du décret n° 2007-1406** l'abroge au **1er juillet 2007**.
  - Trois ajouts : la variable d'entrée `couverture_maladie_conventionnelle` (booléenne, mensuelle, **fausse par défaut**), le paramètre daté `secteur_prive/rsna/reduction_conventionnelle` et la variable calculée `reduction_cotisation_conventionnelle_employeur`, retranchée de `cotisations_employeur`.
  - **Aucun résultat existant ne change** : sans l'indicatrice, qui vaut faux par défaut, la cotisation patronale est celle de droit commun. Sur 1 000 dinars d'assiette en 2003 : 160 sans réduction, **140 avec**.
  - La réduction est portée par un **paramètre propre** et non par une seconde série de taux par branche : le 13 % n'existe nulle part en un seul endroit du modèle, et le texte parle de « deux points du taux de cotisation », c'est-à-dire du total. Elle ne vaut que pour le **régime général**.
  - Un **plancher** empêche la cotisation patronale de devenir négative. Il masque un défaut antérieur, signalé à la revue : la décomposition par branche du régime général n'étant renseignée qu'à partir du 1er janvier 2003 pour les pensions, le total patronal modélisé vaut 12,22 pour 1 000 dinars en 1996 contre 160 en 2003, quand les deux points en retranchent 20.
  - Ce que le modèle **ne sait pas dire** : l'article 6 du décret n° 97-1645 fait prendre effet la réduction « à partir du premier jour du trimestre suivant celui au cours duquel la décision […] a été accordée ». Une indicatrice mensuelle n'exprime pas cette règle de trimestre.
  - Sept cas de test couvrent les deux cas et les deux bornes de la période, plus un régime agricole qui vérifie que la réduction ne déborde pas.

<!-- -->

## 0.84 - [#415](https://github.com/openfisca/openfisca-tunisia/pull/415)

* Correction d'un bug.
* Périodes concernées : à partir des revenus du 01/01/2020.
* Zones impactées : `variables/prelevements_obligatoires/contribution_sociale_solidarite`, `parameters/impot_revenu/exoneration`.
* Détails :
  - Rend la **contribution sociale de solidarité de nouveau calculable** à partir des revenus 2020. `contribution_sociale_solidarite.formula_2020_01_01` lisait `bareme` et `revenu_net_imposable` **avant de les définir** et levait une `NameError` : la variable annuelle ne rendait aucun résultat sur toute la période. Aucun test ne couvrait ces années, d'où la survie du défaut.
  - Fait **dériver du barème** le seuil de non-application de la contribution, au lieu de le lire dans `impot_revenu.exoneration.seuil`. Ce paramètre porte l'exonération catégorielle de l'article 73-1 de la loi de finances 2014, **abrogée aux revenus de 2017** par l'article 14-5 de la loi de finances 2017, qui lui substitue précisément la tranche à 0 % du barème. Les deux valeurs coïncidant à 5 000 dinars, le résultat n'était juste que par coïncidence ; il aurait cessé de l'être au premier déplacement de la tranche à 0 %. Le seuil retenu est le premier dont le taux n'est pas nul.
  - **Clôture `impot_revenu/exoneration/seuil` aux revenus de 2017**, à la date de son abrogation. C'était impossible tant que les formules de la contribution le lisaient : la clôture y provoquait une `ParameterNotFoundError`.
  - La **formule 2018 n'est pas touchée** : contrairement à ce qu'indiquait l'issue, elle ne lit pas ce paramètre. Les deux lecteurs étaient les formules 2020 de `contribution_sociale_solidarite` et de `contribution_sociale_solidarite_prelevee_a_la_source`. Les cas de la note commune 2018/01 rendent les mêmes valeurs qu'avant.
  - Six cas de test sont ajoutés dans `tests/formulas/impot_revenu/contribution_sociale_solidarite.yaml` — trois annuels, trois de retenue à la source —, les premiers à couvrir la période.

<!-- -->

## 0.84 - [#415](https://github.com/openfisca/openfisca-tunisia/pull/415)

* Évolution du système socio-fiscal.
* Périodes concernées : les revenus de 1990 à 1996.
* Zones impactées : `variables/prelevements_obligatoires/impot_revenu/irpp`, `parameters/impot_revenu/deductions/assurance_vie`.
* Détails :
  - Borne la **majoration du plafond d'assurance-vie aux quatre premiers enfants à charge** jusqu'aux revenus de 1996. L'article 39 § I-2 du code, dans sa rédaction d'origine, la réserve à « chacun des quatre premiers enfants à charge » (JORT n° 1 des 2-5 janvier 1990, p. 8) ; la formule utilisait `nb_enf` sans borne. La limite disparaît avec l'article 52 de la loi de finances pour 1998.
  - La limite est portée par un paramètre daté, `assurance_vie/nb_enfants_max`, plutôt que par une constante en dur. La valeur retenue à partir de 1997 est une **sentinelle**, non un chiffre de droit : le texte ne pose alors aucune limite, et un paramètre daté ne sait pas dire « pas de limite ».
  - **Effet** : un foyer marié de six enfants déduisait 600 dinars là où le texte en donne 500. La question devient sans objet à compter des revenus 2013, la loi de finances 2014 ayant remplacé le plafond majoré par un plafond unique.
  - Cinq cas de test encadrent la limite de rang en 1995, 1996 et 1998.

<!-- -->

## 0.84 - [#415](https://github.com/openfisca/openfisca-tunisia/pull/415)

* Changement mineur.
* Détails :
  - Consigne dans la documentation de `impot_revenu/tspr/smig_ext` **pourquoi l'issue #390 ne peut pas être corrigée** : le paramètre vaut zéro, ce qui rend inerte la branche qui le lit, et il n'existe qu'à partir du 1er janvier 2011 — l'ajouter à la formule d'avant 2011 lèverait une `ParameterNotFoundError` de 2004 à 2010. Trancher demanderait le texte qui institue ce seuil, que le dépouillement n'a pas trouvé ; antidater une valeur reviendrait à inventer une source.
  - L'issue **#389 n'est pas traitée** non plus : elle ne relève aucun défaut de comportement — « seuls les noms induisent en erreur » —, le renommage qu'elle propose est cassant, donc d'incrément majeur, et l'avertissement qu'elle réclame figure déjà en tête des deux paramètres depuis la PR #385. Le renommage et le retrait de `interets_comptes_speciaux_epargne_cent` appellent une PR majeure distincte.

<!-- -->

## 0.83 - [#414](https://github.com/openfisca/openfisca-tunisia/pull/414)

* Évolution du système socio-fiscal.
* Périodes concernées : du 01/07/2007 au 30/06/2009.
* Zones impactées : `parameters/prelevements_sociaux/cotisations_sociales/secteur_prive/rsa`.
* Détails :
  - Aligne les **deux premiers paliers d'assurance maladie du régime des salariés agricoles** sur l'article 7 du **décret n° 2007-1406 du 18 juin 2007** (JORT n° 49, p. 2159), lu au fascicule. Le texte fixe le taux à **1,58 %** au 1er juillet 2007 et à **2,88 %** au 1er juillet 2008 ; les paramètres portaient 1,53 et 2,86. Les trois paliers suivants étaient exacts et ne sont pas touchés.
  - La **répartition employeur/salarié** que l'article énonce est respectée à la lettre : le point supplémentaire de 2007 est intégralement patronal (« 0,67 % au titre des cotisations supplémentaires à la charge de l'employeur »), celui de 2008 se partage en 0,67 employeur et 0,63 salarié. Seule la part employeur bouge donc : 1,30 → **1,35 %** puis 2,00 → **2,02 %**, la part salariale restant à 0,23 puis 0,86 %.
  - La correction **se referme sur des valeurs déjà exactes** : le palier du 1er juillet 2009 vaut 2,68 / 1,49, et l'article 7 § 3 le construit en ajoutant 0,66 à l'employeur et 0,63 au salarié. Avec les valeurs corrigées de 2008, l'enchaînement tombe juste ; avec les anciennes, il ne tombait pas.
  - Trois cas de test sont ajoutés dans `tests/formulas/cotisations/cotisation_maladie.yaml`, un par palier ; les deux premiers échouent sans la correction.

<!-- -->

### 0.82.1 - [#413](https://github.com/openfisca/openfisca-tunisia/pull/413)

* Amélioration technique.
* Périodes concernées : aucune. Aucune valeur n'est modifiée.
* Zones impactées : `parameters/prelevements_sociaux/cotisations_sociales`, `parameters/prelevements_sociaux/contribution_sociale_solidarite`, `parameters/marche_travail`.
* Détails :
  - Corrige le **titre arabe de la loi n° 88-16**, qui datait de 1983 un texte de 1988. Le titre est repris sur le fascicule arabe du JORT n° 20 du 22 mars 1988, p. 427. Les deux fichiers du régime de retraite des gouverneurs, qui portaient deux libellés différents, portent désormais celui du fascicule.
  - Écrit dans la documentation des paramètres que les parts **prestations familiales 3,10 %**, **indemnités de maladie et de maternité 0,85 %** et **décès 0,65 %** du régime général sont obtenues **par solde** du taux global de 18 % — 18,00 − 7,25 − 4,75 − 1,00 − 0,40 = 4,60 — et qu'aucun texte lu ne les établit. Aucune source n'est inventée : la documentation dit que la source manque.
  - Fait de même pour les deux points voisins : le **déplacement de 0,0278 point** entre pensions et prestations familiales, qui écarte le partage employeur/salarié de la clé 13/5 de l'article 41 (nouveau) sans qu'un texte le prescrive, et le **partage des 1,20 % d'assurances sociales du régime agricole**, dont seule la part de maladie de 0,91 % est attestée, tardivement, par l'article 7 du décret n° 2007-1406.
  - Remplace **88 liens** vers un dépôt GitLab personnel par les fascicules du JORT sur pist.tn, en éditions française et arabe. Chaque cible vient de `jort_cache.db`, le numéro du texte étant pris dans l'intitulé et jamais dans le lien GitLab, faux par endroits ; chaque URL a été vérifiée.
  - Corrige dans `marche_travail` les **titres arabes du SMIG 2012 et du SMIG 2022**, qui étaient ceux du décret n° 81-437 et du décret n° 2020-1069, et le lien du **SMIG 40 h horaire de 1986**, qui renvoyait au décret n° 86-690 quand la valeur porte le décret n° 86-689.
  - Résout les **arrêtés SMAG de 1963 et de 1965**, que l'issue croyait hors du corpus utilisable : ils sont dans `jort_cache.db`. Répare enfin une entrée de `pensionne_cnrps/deces` qui portait une URL en guise d'intitulé, sans `href`.
  - **Quatorze liens subsistent**, faute d'adresse fiable : les décrets gouvernementaux n° 2019-454 et n° 2019-455, absents du cache, la note commune n° 1/2023 et la circulaire du Premier ministre n° 12 de 1993, qui ne sont pas des textes du JORT. Le décret-loi n° 2022-79 n'ayant pas d'édition française — le fascicule n° 141 de 2022 répond 404 en français et 200 en arabe — ses trois références pointent vers l'édition arabe.

<!-- -->

## 0.82 - [#420](https://github.com/openfisca/openfisca-tunisia/pull/420)

* Amélioration technique.
* Périodes concernées : aucune.
* Zones impactées : aucune (`pyproject.toml`, `uv.lock`).
* Détails :
  - Rafraîchit le verrou de dépendances (`uv lock --upgrade`) et solde d'un coup les sept propositions de Dependabot ouvertes de juin à septembre 2026 : bleach, idna, soupsieve, mistune, pillow, cryptography, tornado. Les fusionner une par une aurait produit sept conflits de verrou successifs.
  - **Retire `nbconvert` de l'extra `notebook`**, et avec lui onze paquets du verrou — dont **bleach**, dont la version 6.4.0 du 5 juin 2026 annonce la fin du projet, « y compris pour des failles de sécurité ». `nbconvert` déclare `bleach[css]` en dépendance obligatoire : aucune montée ni aucun choix d'extra ne permettait de s'en défaire, seul le retrait du paquet le pouvait. Disparaissent aussi beautifulsoup4, defusedxml, jupyterlab-pygments, mistune, nbclient, pandocfilters, soupsieve, tinycss2 et webencodings. Trois des sept propositions de Dependabot — bleach, mistune, soupsieve — deviennent de ce fait sans objet.
  - **Conséquence à connaître** : `openfisca_tunisia/notebooks/test_notebooks.py`, qui exécute le carnet de démonstration, importe `nbconvert.preprocessors` et ne peut donc plus s'exécuter sans installation ponctuelle (`uv run --with nbconvert …`). Ce script n'est lancé ni par l'intégration continue ni par le `Makefile`.
  - **Aucune de ces sept dépendances n'est une dépendance de production** : toutes sont transitives, et arrivent par les extras `dev` (via `twine`) ou `notebook` (via `nbconvert`, `matplotlib`, `ipykernel`). Le calcul du système socio-fiscal n'en dépend pas.
  - Une montée corrige une faille : **cryptography 45.0.7 → 50.0.1** (oracle de Bleichenbacher sur `pkcs7_decrypt_der`), hors chaîne de production. La faille de **mistune** (déni de service quadratique dans `parse_link_text`, CWE-400) se règle par la disparition du paquet.
  - Le verrou monte aussi **openfisca-core de 44.2.1 à 44.7.1**, seul changement qui atteigne les réutilisateurs du paquet. La borne `>= 44, < 45` de `pyproject.toml` est inchangée.
  - **Resserre la borne de `ruff` de `< 1` à `< 0.9`**, seule modification de `pyproject.toml` en dehors du numéro de version. Le rafraîchissement du verrou emportait `ruff` de 0.8.6 à 0.16.7, dont les règles activées par défaut ont changé : `make check-style` relevait alors **100 anomalies** dans du code inchangé (21 `I001`, 15 `RUF100`, 14 `T201`, 10 `B018`…), et l'intégration continue aurait échoué. Adopter `ruff` 0.16 suppose de reformater le paquet, ce qui n'a pas sa place dans une mise à jour de dépendances : la borne conserve le comportement actuel jusqu'à ce que ce reformatage soit fait dans sa propre proposition.
  - Aucune borne de `pyproject.toml` n'a été élargie : les sept paquets n'y figurent pas, et les versions retenues satisfont les contraintes existantes. La matrice « minimal » de l'intégration continue n'est donc pas touchée — `.github/get_minimal_version.py` ne lit que la borne basse d'`openfisca-core`.

<!-- -->

## 0.81 - [#404](https://github.com/openfisca/openfisca-tunisia/pull/404)

* Évolution du système socio-fiscal.
* Périodes concernées : du 1989-08-01 au 1992-04-30, du 2014-05-01 au 2017-06-04, et à partir du 2020-10-01.
* Zones impactées : `parameters/marche_travail`.
* Détails :
  - **Sépare le SMIG de l'indemnité spéciale de 1989-1991.** Les quatre séries du SMIG portaient au 1er août 1989, au 1er janvier 1990 et au 1er août 1991 le SMIG augmenté de l'indemnité spéciale (123,016 D au lieu de 120,016 D en 1990, régime de 48 heures). Or l'indemnité n'est pas le SMIG : le décret n° 89-1551 l'institue « au profit des travailleurs payés au » SMIG, l'exclut de l'assiette des cotisations et des prestations de sécurité sociale (art. 5) et suspend à son titre les retenues d'impôt (art. 4) ; le décret n° 91-1316, qui la porte à 5 D, reprend les deux clauses (art. 4 et 5). Le SMIG légal est celui du décret n° 90-246 (JORT n° 13 du 16 février 1990, p. 252) : **120,016 D et 104,706 D par mois, 577 et 604 millimes l'heure**. Les valeurs du 1er août 1989 et du 1er août 1991, dates où seul le montant de l'indemnité change, sont supprimées. L'indemnité reste portée par `indemnite_speciale_smig`, jusqu'à son intégration au SMIG par l'article 3 du décret n° 92-1299 au 1er mai 1992.
  - Même correction pour le SMAG : **3,546 D** par jour au 1er janvier 1990 (décret n° 90-247, art. 1er) au lieu de 3,661 D, qui comptait l'indemnité spéciale agricole de 115 millimes (décret n° 89-1552) ; suppression des valeurs du 1er août 1989 et du 1er août 1991. Dans `indemnite_speciale_smag`, supprime la valeur du 1er janvier 1990, rattachée au décret n° 90-247, qui ne touche pas l'indemnité.
  - Tous les usages de ces paramètres visent le SMIG ou le SMAG légal : cotisations du régime des travailleurs à faible revenu et assiette de la retraite complémentaire (`cotisations_sociales`), prestations familiales et contribution aux frais de crèche, seuils de l'AMEN social, indicatrice `smig` et abattement de l'IRPP (`tspr`, `irpp`). Aucun ne doit compter une indemnité exclue des cotisations, des prestations et de la retenue d'impôt.
  - Conséquence pour la revalorisation des pensions indexées sur le SMIG : la hausse du 1er mai 1992 est de **+10,75 %** (120,016 → 132,912 D), dont les 5 D d'indemnité intégrée, et non de +6,32 %.
  - Ajoute le SMIG au **1er janvier 2026, 2027 et 2028** (décret n° 2026-67, JORT n° 44 du 30 avril 2026, pp. 838-839) : 554,736 / 582,400 / 611,520 D (48 heures, mensuel), 470,251 / 493,304 / 517,571 D (40 heures), 2,667 / 2,800 / 2,940 D et 2,713 / 2,846 / 2,986 D l'heure.
  - Ajoute le SMAG journalier manquant : **16,512 D** au 1er octobre 2020 (n° 2020-1070), **17,664 D** au 1er octobre 2022 (n° 2022-768), **18,904 D** au 1er mai 2024 et **20,320 D** au 1er janvier 2025 (n° 2024-420), **21,336 / 22,400 / 23,520 D** aux 1er janvier 2026, 2027 et 2028 (n° 2026-66).
  - Redate trois valeurs du SMAG qui portaient la date de signature du décret : 12,304 D au **1er mai 2014** (n° 2014-2908, art. 6), 13 D au **1er mai 2015** (n° 2015-1763, art. 6), 13,736 D au **1er août 2016** (n° 2017-669, art. 6). Toutes les dates de ce changement sont des dates d'effet énoncées par le texte.
  - Corrige l'intitulé du décret SMAG n° 2009-2258, daté du 14 juillet 2009 et non du 2 juin.
  - Chaque entrée touchée renvoie au fascicule du JORT sur pist.tn, éditions française et arabe, avec numéro, page, article et clause d'effet. Le fascicule n° 45 de 2017 n'est servi qu'en arabe : la référence du SMAG du 1er août 2016 pointe vers l'édition arabe, où le texte a été lu.

<!-- -->

## 0.80 - [#402](https://github.com/openfisca/openfisca-tunisia/pull/402)

* Amélioration technique.
* Périodes concernées : toutes.
* Zones impactées : `parameters/retraite`.
* Détails :
  - Supprime `parameters/retraite/` — trente fichiers que **rien ne lisait**. Aucun `.py`, `.yaml` ou `.ipynb` de ce paquet n'accède à `retraite.cnrps`, `retraite.rsna` ni `retraite.rsa` ; les variables de retraite d'ici sont toutes des variables d'entrée sans formule, de simples réceptacles pour l'IRPP et l'AMEN social, et elles restent.
  - Ces paramètres vivent, eux, dans `openfisca-tunisia-pension`, où ils sont lus par les formules de liquidation. Vingt-huit des trente fichiers y existaient à l'identique : c'était une seconde source de vérité pour les mêmes paramètres de droit, et elle avait déjà commencé à diverger dans ses métadonnées.
  - **La règle qui en découle** : un sous-arbre de paramètres a un propriétaire et un seul. `retraite/` appartient à `openfisca-tunisia-pension`, `marche_travail/` à ce paquet-ci. Le pendant de ce changement est la PR openfisca-tunisia-pension#23, qui greffe `marche_travail` depuis ici au lieu d'en garder une copie — laquelle avait figé le SMIG en 2019.
  - Les trois éléments que seule cette arborescence portait ont été récoltés avant suppression : l'URL du fascicule du JORT sur les âges légaux du cadre commun et des cadres actifs, le paragraphe sur l'option de report des enseignants du supérieur, et `rsna/plaf_taux_pension.yaml`.

<!-- -->

## 0.79 - [#398](https://github.com/openfisca/openfisca-tunisia/pull/398)

* Correction d'un bug.
* Périodes concernées : à partir du 1974-01-01.
* Zones impactées : `parameters/prelevements_sociaux/cotisations_sociales/secteur_prive`.
* Détails :
  - Date les **37 valeurs du secteur privé qui portaient le 1er janvier 1960** sans aucune référence. La structure qu'elles décrivent n'existe pas avant 1997 : le taux du régime général est la somme des 18 % répartis 13/5 de l'article 41 (nouveau) de la **loi n° 97-4** (publiée le 4 février 1997), du fonds spécial de l'État de l'article 57 de la **loi n° 74-101** (1er janvier 1975) et de la cotisation propre du régime de pensions de l'article 9 (nouveau) du **décret n° 97-555** — soit 23,75 %, dont les 16,00 % et 7,75 % que porte le modèle avant assurance maladie. La dernière pièce est le **décret n° 2003-1212**, qui porte la quote-part des pensions à 7,25/20e au 1er janvier 2003.
  - Date les autres régimes sur leurs textes : **1981-02-24** pour les salariés agricoles (loi n° 81-6, décret n° 81-224), **1989-10-01** pour le régime agricole amélioré (loi n° 89-73, art. 4 et 90), **1995-07-03** pour les travailleurs non salariés (décret n° 95-1166), **2002-12-31** pour les artistes (loi n° 2002-104), **1989-01-10** pour les Tunisiens à l'étranger (décret n° 89-107), **1995-04-01** pour le point transféré aux accidents du travail (décret n° 95-538), **1996-11-22** pour la protection sociale des travailleurs (loi n° 96-101) et **1974-01-01** pour la retraite complémentaire (arrêté du 18 novembre 1978).
  - Ajoute la valeur manquante de la **cotisation des étudiants** : la série commençait à 5 dinars, alors que le décret n° 92-631 la fixe d'abord à **2 dinars**.
  - Remplace **toutes** les références du secteur privé — dépôt GitLab personnel et, pour la perte d'emploi, un site commercial — par les fascicules du JORT sur pist.tn, avec numéro de fascicule, page et lien vers l'édition arabe. La référence de la perte d'emploi pointe vers l'édition arabe : l'édition française de ce fascicule répond 404, et c'est dans l'arabe que l'article 17 de la loi n° 2024-48 a été lu.
  - Consigne dans les notes trois défauts de structure qui appellent des correctifs distincts : le point d'accidents du travail n'est pas le tarif d'accidents du travail (patronal, de 0,50 % à 5 % selon dix-huit classes) ; le seuil de 0,66 du régime des bas revenus est une assiette forfaitaire et non un plafond, et ses quatre valeurs croisent deux répartitions que les textes ne croisent jamais ; l'assiette de la retraite complémentaire est la fraction de salaire excédant la limite de calcul des prestations, et son taux de 9 % n'a aucune source publiée.
  - **Aucune valeur de taux n'est modifiée** : les tableaux engendrés par le précis socio-fiscal sont identiques avant et après.

<!-- -->

## 0.78 - [#397](https://github.com/openfisca/openfisca-tunisia/pull/397)

* Correction d'un bug.
* Périodes concernées : à partir du 1959-02-01.
* Zones impactées : `parameters/prelevements_sociaux/cotisations_sociales/secteur_public`.
* Détails :
  - Supprime le palier salarié du **1er juin 2019** (8,7 %), que le texte contredit. L'article 4 de la loi n° 2019-37 (JORT n° 35, p. 1314) répartit les 3 points ainsi : « Au titre de l'employeur : 2 % à partir du premier jour du mois qui suit la date d'entrée en vigueur de la présente loi. Au titre de l'agent : 1 % à partir du premier janvier 2020. » La part salariale monte donc d'un point **en une seule fois** au 1er janvier 2020 ; la date de juin 2019 vaut pour la part patronale seule.
  - Redate la deuxième marche patronale de la loi n° 2007-43 au **1er janvier 2008** : le texte (p. 2198) donne 0,60 point au 1er janvier 2007, 2008 et 2009 côté employeur, contre 0,40 au 1er juillet côté salarié. Le fichier datait 2007 et 2009 en janvier et 2008 en juillet, se contredisant lui-même.
  - Fait commencer la **prévoyance sociale des pensionnés au 1er juillet 2007** au lieu de 1959. Le décret n° 2007-1406 (JORT n° 49, art. 2 p. 2156, art. 13 p. 2162) assied la cotisation sur le montant brut de la pension et échelonne le taux à 1, 2, 3 puis 4 %. Aucun texte antérieur établissant un prélèvement obligatoire sur la pension n'a pu être retrouvé.
  - Redate le millésime de **1985 au 12 septembre**, six mois après la publication du 12 mars comme l'article 75 de la loi n° 85-12 le prescrit. Le taux est inchangé de part et d'autre : ce millésime marque la refonte du régime, non un mouvement de taux.
  - Remplace **toutes** les références du secteur public — dépôt GitLab personnel et natlex — par les fascicules du JORT sur pist.tn, en éditions française et arabe, avec numéro de fascicule et page. Chaque URL a été vérifiée, et les deux éditions distinguées par la taille du fichier.
  - Référence les quatre paliers de 2003, 2004, 2008 et 2009, qui n'avaient aucun texte en regard : ils sont programmés par les échéanciers pluriannuels de l'article 85 de la loi de finances 2002 et de l'article premier de la loi n° 2007-43, et non par des textes distincts.
  - Corrige la date de création de la CNRPS dans les deux `index.yaml` : l'article 28 de la loi n° 75-83 du **30** décembre 1975 (et non du 31) « transforme en un établissement public à caractère financier » la CNR et la CPS.
  - Signale dans la note du paramètre que la date du **1er février 1959 n'a aucun appui textuel** : la loi n° 59-18 n'énonce pas d'effet pour son article 5, et sa seule date — le 1er avril 1959 — porte sur l'ouverture des droits à pension.

<!-- -->

## 0.77 - [#396](https://github.com/openfisca/openfisca-tunisia/pull/396)

* Correction d'un bug.
* Périodes concernées : à partir du 2020-05-20.
* Zones impactées : `parameters/prestations/non_contributives/amen_social/aides_ponctuelles`.
* Détails :
  - Date les cinq aides ponctuelles de l'AMEN social sur leur texte. Elles portaient le 1er janvier **2019**, qui n'est la date d'aucun texte : l'appui financier occasionnel est fixé par l'arrêté conjoint du **19 mai 2020**, publié au JORT n° 45 du 20 mai 2020, p. 1097. Les montants — 60 D pour le Ramadan, l'Aïd al-Fitr et l'Aïd al-Idha, 50 D par enfant à la rentrée scolaire, 120 D dans le supérieur — étaient exacts. Aucun des cinq ne portait de référence ; tous en ont désormais deux, l'arrêté du 8 décembre 2022 ayant abrogé celui de 2020 en reprenant les mêmes montants.
  - Ajoute l'**appui pour dépenses exceptionnelles** créé par l'arrêté du 8 décembre 2022, absent du modèle. Son montant n'est pas fixe : il est compris **entre 60 et 200 dinars** selon la situation financière de la famille, et servi **quatre fois par an au plus**. D'où trois paramètres — deux bornes et un compte — plutôt qu'une valeur unique qui aurait inventé un barème.
  - Documente ce qui n'est **pas** modélisé et pourquoi : la prise en charge des abonnements de transport scolaire et universitaire n'a pas de montant propre, le texte renvoyant aux tarifs des entreprises de transport public.

<!-- -->

## 0.76 - [#395](https://github.com/openfisca/openfisca-tunisia/pull/395)

* Correction d'un bug.
* Périodes concernées : à partir du 2020-05-20.
* Zones impactées : `parameters/prestations/non_contributives/amen_social`.
* Détails :
  - Ajoute `supplements/age_min_enfant`, borne basse d'âge du supplément par enfant du transfert monétaire permanent. Le modèle ne connaissait que la borne haute. Cette borne passe de 0 à **6 ans** le 1er février 2022, jour où l'allocation familiale non contributive de 30 dinars prend en charge les enfants de moins de six ans : c'est une **règle de non-cumul**, sans laquelle un enfant de moins de six ans ouvre droit aux deux prestations à la fois.
  - Corrige la date d'effet de l'allocation de base, portée du 1er au **20 mai 2020** : l'arrêté conjoint du 19 mai 2020 est publié au JORT n° 45 du 20 mai 2020, p. 1097, et aucun texte n'énonce le 1er mai.
  - Réaligne `metadata.official_journal_date` sur les dates de valeur, dont il avait divergé (clés 2022-04-01, 2023-04-01, 2024-03-01 pour des valeurs datées du 1er janvier), et ajoute la référence du palier 2025, qui n'en avait aucune.

<!-- -->

## 0.75 - [#393](https://github.com/openfisca/openfisca-tunisia/pull/393)

* Correction d'un bug.
* Périodes concernées : toutes.
* Zones impactées : `parameters/prestations/non_contributives`.
* Détails :
  - Corrige deux **références apocryphes** : le « décret n° 2019-318 » et l'« arrêté 931 du 20 mai 2020 » cités par les suppléments du programme AMEN social n'existent pas. La disposition figure à l'article 2 de l'arrêté conjoint du 19 mai 2020.
  - Corrige la limite d'âge de l'étudiant ouvrant droit au supplément : **25 ans** et non 21.
  - Redate l'allocation familiale non contributive à **avril 2022** et non juin 2020. Ce qui existait en 2020 est le supplément pour enfant à charge du transfert AMEN, dispositif distinct avec lequel elle ne se cumule pas.
  - Redate le droit annuel d'affiliation à l'AMG2 à **février 1998** (décret n° 98-409, art. 10) et non 2015.
  - Ajoute le palier de **260 dinars au 1er janvier 2025** de l'allocation de base du programme AMEN social.
  - Documente que les onze paliers de l'allocation du PNAFN **n'ont aucun texte**, ce qui est un résultat établi et non une lacune, et que les montants de 240 et 260 dinars des arrêtés de 2024 et 2025 sont des **plafonds sur un relèvement**, non des barèmes : les encoder comme valeurs serait une sur-interprétation.

<!-- -->

## 0.74 - [#392](https://github.com/openfisca/openfisca-tunisia/pull/392)

* Correction d'un bug.
* Périodes concernées : toutes.
* Zones impactées : `parameters/prestations/contributives/prestations_familiales`.
* Détails :
  - Corrige les treize valeurs des prestations familiales, toutes datées du 1er janvier 1960 alors qu'**aucune ne date de 1960**. Les taux de 18, 16 et 14 % viennent de la loi n° 75-82 (revenus 1976), le plafond de 122 dinars de la loi n° 86-75 (mai 1986) et non de la loi n° 88-38 qui était citée, la majoration pour salaire unique de la loi n° 80-36 (mai 1980), la contribution aux frais de crèche de la loi n° 94-88 et du décret n° 95-114 (octobre 1994).
  - Ajoute l'état d'origine du barème, absent : l'article 61 de la loi n° 60-30 ne connaît qu'un taux **unique de 15 %** appliqué à une **bande d'assiette de 52 à 500 dinars**, et non un plafond simple.
  - Crée trois paramètres sans lesquels la période 1960-1988 est inreprésentable : `af/plancher_trim` (borne basse de la bande, clôturée en 1976), `af/taux/enf4` (quatrième rang, clôturé en 1989) et `af/nb_enfants_max` (quatre enfants, ramené à trois par la loi n° 88-38).
  - Ajoute à chaque paramètre sa référence JORT avec URL pist.tn, page et date d'effet énoncée par le texte.

<!-- -->

## 0.73 - [#386](https://github.com/openfisca/openfisca-tunisia/pull/386)

* Correction d'un bug.
* Périodes concernées : toutes.
* Zones impactées : `parameters/impot_revenu/tspr`, `parameters/impot_revenu/minimum_impot`.
* Détails :
  - Complète l'abattement sur les pensions de source étrangère, qui ne connaissait que le régime de faveur de 80 %. Trois régimes successifs sont désormais encodés et sourcés : aucun abattement de 1990 à 1996, 25 % par renvoi à l'article 26 à partir des revenus 1997 (article 61 de la loi de finances 1998), 80 % à partir des pensions perçues en 2006. La borne 2001 sans support est supprimée.
  - Établit la date du minimum d'impôt au titre des avantages fiscaux : le taux de 60 % s'applique **à partir du 1er janvier 1999** en vertu de l'article 62 de la loi de finances pour 1998, et non de 2014 comme encodé jusqu'ici sans support.

<!-- -->

## 0.72 - [#385](https://github.com/openfisca/openfisca-tunisia/pull/385)

* Ajout de paramètres.
* Périodes concernées : toutes.
* Zones impactées : `parameters/impot_revenu/deductions`.
* Détails :
  - Date la déduction des intérêts de l'épargne de l'article 39 § II du code, dont les deux paramètres étaient figés à leur valeur de 1990. Plafond global : 1 000 D en 1990, 1 500 D en 1992, 5 000 D en 2016, 10 000 D en 2021. Sous-plafond des comptes spéciaux d'épargne : 1 000 D, puis 3 000 D en 2016 et 6 000 D en 2021. La valeur de 1990 du plafond global est corrigée de 1 500 à 1 000 D : le code d'origine ne connaît qu'un plafond unique, la structure à deux niveaux datant de la loi de finances 1992.
  - Corrige et complète les plafonds de déduction des primes d'assurance-vie. La valeur d'origine est de 200 dinars et non 800, la majoration pour conjoint de 100 dinars et non 400, celle par enfant de 50 dinars et non 200 : les valeurs encodées étaient celles de l'article 52 de la loi de finances 1998, rattachées à 1990. Ce palier de 1997 est ajouté, ce qui complète la série. Corrige également deux dates : 10 000 D aux revenus 2013 et non 2014, 100 000 D aux revenus 2020 et non 2021.

<!-- -->

## 0.71 - [#383](https://github.com/openfisca/openfisca-tunisia/pull/383)

* Correction d'un bug.
* Périodes concernées : jusqu'au 31/12/2010.
* Zones impactées : `variables/prelevements_obligatoires/impot_revenu/revenus_categoriels/tspr`.
* Détails :
  - Corrige `revenu_assimile_salaire_apres_abattements` : la formule applicable avant 2011 encadrait le résultat par `min_(..., 0)` au lieu de `max_(..., 0)`. Le revenu après abattements était donc systématiquement nul, et **l'IRPP de tous les salariés était nul pour les revenus antérieurs à 2011**. Un salaire imposable de 20 000 D en 2010 donne désormais 3 525 D d'impôt au lieu de 0.

<!-- -->

## 0.70 - [#382](https://github.com/openfisca/openfisca-tunisia/pull/382)

* Correction d'un bug.
* Périodes concernées : toutes.
* Zones impactées : `parameters/impot_revenu/tspr`, `parameters/impot_revenu/deductions/famille`, `parameters/impot_revenu/foncier`, `parameters/impot_revenu/bnc`, `parameters/impot_revenu/minimum_impot`.
* Détails :
  - Corrige le plafond de la déduction pour frais professionnels sur les salaires : il était encodé à 2 000 D dès 1990, alors que l'article 14 § 2 de la loi de finances 2017 le **crée**. De 1990 à 2016 inclus, la déduction de 10 % est sans limite. L'assiette salariale était surestimée pour tous les revenus supérieurs à 20 000 D sur 27 exercices.
  - Corrige l'abattement pour salaire minimum, qui restait appliqué alors qu'il est abrogé à compter des revenus 2014 par l'article 73 § 2 de la loi de finances 2014.
  - Corrige la déduction forfaitaire des revenus fonciers bâtis : 30 % dès 1990 et non 2007, bascule à 20 % aux revenus 2015 et non 2016, et ajout du relèvement à 25 % aux revenus 2024, absent.
  - Corrige les dates des déductions pour charges de famille (enfant infirme, enfant étudiant, parent à charge) et supprime une valeur d'enfant infirme de 2004 sans support. Corrige le numéro d'article cité pour le chef de famille et les enfants (article 54 et non 55 de la loi de finances 2018).
  - Corrige la date du minimum d'impôt au titre des avantages fiscaux : 45 % à partir du 1er avril 2017 et non de 2020.
  - Corrige la part forfaitaire des bénéfices non commerciaux (70 % dès 1990) et l'abattement sur pensions étrangères (80 % aux revenus 2006 et non 2007).
  - Ajoute à chaque paramètre corrigé ses références JORT et une documentation distinguant les dates attestées par note commune des dates dérivées de la règle de conversion en années de revenus.

<!-- -->

## 0.69 - [#381](https://github.com/openfisca/openfisca-tunisia/pull/381)

* Ajout de paramètres.
* Périodes concernées : du 01/01/1962 au 31/12/1989.
* Zones impactées : `parameters/impot_revenu/contribution_personnelle_etat`.
* Détails :
  - Ajoute le tarif de la contribution personnelle d'État, impôt progressif sur le revenu global institué par le décret du 31 mars 1932 et supprimé pour les revenus réalisés à compter du 1er janvier 1990. Cinq rédactions successives de l'article 8 : revenus 1962 (31 tranches, 80 % au-delà de 10 200 D), revenus 1965 (30 tranches, 88 % au-delà de 9 800 D), revenus 1980 (11 tranches, 80 % au-delà de 8 500 D), revenus 1983 (20 tranches, 80 % au-delà de 100 000 D) et revenus 1986 (18 tranches, 68 % au-delà de 80 000 D), avec leurs références JORT.
  - Ajoute le plafond de cotisation effective (40 % pour les revenus 1962, puis 45 %, 55 % et 60 % à partir des revenus 1983), qui n'a pas d'équivalent dans l'IRPP et qui tempère fortement des taux marginaux nominaux très élevés.
  - Aucune variable ne consomme ces paramètres : le modèle ne calcule pas l'avant-1990. Ils servent de référence datée et sourcée. Des tests vérifient que la colonne des taux d'imposition à la limite supérieure, imprimée dans les textes de loi, se déduit du tarif encodé.

<!-- -->

## 0.68 - [#380](https://github.com/openfisca/openfisca-tunisia/pull/380)

* Correction d'un bug.
* Périodes concernées : jusqu'au 31/12/2016.
* Zones impactées : `parameters/impot_revenu/bareme`, `parameters/impot_revenu/exoneration`.
* Détails :
  - Corrige le barème de l'IRPP applicable aux revenus de 1990 à 2016 : la tranche supérieure était absente. Le barème encodé s'arrêtait à « au-delà de 20 000 D : 30 % », alors que l'article 44 § I du code de l'IRPP et de l'IS institue une tranche de 20 000,001 à 50 000 D à 30 % puis une tranche à 35 % au-delà de 50 000 D. Les revenus nets imposables supérieurs à 50 000 D étaient sous-imposés.
  - Ajoute les références JORT (avec URL pist.tn) des trois millésimes du barème : code annexé à la loi n° 89-114 (JORT n° 1 du 2-5 janvier 1990, p. 9), article 14-1 de la loi n° 2016-78 (JORT n° 105 du 27 décembre 2016, p. 3831) et article 36 de la loi n° 2024-48 (JORT n° 149 du 10 décembre 2024, p. 6429).
  - Documente le seuil d'exonération de 2014 : il s'agit d'une exonération catégorielle des salariés et pensionnés, abrogée à compter des revenus de 2017, et non de l'ancêtre de la tranche à 0 % du barème.

<!-- -->

## 0.67 - [#369](https://github.com/openfisca/openfisca-tunisia/pull/369)

* Ajout de paramètres.
* Périodes concernées : toutes.
* Zones impactées : `parameters/fonction_publique`.
* Détails :
  - Injecte les indemnités spécifiques mensuelles reconstruites depuis les sources primaires pour 10 corps (campagne 2026-06) ; retire la note « valeurs 0 nominales » pour les corps concernés.
  - Ré-encode 4 grades d'`enseignants_lycees` de 16/20 à 25 échelons (concordance identité 2015-1165) et ajoute 2 grades de classe exceptionnelle (2015-1163).
  - Ajoute 5 corps nouveaux au format master : `cadres_techniques_administration`, `enseignement_secondaire_technique_professionnel`, `maitres_principaux_eps`, `personnel_institutions_formation_sante`, `surveillants_generaux_education`.

<!-- -->

## 0.66 - [#370](https://github.com/openfisca/openfisca-tunisia/pull/370)

* Amélioration technique.
* Périodes concernées : aucune.
* Détails :
  - Mise à jour des dépendances de sécurité : pillow, pygments, requests, tornado, werkzeug, mistune, nbconvert, cryptography, flask, fonttools.

<!-- -->

## 0.65 - [#369](https://github.com/openfisca/openfisca-tunisia/pull/369)

* Amélioration technique.
* Périodes concernées : toutes.
* Zones impactées : `parameters/fonction_publique`.
* Détails :
  - Ajoute des libellés courts aux paramètres de traitement de base et d'indemnité spécifique mensuelle.
  - Ajoute des libellés courts aux échelons, tout en conservant des descriptions autonomes.
  - Reformule les descriptions des corps, grades, paramètres et échelons avec des libellés lisibles.

<!-- -->

## 0.64 - [#369](https://github.com/openfisca/openfisca-tunisia/pull/369)

* Amélioration technique.
* Périodes concernées : toutes.
* Zones impactées : `parameters/fonction_publique`.
* Détails :
  - Ajoute l'ordre d'indexation des paramètres présents dans chaque grade de la fonction publique.
  - Déplace l'information de grille de catégorie dans la documentation des index de grade.

<!-- -->

## 0.63 - [#365](https://github.com/openfisca/openfisca-tunisia/pull/365)

* Changement mineur.
* Périodes concernées : à partir du 01/01/2025.
* Zones impactées : `parameters/impot_revenu/bareme`.
* Détails :
  - Remplace la référence secondaire du barème IRPP 2025 par une référence JORT précise : article 36 de la loi n° 2024-48 du 9 décembre 2024, JORT n° 149/2024, p. 6429.
  - Ne change aucune valeur ni aucun calcul.

<!-- -->

## 0.62 - [#354](https://github.com/openfisca/openfisca-tunisia/pull/354)

* Amélioration technique.
* Périodes concernées : toutes.
* Détails :
  - Fix units.


## 0.61 - [#351](https://github.com/openfisca/openfisca-tunisia/pull/351)

* Amélioration technique.
* Périodes concernées : aucune.
* Détails :
  - Bump version 0.61.

## 0.60 - [#349](https://github.com/openfisca/openfisca-tunisia/pull/349)

* Amélioration technique.
* Périodes concernées : aucune.
* Zones impactées : CI, lint, outillage.
* Détails :
  - Suppression de flake8, flake8-print, flake8-quotes, flake8-pyproject et autopep8 ; utilisation exclusive de ruff (lint + format) et isort intégré à ruff.
  - Makefile et CI basés sur uv : `uv sync`, `uv run`, cache uv et venv dans le workflow GitHub Actions.
  - Scripts CI (.github) mis à jour pour appeler `uv run` (openfisca, python) ; twine ajouté aux dépendances dev pour le déploiement.
  - Reformattage du code avec `ruff format`.

## 0.59 - [#554](https://github.com/openfisca/openfisca-tunisia/pull/528)

* Amélioration technique.
* Périodes concernées : aucune.
* Zones impactées : CI.
* Détails :
  - Corrige l'installation de la version minimale d'openfisca-core en CI (44.0.3 au lieu de 44, inexistante sur PyPI).

## 0.58 - [#346](https://github.com/openfisca/openfisca-tunisia/pull/346)

* Amélioration technique.
* Périodes concernées : aucune.
* Zones impactées : CI, documentation.
* Détails :
  - Aligne les versions de Python sur openfisca-core v44 (3.10, 3.11, 3.12 ; retrait du support 3.9).
  - Met à jour le workflow CI et la documentation (README, CONTRIBUTING, .conda/meta.yaml).
  - Documente la mise à jour des required status checks dans CONTRIBUTING.

## 0.57 - [#340](https://github.com/openfisca/openfisca-tunisia/pull/340)

* Évolution du système socio-fiscal.
* Amélioration technique.
* Périodes concernées : toutes.
* Zones impactées : `parameters/fiscalite_indirecte`, `parameters/energie`, `parameters/units`.
* Détails :
  - Ajoute les paramètres de fiscalité indirecte (TVA avec taux normal, réduit et nul, accises sur alcool, tabac, boissons, café/thé, cosmétiques et autres produits).
  - Ajoute les paramètres pour l'énergie (électricité et gaz : tarifs par tranche, coûts fixes, réductions de puissance, taxes FTE).
  - Met à jour openfisca-core vers la version 44.
  - Ajoute de nouvelles unités de mesure.
  - Retire la dépendance directe à numpy (désormais fournie par openfisca-core).

## 0.56 - [#257](https://github.com/openfisca/openfisca-tunisia/pull/257)

* Évolution du système socio-fiscal.
* Périodes concernées : toutes.
* Zones impactées : `parameters/marche_travail`.
* Détails :
  - Complète l'historique du SMIG et du SMAG depuis 1961.
  - Ajoute les paramètres pour les indemnités spéciales (IS) et complémentaires (ICP).

## 0.55 - [#238](https://github.com/openfisca/openfisca-tunisia/pull/238)

* Évolution du système socio-fiscal.
* Périodes concernées : toutes..
* Zones impactées : `cotisations/sociales/public/regimes_speciaux`.
* Détails :
  - Ajout des barèmes de membres du gouvernement, des députés et des gouverneurs.

### 0.54 - [#214](https://github.com/openfisca/openfisca-tunisia/pull/214)

* Amélioration technique.
* Périodes concernées : toutes.
* Zones impactées : `parameters`.
* Détails :
  - Ajout / test href vers repo gitlab


### 0.53 - [#209](https://github.com/openfisca/openfisca-tunisia/pull/209)

* Évolution du système socio-fiscal.
* Périodes concernées : toutes.
* Zones impactées : `parameters`.
* Détails :
  - Ajoute référence pour le capital décès


### 0.52 - [#205](https://github.com/openfisca/openfisca-tunisia/pull/205)

* Évolution du système socio-fiscal.
* Périodes concernées : toutes.
* Zones impactées : `parameters`.
* Détails :
  - Corrige le smig pris en compte dans l'éligibilité Amen social
  - Ajoute des paramètres sur les produits alimentaires subventionnés et l'énergie

### 0.51 - [#204](https://github.com/openfisca/openfisca-tunisia/pull/204)

* Changement mineur.
* Zones impactées : `parameters/prelevements_sociaux/cotisations_sociales`.
* Détails :
  - Ajoute une référence législative pour les cotisations retraite

## 0.50 - [#198](https://github.com/openfisca/openfisca-tunisia/pull/198)

* Changement mineur.
* Zones impactées : `parameters/prelevements_sociaux/cotisations_sociales/salarie_cnrps`.
* Détails :
  - Ajoute une référence législative pour les cotisations retraite

## 0.49 - [#197](https://github.com/openfisca/openfisca-tunisia/pull/197)

* Évolution du système socio-fiscal. .
* Périodes concernées : toutes.
* Zones impactées : `parameters/prelevements_sociaux/cotisations_sociales/salarie_cnrps`.
* Détails :
  - Mise à jour des taux des cotisations retraite

## 0.48 - [#193](https://github.com/openfisca/openfisca-tunisia/pull/193)

* Évolution du système socio-fiscal. .
* Périodes concernées : toutes.
* Zones impactées : `variables/prestations/non_contributives/amen_social.py`.
* Détails :
  - Calcule `amen_social_presence_handicap_lourd`

## 0.47 - [#191](https://github.com/openfisca/openfisca-tunisia/pull/191)

* Évolution du système socio-fiscal. .
* Périodes concernées : toutes.
* Zones impactées : `variables/prestations/non_contributives/amen_social.py`.
* Détails :
  - Introduit `amen_social_revenu`

## 0.46 - [#191](https://github.com/openfisca/openfisca-tunisia/pull/191)

* Évolution du système socio-fiscal. .
* Périodes concernées : toutes.
* Zones impactées : `variables/caracteristiques_socio_demographiques/handicap.py`.
* Détails :
  - Introduit un niveau de handicap

## 0.45 - [#190](https://github.com/openfisca/openfisca-tunisia/pull/190)

* Changement mineur.
* Périodes concernées : toutes.
* Zones impactées : `parameters/atmp`.
* Détails :
  - Corrige les unités

## 0.44 - [#188](https://github.com/openfisca/openfisca-tunisia/pull/188)

* Changement mineur.
* Périodes concernées : toutes.
* Zones impactées : `parameters/prelevements_sociaux/atmp`.
* Détails :
  - Correction des labels

## 0.43 - [#187](https://github.com/openfisca/openfisca-tunisia/pull/187)

* Amélioration technique.
* Périodes concernées : toutes.
* Zones impactées : `parameters/atmp`.
* Détails :
  - Ajoute les paramètres ATMP


## 0.42 - [#186](https://github.com/openfisca/openfisca-tunisia/pull/186)

* Évolution du système socio-fiscal.
* Périodes concernées : toutes. à partir du 2020.
* Zones impactées : `prestations/non_contributives/allocation_familiale`.
* Détails :
  - Corrige `allocation_familiale`

### 0.41.6 - [#183](https://github.com/openfisca/openfisca-tunisia/pull/183)

* Évolution du système socio-fiscal.
* Périodes concernées : toutes. à partir du 2020.
* Zones impactées : `retraites`.
* Détails :
  - Mise à jour de l'âge légal

### 0.41.5 - [#184](https://github.com/openfisca/openfisca-tunisia/pull/184)

* Évolution du système socio-fiscal.
* Périodes concernées : toutes. à partir du 2020.
* Zones impactées : `marche_travail/smig_*`.
* Détails :
  - Mise à jour des séries de Smig

### 0.41.4 - [#181](https://github.com/openfisca/openfisca-tunisia/pull/181)

* Évolution du système socio-fiscal.
* Périodes concernées : après 2025-01-01
* Zones impactées : `impot_revenu`, `cotisations_sociales`.
* Détails :
  - Nouveau barème de l'IR
  - Nouveau taux de CSS
  - Nouveau prélèvement (paramètres seulement dans RSNA) pour financer l'assurance perte d'emploi

### 0.41.3 - [#179](https://github.com/openfisca/openfisca-tunisia/pull/179)

* Évolution du système socio-fiscal.
* Périodes concernées : toutes.
* Zones impactées : `prestations/non_contributives/amen_social`.
* Détails :
  - Améliore Amen social (WIP)

### 0.41.2 - [#177](https://github.com/openfisca/openfisca-tunisia/pull/177)

* Évolution du système socio-fiscal.
* Périodes concernées : toutes.
* Zones impactées : `parameters/prestations/non_contributives/amen_social`.
* Détails :
  - Corrige et enrichit les références

### 0.41.1 - [#175](https://github.com/openfisca/openfisca-tunisia/pull/175)

* Évolution du système socio-fiscal.
* Périodes concernées : toutes.
* Zones impactées : `prestations/non_contributives`.
* Détails :
  - Corrige certains attributs des paramètres

## 0.41.0 - [#174](https://github.com/openfisca/openfisca-tunisia/pull/174)

* Évolution du système socio-fiscal.
* Périodes concernées : toutes.
* Zones impactées : `prestations/non_contributives`.
* Détails :
  - Amélioration Amen social.
  - Début des allocations familiales.

### 0.40.3 - [#169](https://github.com/openfisca/openfisca-tunisia/pull/169)

* Amélioration technique.
* Zones impactées : `parameters/retraite/cnrps`.
* Détails :
  - Complète l'historique des cotisations CNRPS

### 0.40.2 - [#167](https://github.com/openfisca/openfisca-tunisia/pull/167)

* Amélioration technique.
* Zones impactées : `parameters/retraite/cnrps`.
* Détails :
  - Corrige affichage barème annuité

### 0.40.1 - [#166](https://github.com/openfisca/openfisca-tunisia/pull/166)

* Évolution du système socio-fiscal.
* Périodes concernées : toutes.
* Zones impactées : `parameters/retraite`.
* Détails :
  - Synchro avec `openfsica-tunisia-pension`

## 0.40.0 - [#161](https://github.com/openfisca/openfisca-tunisia/pull/161)

* Évolution du système socio-fiscal.
* Périodes concernées : toutes.
* Zones impactées : `tests`.
* Détails :
  - Ajoute tests css.

## 0.39.0 - [#161](https://github.com/openfisca/openfisca-tunisia/pull/161)

* Évolution du système socio-fiscal.
* Périodes concernées : toutes.
* Zones impactées : `parameters/cotisations_sociales`.
* Détails :
  - Complète l'historique des cotisations retraite.

## 0.38.0 - [#160](https://github.com/openfisca/openfisca-tunisia/pull/160)

* Évolution du système socio-fiscal.
* Périodes concernées : toutes.
* Zones impactées : `variables/cotisations_sociales`.
* Détails :
  - Différencie cotisants et retraités.

## 0.37.O - [#153](https://github.com/openfisca/openfisca-tunisia/pull/153)

* Évolution du système socio-fiscal.
* Périodes concernées : à partir du 01/01/2019
* Zones impactées : `amen_social`.
* Détails :
  - Commence à coder les prestations du programme Amen social

## 0.36.O - [#151](https://github.com/openfisca/openfisca-tunisia/pull/151)

* Évolution du système socio-fiscal.
* Périodes concernées : à partir du 01/01/2018
* Zones impactées : `contribution_sociale_solidarite`.
* Détails :
  - Implémenet la CSS
  - Nettoie le code et l'adapte aux plus récentes conventions

## 0.35.O - [#148](https://github.com/openfisca/openfisca-tunisia/pull/148)

* Changement mineur.
* Détails :
  - Régorganise les paramètres en créant marche_travail

## 0.34.O - [#147](https://github.com/openfisca/openfisca-tunisia/pull/147)

* Changement mineur.
* Détails :
  - Régorganise les paramètres en créant marche_travail

### 0.34.O - [#147](https://github.com/openfisca/openfisca-tunisia/pull/147)

* Changement mineur.
* Détails :
  - Migre vers pyproject.toml

### 0.33.4 - [#135](https://github.com/openfisca/openfisca-tunisia/pull/135)

* Changement mineur.
* Périodes concernées : aucune.
* Zones impactées : `README.md`.
* Détails :
  - Change les badges

### 0.33.3 - [#134](https://github.com/openfisca/openfisca-tunisia/pull/134)

* Amélioration technique.
* Détails :
  - Migration vers Github actions (retrait de CircleCi)

### 0.33.2 - [#126](https://github.com/openfisca/openfisca-tunisia/pull/126)

* Ajoute la validation des paramètres YAML ainsi que l'intégration à la CI tax-benefit.org.

### 0.33.1 - [#117](https://github.com/openfisca/openfisca-tunisia/pull/117)

* Mets à jour la dépendance à pytest

## 0.33.0 - [#119](https://github.com/openfisca/openfisca-tunisia/pull/119)

* Migre à `numpy` 1.18+ via `openfisca-core` v35
  * Sans impact sur le code qui ne contient pas de syntaxe numpy dépréciée

## 0.32.0 - [#115](https://github.com/openfisca/openfisca-tunisia/pull/115)

* Mets à jour les déductions pour charges de famille

### 0.31.2 - [#111](https://github.com/openfisca/openfisca-tunisia/pull/111)

* Nettoie certains tests

### 0.31.1 - [#108](https://github.com/openfisca/openfisca-tunisia/pull/108)

* Met à jour les dépendances de  pytest et openfisca-survey-manager

## 0.31.0 - [#109](https://github.com/openfisca/openfisca-tunisia/pull/109)

* Met à jour le montant de la déduction pour chef de famille suite à la Loi de Finances 2018 conformémément à l'[article 40 de l'IRPP en arabe](http://www.legislation.tn/affich-code-article/code-de-l%2526%2523039%3Bimpôt-sur-le-revenu-des-personnes-physiques-et-de-l%2526%2523039%3Bimpôt-sur-les-sociétés-article-40-__6169)

* Supprime une syntaxe obsolète de `cotisations_salarie`

## 0.30.0 - [#107](https://github.com/openfisca/openfisca-tunisia/pull/107)

* Migrate to `openfisca-core` v34
  * Migrate to v32, v33 and v34
* Update `openfisca-survey-manager` dependency to v0.32
* Remove the upper bound of children number for `Menage` entity

## 0.29.0 - [#105](https://github.com/openfisca/openfisca-tunisia/pull/105)

* Migrate tests library and syntax from `nose` to `pytest`
* Rename `tests/test_legislations.py` to `tests/test_parameters.py`
* Update tests information in `README` and set a `Debug` section
* Remove python 2 syntaxes in model and tests

### 0.28.2 - [#106](https://github.com/openfisca/openfisca-tunisia/pull/106)

* Remove python2 unicode mark

### 0.28.1 - [#102](https://github.com/openfisca/openfisca-tunisia/pull/102)

* Add 2018 + 2019 values and update metadata of `SMIG`
  * `cotisations_sociales/gen/smig_40h_horaire.yaml`
  * `cotisations_sociales/gen/smig_40h_mensuel.yaml`
  * `cotisations_sociales/gen/smig_48h_horaire.yaml`
  * `cotisations_sociales/gen/smig_48h_mensuel.yaml`
* Add 2018 + 2019 values and update metadata of `SMAG`
  * `cotisations_sociales/gen/smag_journalier.yaml`

## 0.28.0 - [#104](https://github.com/openfisca/openfisca-tunisia/pull/104)

* Migrate to `openfisca-core` v31
  * Remove the `base_function` of the variable `age_en_mois`

## 0.27.0 - [#101](https://github.com/openfisca/openfisca-tunisia/pull/101)

* Migrate to `openfisca-core` v30
  * Adapt `de_net_a_imposable` and `de_net_a_salaire_de_base` reforms

## 0.26.0 - [#90](https://github.com/openfisca/openfisca-tunisia/pull/90)

* Migrate to `openfisca-core` v29
* Clean up configuration (CI job names, old_tests residue)

## 0.25.0 - [#88](https://github.com/openfisca/openfisca-tunisia/pull/88)

* Migrate to `openfisca-core` v27 syntax

## 0.24.0 - [#87](https://github.com/openfisca/openfisca-tunisia/pull/87)

* Migrate to `openfisca-core` v26 syntax

### 0.23.1 - [#81](https://github.com/openfisca/openfisca-tunisia/pull/81)

* Update `openfisca-survey-manager` to `0.17.*` revision

## 0.23.0 - [#85](https://github.com/openfisca/openfisca-tunisia/pull/85)

* Improve `reforms/de_net_a_salaire_de_base.py`
  * Adapt with `ouvriere_2016_02.yaml` use case
* Add `reforms/de_net_a_salaire_de_base/ouvriere_2016_02.yaml` test

### 0.22.1 - [#78](https://github.com/openfisca/openfisca-tunisia/pull/78)

* Add some other missing units to `parameters`

## 0.22.0 - [#82](https://github.com/openfisca/openfisca-tunisia/pull/82)

* Migrate to openfisca-core v25 syntax
* Fix `KeyError` on `compute_cotisation`
* Rename parameters paths
  * Rename `cotisations_sociales/rsa/sal` to `cotisations_sociales/rsa/cotisations_salarie`
  * Rename `cotisations_sociales/rsaa/sal` to `cotisations_sociales/rsaa/cotisations_salarie`
* Fix `reforms` value in YAML tests

### 0.21.1 - [#75](https://github.com/openfisca/openfisca-tunisia/pull/75)

* Add missing units to `parameters`

## 0.21.0 - [#74](https://github.com/openfisca/openfisca-tunisia/pull/74)

* Migrate to openfisca-core v24 syntax

## 0.20.0 - [#71](https://github.com/openfisca/openfisca-tunisia/pull/71)

* Adapt to Python 3.6 and keep Python 2.7 compatibility
  * And delete outdated `scripts/`

## 0.19.0 - [#70](https://github.com/openfisca/openfisca-tunisia/pull/70)

* Migrate to openfisca-core v22 syntax
* Add `age_en_mois`

### 0.18.1 - [#68](https://github.com/openfisca/openfisca-tunisia/pull/68)

* Add 2017 references to `impot_revenu.bareme`

## 0.18.0 - [#67](https://github.com/openfisca/openfisca-tunisia/pull/67)

* Move tests outside `openfisca_tunisa` module
  * And delete `old_tests`
* Move PDF and Excel files from repository to public drive
* Update README with public drive link and API latest information
  * And delete old `api/` configuration

### 0.17.1 - [#66](https://github.com/openfisca/openfisca-tunisia/pull/66)

* Add continuous integration with CircleCI v2
* Add `CONTRIBUTING.md` information

## 0.17.0 - [#64](https://github.com/openfisca/openfisca-tunisia/pull/64)

* Update `smig` variable type
* Add parameters on `SMIG` _components_
  * `cotisations_sociales/gen/salaire_de_base_40h_horaire.yaml`
  * `cotisations_sociales/gen/salaire_de_base_40h_mensuel.yaml`
  * `cotisations_sociales/gen/salaire_de_base_48h_horaire.yaml`
  * `cotisations_sociales/gen/salaire_de_base_48h_mensuel.yaml`
  * `cotisations_sociales/gen/indemnite_complementaire_provisoire.yaml`
  * `cotisations_sociales/gen/majoration_smig_40h_mensuel.yaml`
  * `cotisations_sociales/gen/majoration_smig_48h_mensuel.yaml`
* Update parameters and references on `SMIG`
  * `cotisations_sociales/gen/smig_40h_horaire.yaml`
  * `cotisations_sociales/gen/smig_40h_mensuel.yaml`
  * `cotisations_sociales/gen/smig_48h_horaire.yaml`
  * `cotisations_sociales/gen/smig_48h_mensuel.yaml`
* Update parameters and references on `SMAG`
  * `cotisations_sociales/gen/smag_journalier.yaml`

### 0.16.2 - [#63](https://github.com/openfisca/openfisca-tunisia/pull/63)

* Add `notebooks/test_notebooks.py` script to execute .ipynb files
  * Add `Makefile` tag `nb` to test specified notebooks

### 0.16.1 - [#62](https://github.com/openfisca/openfisca-tunisia/pull/62)

* In `TypesRegimeSecuriteSociale` and `/parameters/cotisations_sociales`
  * Rename `cnrps_sal` to `salarie_cnrps`
  * Rename `cnrps_pen` to `pensionne_cnrps`

## 0.16.0 - [#61](https://github.com/openfisca/openfisca-tunisia/pull/61)

* Rename `categorie_salarie` to `regime_securite_sociale`

## 0.15.0 - [#58](https://github.com/openfisca/openfisca-tunisia/pull/58) [#59](https://github.com/openfisca/openfisca-tunisia/pull/59)

* Adapt to core v21.0.2 (Enum)
* Add `prestations_familiales_enfant_a_charge`
  * Update `af_nbenf`
  * Delete `smig75`
* Add `openfisca_tunisia/survey_scenario/`

### 0.14.1 - [#56](https://github.com/openfisca/openfisca-tunisia/pull/56)

* Add demo jupyter notebook and binder link

## 0.14.0 - [#55](https://github.com/openfisca/openfisca-tunisia/pull/55)

* Rename `de_net_a_brut` reform to `de_net_a_imposable`
* Create reform `de_net_a_salaire_de_base`

## 0.13.0 - [#53](https://github.com/openfisca/openfisca-tunisia/pull/53)

* Fix `de_net_a_brut` reform
* Remove python script for yaml testing

## 0.12.0 - [#50](https://github.com/openfisca/openfisca-tunisia/pull/50)

* Update barème impot sur le revenu
* Adopt long names for some parameters (far from completed)
* Update value of various déductions familiales

## 0.11.0 - [#44](https://github.com/openfisca/openfisca-tunisia/pull/44)

* Update to openfisca-core v20 syntax
* Rename `ir_brut` to `impot_revenu_brut`
* Rename `rni` to `revenu_net_imposable`

### 0.10.2 - [#39](https://github.com/openfisca/openfisca-tunisia/pull/39)

* Add installation instructions
* Translate revenus/activite/non_salarie.py labels to arabic

### 0.10.1 - [#38](https://github.com/openfisca/openfisca-tunisia/pull/38)

* Fix legislation tests

## 0.10.0

* Migrate to openfisca-core 14.0.1 syntax

## 0.9.0

* Migrate to openfisca-core 12.1.0 syntax

## 0.8.0

* Migrate to openfisca-core 10.0.2 syntax

## 0.7.0 - [#34](https://github.com/openfisca/openfisca-tunisia/pull/34)

* Rename `bic_forf_res` to `bic_forfaitaire_resultat`
* Rename `bic_sp` to `bic_societes_personnes`
* Rename `bic_sp_res` to `bic_societes_personnes_resultat`
* Rename `decl_inves` to `structure_declaration_investissement`
* Rename `fon_forf_bati_fra` to `foncier_forfaitaire_batis_frais`
* Rename `fon_forf_bati_rec` to `foncier_forfaitaire_batis_recettes`
* Rename `fon_forf_bati_rel` to `foncier_forfaitaire_batis_reliquat`
* Rename `fon_forf_bati_tax` to `foncier_forfaitaire_batis_taxe`
* Rename `fon_forf_nbat_dep` to `foncier_forfaitaire_non_batis_depenses`
* Rename `fon_forf_nbat_rec` to `foncier_forfaitaire_non_batis_recettes`
* Rename `fon_forf_nbat_tax` to `foncier_forfaitaire_non_batis_taxe`
* Rename `fon_reel_fisc` to `foncier_reel_resultat_fiscal`
* Rename `fon_sp` to `foncier_societes_personnes`

## 0.6.1

* Add cotisation `ugtt`
* Add a couple of payroll tests
