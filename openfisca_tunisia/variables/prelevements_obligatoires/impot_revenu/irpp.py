from openfisca_tunisia.variables.base import *  # noqa analysis:ignore


class nb_enf(Variable):
    value_type = float
    entity = FoyerFiscal
    label = "Nombre d'enfants"
    definition_period = YEAR

    def formula(foyer_fiscal, period, parameters):
        """
        TODO: fixme
        """
        age = foyer_fiscal.members("age", period=period.this_year.first_month)
        famille = parameters(period.start).impot_revenu.deductions.famille

        # Enfants « âgés de moins de 20 ans » (art. 40 § II du code) : limite exclue.
        condition = (age >= 0) * (age < famille.age)
        return foyer_fiscal.sum(condition, role=FoyerFiscal.PERSONNE_A_CHARGE)


class nb_enf_sup(Variable):
    value_type = float
    entity = FoyerFiscal
    label = "Nombre d'enfants étudiants du supérieur non boursiers"
    definition_period = YEAR

    def formula(foyer_fiscal, period, parameters):
        age = foyer_fiscal.members("age", period=period.this_year.first_month)
        etudiant = foyer_fiscal.members("etudiant", period=period.this_year)
        boursier = foyer_fiscal.members("boursier", period=period.this_year)
        age_sup = parameters(period.start).impot_revenu.deductions.famille.age_sup

        # Article 40 § III : enfant poursuivant des études supérieures sans bénéfice de bourse
        # et âgé de moins de 25 ans (paramètre `age_sup`) au 1er janvier de l'année d'imposition.
        est_etudiant_eligible = etudiant * not_(boursier) * (age < age_sup)
        return foyer_fiscal.sum(
            est_etudiant_eligible, role=FoyerFiscal.PERSONNE_A_CHARGE
        )


class nb_infirme(Variable):
    value_type = float
    entity = FoyerFiscal
    label = "Nombre d'enfants infirmes"
    definition_period = YEAR

    def formula(foyer_fiscal, period):
        """
        Nombre d'enfants infirmes
        """
        infirme = foyer_fiscal.members("handicap", period=period) >= 3

        return foyer_fiscal.sum(1 * infirme, role=FoyerFiscal.PERSONNE_A_CHARGE)


class nb_parents(Variable):
    value_type = float
    default_value = 0.0
    entity = FoyerFiscal
    label = "Nombre de parents à charge"
    definition_period = YEAR


# Revenus individuels qui font d'une personne une « source de revenu » au sens de la règle du chef de
# famille (Code de l'IRPP et de l'IS, art. 40 ; note commune sur le chef de famille). Montants
# individuels saisis ou calculés, avant toute agrégation au foyer.
REVENUS_INDIVIDUELS = [
    ("salaire_imposable", True),
    ("salaire_en_nature", True),
    ("revenu_assimile_pension", False),
    ("avantages_nature_assimile_pension", False),
    ("bic_reel_res", False),
    ("bnc_reel_res_fiscal", False),
    ("bnc_forfaitaire_benefice_fiscal", False),
    ("bnc_part_benef_sp", False),
    ("beap_reel_res_fiscal", False),
    ("beap_reliq_benef_fiscal", False),
    ("beap_monogr", False),
    ("beap_part_benef_sp", False),
    ("foncier_reel_resultat_fiscal", False),
    ("foncier_societes_personnes", False),
    ("foncier_forfaitaire_batis_recettes", False),
    ("foncier_forfaitaire_non_batis_recettes", False),
    ("capm_banq", False),
    ("capm_cent", False),
    ("capm_caut", False),
    ("capm_part", False),
    ("capm_oblig", False),
    ("capm_caisse", False),
    ("capm_plfcc", False),
    ("capm_epinv", False),
    ("capm_aut", False),
    ("salaire_etranger", False),
    ("pension_etranger_transferee", False),
    ("pension_etranger_non_transferee", False),
    ("autres_revenus_etranger", False),
]


class dispose_d_un_revenu(Variable):
    value_type = bool
    entity = Individu
    label = "La personne dispose d'une source de revenu propre durant l'année"
    definition_period = YEAR

    def formula(individu, period):
        total = individu.empty_array()
        for nom, mensuel in REVENUS_INDIVIDUELS:
            montant = (
                individu(nom, period, options=[ADD])
                if mensuel
                else individu(nom, period)
            )
            total = total + (montant != 0)
        # Le chiffre d'affaires du régime forfaitaire est saisi au foyer : il est attribué au déclarant.
        forfait = individu.foyer_fiscal("chiffre_affaires_soumis_au_forfait", period)
        declarant = individu.has_role(FoyerFiscal.DECLARANT_PRINCIPAL)
        return (total > 0) + declarant * (forfait > 0)


class conjoint_dans_le_menage(Variable):
    value_type = bool
    entity = Individu
    label = "Le conjoint de la personne vit dans le même ménage"
    definition_period = YEAR

    def formula(individu, period):
        menage = individu.menage
        a_un_conjoint = menage.nb_persons(Menage.CONJOINT) > 0
        est_reference = individu.has_role(Menage.PERSONNE_DE_REFERENCE)
        est_conjoint = individu.has_role(Menage.CONJOINT)
        return est_conjoint + est_reference * a_un_conjoint


class conjoint_dispose_d_un_revenu(Variable):
    value_type = bool
    entity = Individu
    label = (
        "Le conjoint de la personne (même ménage) dispose d'une source de revenu propre"
    )
    definition_period = YEAR

    def formula(individu, period):
        menage = individu.menage
        revenu_reference = menage.personne_de_reference("dispose_d_un_revenu", period)
        revenu_conjoint = menage.conjoint("dispose_d_un_revenu", period)
        est_reference = individu.has_role(Menage.PERSONNE_DE_REFERENCE)
        est_conjoint = individu.has_role(Menage.CONJOINT)
        return est_reference * revenu_conjoint + est_conjoint * revenu_reference


class chef_de_famille(Variable):
    value_type = bool
    entity = FoyerFiscal
    label = "Indicatrice de chef de famille"
    definition_period = YEAR
    set_input = set_input_dispatch_by_period

    # Du point de vue fiscal, est considéré chef de famille :
    # - L’époux ;
    # - Le divorcé ou la divorcée qui a la garde des enfants (divorce & enfnats);
    # - Le veuf ou la veuve même sans enfants à charge;
    # - L’adoptant ou l’adoptante (adoptant). TODO
    # Cependant, l’épouse a la qualité de chef de famille dans les deux cas suivants :
    # - Lorsqu’elle justifie que le mari ne dispose d’aucune source de revenu durant l’année de réalisation du
    #   revenu. Tel est le cas d’une femme qui dispose d’un revenu et dont le mari, poursuivant des études, ne dispose
    #   d’aucun revenu propre. (dispose_d_un_revenu, conjoint_dispose_d_un_revenu)
    # - Lorsque remariée, elle a la garde d’enfants issus d’un précédent mariage. TODO
    # Compte tenu de ce qui précède, n’est pas considéré comme chef de famille et ne bénéficie d’aucune déduction :
    # - Le célibataire ou la célibataire ;
    # - Le divorcé ou la divorcée qui n’a pas la garde des enfants ;
    # - La femme durant le mariage (sauf si elle dispose d’un revenu alors que son mari ne dispose d’aucun revenu) ;
    # - L’époux qui ne dispose pas d’une source de revenu. Dans ce cas, l’épouse acquiert la qualité de chef de famille
    #   au cas où elle réalise des revenus.

    # Les époux sont imposés séparément, chacun dans son foyer : la règle de l'épouse lit le revenu
    # du conjoint dans le ménage (rôles personne de référence et conjoint). Sans conjoint dans le
    # ménage, l'époux reste chef de famille et l'épouse ne l'est pas. Lorsque ni l'un ni l'autre n'a
    # de revenu, l'époux reste chef de famille (sans effet sur l'impôt).
    def formula(foyer_fiscal, period):
        male = foyer_fiscal.declarant_principal("male", period=period)
        marie = foyer_fiscal.declarant_principal("marie", period=period)
        divorce = foyer_fiscal.declarant_principal("divorce", period=period)
        veuf = foyer_fiscal.declarant_principal("veuf", period=period)
        nb_enf = foyer_fiscal("nb_enf", period=period)
        revenu = foyer_fiscal.declarant_principal("dispose_d_un_revenu", period=period)
        conjoint_present = foyer_fiscal.declarant_principal(
            "conjoint_dans_le_menage", period=period
        )
        revenu_conjoint = foyer_fiscal.declarant_principal(
            "conjoint_dispose_d_un_revenu", period=period
        )
        # L'épouse est chef de famille si le mari n'a aucune source de revenu et qu'elle en a une ;
        # le mari perd alors cette qualité.
        transfert = conjoint_present & not_(revenu_conjoint)
        epouse_chef = marie & not_(male) & transfert & revenu
        epoux_chef = (
            marie & male & not_(conjoint_present & not_(revenu) & revenu_conjoint)
        )
        return veuf | epoux_chef | epouse_chef | (divorce & (nb_enf > 0))


# Revenus catégoriels (voir répertoire idoine)
# 1. Bénéfices industriels et commerciaux  bic.py
# 2. Bénéfices des professions non commerciales  bnc.py
# 3. Bénéfices de l'exploitation agricole et de pêche beap.py
# 4. Revenus fonciers foncier.py
# 5. Traitements, salaires, indemnités, pensions et rentes viagères  tspr.py
# 6. Revenus de valeurs mobilières et de capitaux mobiliers  rvcm.py
# 7. revenus de source étrangère

# Déroulé du calcul de l'irpp


class rng(Variable):
    value_type = float
    entity = FoyerFiscal
    label = "Revenu net global"
    definition_period = YEAR

    def formula(foyer_fiscal, period):
        return (
            foyer_fiscal("bic", period=period)
            + foyer_fiscal("bnc", period=period)
            + foyer_fiscal("beap", period=period)
            + foyer_fiscal("revenus_fonciers", period=period)
            + foyer_fiscal("tspr", period=period)
            + foyer_fiscal("rvcm", period=period)
            + foyer_fiscal("revenus_source_etrangere", period=period)
        )


#############################
#    Déductions
#############################

# # 1/ Au titre des revenus et bénéfices provenant de l’activité

# # 2/ Autres déductions


class deduction_interets(Variable):
    value_type = float
    entity = FoyerFiscal
    label = "Déductions intérêts issus de comptes spéciaux ou d'obligations"
    definition_period = YEAR

    def formula(foyer_fiscal, period, parameters):
        compte_special_epargne_banque = foyer_fiscal.sum(
            foyer_fiscal.members("compte_special_epargne_banque", period=period)
        )
        compte_special_epargne_cent = foyer_fiscal.sum(
            foyer_fiscal.members("compte_special_epargne_cent", period=period)
        )
        emprunt_obligataire = foyer_fiscal.sum(
            foyer_fiscal.members("emprunt_obligataire", period=period)
        )
        deductions = parameters(period.start).impot_revenu.deductions

        interets_bancaires = min_(
            compte_special_epargne_banque + compte_special_epargne_cent,
            deductions.interets_comptes_speciaux_epargne_bancaires.plaf,
        )

        return min_(
            interets_bancaires + emprunt_obligataire,
            deductions.interets_emprunts_obligataires.plaf,
        )


class deduction_famille(Variable):
    value_type = float
    entity = FoyerFiscal
    label = "Déductions pour situation et charges de famille"
    definition_period = YEAR

    def formula(foyer_fiscal, period, parameters):
        rng = foyer_fiscal("rng", period=period)
        chef_de_famille = foyer_fiscal("chef_de_famille", period=period)
        nb_enf = foyer_fiscal("nb_enf", period=period)
        nb_infirme = foyer_fiscal("nb_infirme", period=period)
        nb_enf_sup = foyer_fiscal("nb_enf_sup", period=period)
        nb_parents = foyer_fiscal("nb_parents", period=period)

        famille = parameters(period.start).impot_revenu.deductions.famille

        #  chef de famille
        chef_de_famille = famille.chef_de_famille * chef_de_famille

        infirme = famille.infirme * nb_infirme
        nb_enf = max_(nb_enf - nb_infirme - nb_enf_sup, 0)
        enf = (
            (nb_enf >= 1) * famille.enf1
            + (nb_enf >= 2) * famille.enf2
            + (nb_enf >= 3) * famille.enf3
            + (nb_enf >= 4) * famille.enf4
        )

        sup = famille.enf_sup * nb_enf_sup

        parent = min_(famille.parent_taux * rng, famille.parent_max) * nb_parents

        res = chef_de_famille + enf + sup + infirme + parent
        return res


class deduction_rente(Variable):
    value_type = float
    entity = FoyerFiscal
    label = "Arrérages et rentes payées à titre obligatoire et gratuit"
    definition_period = YEAR

    def formula(foyer_fiscal, period):
        # rente est définie pour l'individu : on somme les rentes des membres du foyer.
        rente = foyer_fiscal.members("rente", period=period)

        return foyer_fiscal.sum(rente)  # TODO:


class deduction_assurance_vie(Variable):
    value_type = float
    entity = FoyerFiscal
    label = "Primes afférentes aux contrats d'assurance-vie collectifs ou individuels"
    definition_period = YEAR

    def formula(foyer_fiscal, period, parameters):
        primes_assurance_vie = foyer_fiscal.members(
            "prime_assurance_vie", period=period
        )
        somme_primes_assurance_vie = foyer_fiscal.sum(primes_assurance_vie)
        marie = foyer_fiscal.declarant_principal("statut_marital", period=period)
        nb_enf = foyer_fiscal("nb_enf", period=period)
        assurance_vie = parameters(period.start).impot_revenu.deductions.assurance_vie
        # Article 39 § I-2 du code, rédaction d'origine : la majoration est réservée à
        # « chacun des quatre premiers enfants à charge ». La limite de rang disparaît avec
        # l'article 52 de la loi de finances pour 1998, qui vise « chacun des enfants à
        # charge ». D'où un rang maximal daté plutôt qu'un nombre en dur.
        nb_enf_majores = min_(nb_enf, assurance_vie.nb_enfants_max)
        deduction = min_(
            somme_primes_assurance_vie,
            assurance_vie.plaf
            + marie * assurance_vie.conj_plaf
            + nb_enf_majores * assurance_vie.enf_plaf,
        )
        return deduction


#     - Les remboursements des prêts universitaires en principal et en intérêts
#    - Revenus et bénéfices réinvestis dans les conditions et limites
#    prévues par la législation en vigueur dont notamment :
#     les revenus provenant de l'exportation, totalement pendant 10
#    ans à partir de la première opération d'exportation;
#     les revenus provenant de l’hébergement et de la restauration
#    des étudiants pendant dix ans ;
#     les revenus provenant du courtage international dans la limite
#    de 50% pendant 10 ans à partir de la première opération de courtage
#    international;
#     les montants déposés dans les comptes-épargne pour
#    l’investissement et dans les comptes-épargne en actions dans la
#    limite de 20.000D par an et sous réserve du minimum d’IR ;
#     la plus-value provenant des opérations de transmission des
#    entreprises en difficultés économiques ou des entreprises sous
#    forme de participations ou d’actifs pour départ du propriétaire à la
#    retraite ou pour incapacité de poursuivre la gestion et ce, sous
#    certaines conditions,
#     la plus-value provenant de l’apport d’une entreprise individuelle
#    au capital d’une société ;
#     les revenus réinvestis dans la souscription au capital des
#    entreprises dans les conditions prévues par la législation relative aux
#    incitations fiscales;
#     les revenus réinvestis dans la réalisation de projets
#    d’hébergement et de restauration universitaires sous réserve du
#    minimum d’IR.
#     Les revenus provenant de la location des terres agricoles
#    réservées aux grandes cultures objet de contrat de location conclus
#    pour une période minimale de trois ans.


class deduction_smig(Variable):
    value_type = float
    entity = FoyerFiscal
    label = "Déduction supplémentaire pour les salariés payés au SMIG et SMAG"
    definition_period = YEAR

    def formula(foyer_fiscal, period):
        chef = foyer_fiscal("chef_de_famille", period=period)

        return 0 * chef  # TODO: voir avec tspr


class deduction_cea(Variable):
    value_type = float
    entity = FoyerFiscal
    label = "Déduction pour Compte Épargne en Actions (CEA)"
    definition_period = YEAR

    # Le compte épargne en actions est créé par la loi n° 99-92, exécutoire le 26 août 1999 :
    # aucune déduction auparavant. Jusqu'aux revenus de 2002, seule la moitié des dépôts est
    # déductible, dans la limite du plafond.
    def formula_1999_08_26(foyer_fiscal, period, parameters):
        cea = foyer_fiscal.sum(
            foyer_fiscal.members("compte_epargne_en_actions", period=period)
        )
        cea_cei = parameters(period.start).impot_revenu.deductions.cea_cei
        return min_(cea_cei.cea_quote_part * cea, cea_cei.cea)


class deduction_cei(Variable):
    value_type = float
    entity = FoyerFiscal
    label = "Déduction pour Compte Épargne Investissement (CEI)"
    definition_period = YEAR

    # Le compte épargne pour l'investissement est créé par la loi de finances pour 2003.
    def formula_2003_01_01(foyer_fiscal, period, parameters):
        cei = foyer_fiscal.sum(
            foyer_fiscal.members("compte_epargne_investissement", period=period)
        )
        plafond = parameters(period.start).impot_revenu.deductions.cea_cei.cei
        return min_(cei, plafond)


class interets_acquisition_logement_deductible(Variable):
    value_type = float
    entity = FoyerFiscal
    label = "Intérêts d'acquisition de l'habitation principale déductibles (plafonnés selon le coût)"
    definition_period = YEAR

    def formula(foyer_fiscal, period, parameters):
        interets = foyer_fiscal.sum(
            foyer_fiscal.members("interets_acquisition_logement", period=period)
        )
        cout = foyer_fiscal.sum(
            foyer_fiscal.members("cout_acquisition_logement", period=period)
        )
        plafond_cout = parameters(
            period.start
        ).impot_revenu.deductions.logement.prix_max
        # Si le plafond_cout est 0, c'est qu'il n'y a pas de plafond applicable (ex: avant 2016)
        # S'il y a un plafond, la déduction saute si le coût dépasse le plafond.
        condition = (plafond_cout == 0) + (cout <= plafond_cout)
        return interets * condition


class deficits_anterieurs_reportables(Variable):
    value_type = float
    default_value = 0.0
    entity = FoyerFiscal
    label = "Déficits antérieurs reportables (Article 11)"
    definition_period = YEAR


class deductions_base(Variable):
    value_type = float
    entity = FoyerFiscal
    label = "Déductions communes (hors investissement et assurance-vie)"
    definition_period = YEAR

    def formula(foyer_fiscal, period):
        return (
            foyer_fiscal("deficits_anterieurs_reportables", period=period)
            + foyer_fiscal("deduction_famille", period=period)
            + foyer_fiscal.declarant_principal("rente", period=period)
            + foyer_fiscal("deduction_interets", period=period)
            + foyer_fiscal.sum(
                foyer_fiscal.members(
                    "plus_value_cession_actifs_cotes_bourse", period=period
                )
            )
            + foyer_fiscal("interets_acquisition_logement_deductible", period=period)
            + foyer_fiscal.sum(
                foyer_fiscal.members("pret_universitaire", period=period)
            )
            + foyer_fiscal.sum(foyer_fiscal.members("dons", period=period))
            + foyer_fiscal.sum(
                foyer_fiscal.members("cotisations_non_affilie", period=period)
            )
        )


class assiette_avant_avantages(Variable):
    value_type = float
    entity = FoyerFiscal
    label = "Assiette imposable avant déductions soumises au minimum d'impôt"
    definition_period = YEAR

    def formula(foyer_fiscal, period):
        return max_(
            foyer_fiscal("rng", period) - foyer_fiscal("deductions_base", period), 0
        )


class impot_avant_avantages(Variable):
    value_type = float
    entity = FoyerFiscal
    label = "Impôt dû avant avantages fiscaux"
    definition_period = YEAR

    def formula(foyer_fiscal, period, parameters):
        base = foyer_fiscal("assiette_avant_avantages", period=period)
        bareme = parameters(period.start).impot_revenu.bareme
        return bareme.calc(base)


class minimum_impot(Variable):
    value_type = float
    entity = FoyerFiscal
    label = "Minimum d'impôt exigible (Article 12 bis)"
    definition_period = YEAR

    def formula(foyer_fiscal, period, parameters):
        impot_theorique = foyer_fiscal("impot_avant_avantages", period=period)
        taux = parameters(period.start).impot_revenu.minimum_impot.taux
        return impot_theorique * taux


class investissement_deductible_integralement(Variable):
    value_type = float
    default_value = 0.0
    entity = FoyerFiscal
    label = "Investissements donnant droit à une déduction intégrale des revenus (Développement régional, Agriculture, etc.)"
    definition_period = YEAR


class investissement_deductible_partiellement(Variable):
    value_type = float
    default_value = 0.0
    entity = FoyerFiscal
    label = "Investissements donnant droit à une déduction partielle (limités par un % du revenu imposable)"
    definition_period = YEAR


class deduction_investissement_autre(Variable):
    value_type = float
    entity = FoyerFiscal
    label = "Déduction totale au titre des investissements physiques et financiers (hors CEA/CEI/Assurance Vie)"
    definition_period = YEAR

    def formula(foyer_fiscal, period, parameters):
        taux_plafond = parameters(
            period.start
        ).impot_revenu.deductions.investissements.taux_plafond_partiel
        # L'assiette de plafonnement est classiquement le revenu net après déductions communes
        revenu_plafonnable = foyer_fiscal("assiette_avant_avantages", period=period)

        plafond = revenu_plafonnable * taux_plafond

        integral = foyer_fiscal(
            "investissement_deductible_integralement", period=period
        )
        partiel = foyer_fiscal("investissement_deductible_partiellement", period=period)

        return integral + min_(partiel, plafond)


class deductions_investissement(Variable):
    value_type = float
    entity = FoyerFiscal
    label = "Déductions pour investissement et épargne longue"
    definition_period = YEAR

    def formula(foyer_fiscal, period):
        return (
            foyer_fiscal("deduction_assurance_vie", period=period)
            + foyer_fiscal("deduction_cea", period=period)
            + foyer_fiscal("deduction_cei", period=period)
            + foyer_fiscal("deduction_investissement_autre", period=period)
        )


class deductions(Variable):
    value_type = float
    entity = FoyerFiscal
    label = "Total des déductions"
    definition_period = YEAR

    def formula(foyer_fiscal, period):
        return foyer_fiscal("deductions_base", period) + foyer_fiscal(
            "deductions_investissement", period
        )


class revenu_net_imposable(Variable):
    value_type = float
    entity = FoyerFiscal
    label = "Revenu net imposable"
    definition_period = YEAR

    def formula(foyer_fiscal, period):
        """
        Revenu net imposable ie soumis à au barême de l'impôt après déduction des dépenses
        et charges professionnelles et des revenus non soumis à l'impôt
        """
        return max_(
            foyer_fiscal("assiette_avant_avantages", period)
            - foyer_fiscal("deductions_investissement", period),
            0,
        )


class impot_revenu_brut(Variable):
    value_type = float
    entity = FoyerFiscal
    label = "Impôt brut avant non-imposabilité (Barème IRPP)"
    definition_period = YEAR

    def formula(foyer_fiscal, period, parameters):
        revenu_net_imposable = foyer_fiscal("revenu_net_imposable", period=period)
        bareme = parameters(period.start).impot_revenu.bareme
        impot_calcule = bareme.calc(revenu_net_imposable)
        impot_min = foyer_fiscal("minimum_impot", period=period)
        return max_(impot_calcule, impot_min)


class chiffre_affaires_soumis_au_forfait(Variable):
    value_type = float
    default_value = 0.0
    entity = FoyerFiscal
    label = (
        "Chiffre d'Affaires soumis au régime forfaitaire (exclus de l'IRPP classique)"
    )
    definition_period = YEAR


class etablissement_zone_communale(Variable):
    value_type = bool
    default_value = False
    entity = FoyerFiscal
    label = (
        "L'établissement soumis au régime forfaitaire est implanté dans une zone "
        "communale (minimum d'impôt majoré, art. 44 bis-sexies du CIRPPIS — "
        "distinction instaurée par la LF 2014)"
    )
    definition_period = YEAR


class impot_regime_forfaitaire_du(Variable):
    value_type = float
    entity = FoyerFiscal
    label = "Impôt dû au titre du Régime Forfaitaire"
    definition_period = YEAR

    def formula_2011_01_01(foyer_fiscal, period, parameters):
        # LF 2011 (loi 2010-58, art. 32) : taux proportionnel sur le chiffre
        # d'affaires TOTAL, avec minimum en plancher. Limite assumée : taux
        # « achat-revente/production » (2 %) pour tous — pas d'input distinguant
        # les activités de services (2,5 %, paramètre taux_imposition_services).
        ca = foyer_fiscal("chiffre_affaires_soumis_au_forfait", period=period)
        f = parameters(period.start).impot_revenu.regimes_speciaux.forfaitaire
        zone_communale = foyer_fiscal("etablissement_zone_communale", period=period)
        minimum = where(
            zone_communale, f.minimum_zone_communale, f.minimum_hors_zone_communale
        )
        return (ca > 0) * max_(ca * f.taux_imposition, minimum)

    def formula_2016_01_01(foyer_fiscal, period, parameters):
        # LF 2016 (loi 2015-53, art. 17 ; NC DGI n° 27/2016) : minimum selon la
        # zone + taux unifié (3 %) sur la FRACTION du chiffre d'affaires
        # excédant la franchise (10 000 DT).
        ca = foyer_fiscal("chiffre_affaires_soumis_au_forfait", period=period)
        f = parameters(period.start).impot_revenu.regimes_speciaux.forfaitaire
        zone_communale = foyer_fiscal("etablissement_zone_communale", period=period)
        minimum = where(
            zone_communale, f.minimum_zone_communale, f.minimum_hors_zone_communale
        )
        return (ca > 0) * (
            minimum + f.taux_imposition * max_(ca - f.franchise_chiffre_affaires, 0)
        )


class revenus_titres_porteur_anonymes(Variable):
    value_type = float
    default_value = 0.0
    entity = FoyerFiscal
    label = "Revenus de capitaux mobiliers au porteur dont le bénéficiaire n'est pas révélé à l'administration, hors obligations (retenue libératoire, 1990-1996)"
    definition_period = YEAR


class revenus_obligations_porteur_anonymes(Variable):
    value_type = float
    default_value = 0.0
    entity = FoyerFiscal
    label = "Revenus des obligations au porteur dont le bénéficiaire n'est pas révélé à l'administration (retenue libératoire, 1992-1996)"
    definition_period = YEAR


class revenus_distribues_retenue_liberatoire(Variable):
    value_type = float
    default_value = 0.0
    entity = FoyerFiscal
    label = (
        "Revenus distribués soumis à la retenue à la source libératoire (depuis 2015)"
    )
    definition_period = YEAR


class revenus_capitaux_mobiliers_retenue_liberatoire(Variable):
    value_type = float
    default_value = 0.0
    entity = FoyerFiscal
    label = "Revenus de capitaux mobiliers soumis à la retenue à la source libératoire (2021)"
    definition_period = YEAR


def _retenue_titres_anonymes(foyer_fiscal, period, retenue_source, obligations):
    impot = (
        foyer_fiscal("revenus_titres_porteur_anonymes", period)
        * retenue_source.taux_titres_porteur_anonymes
    )
    if obligations:
        impot = (
            impot
            + foyer_fiscal("revenus_obligations_porteur_anonymes", period)
            * retenue_source.taux_obligations_porteur_anonymes
        )
    return impot


def _retenue_revenus_distribues(foyer_fiscal, period, parameters):
    taux = parameters(
        period.start
    ).impot_revenu.valeurs_mobilieres.revenus_distribues.taux_retenue_source
    return foyer_fiscal("revenus_distribues_retenue_liberatoire", period) * taux


class impot_sur_retenue_liberatoire(Variable):
    value_type = float
    entity = FoyerFiscal
    label = "Impôt (Retenue) dû sur revenus libératoires"
    definition_period = YEAR
    reference = "Code de l'IRPP et de l'IS, article 52"
    documentation = """
    Retenues à la source libératoires subies par un foyer résident : le revenu qui les
    supporte sort du revenu soumis au barème. Chaque catégorie de revenu est une variable
    d'entrée, et chaque taux une feuille datée de l'article 52 :

    - 1990-1996 : titres au porteur anonymes (et obligations au porteur anonymes à partir de
      1992) ;
    - depuis 2015 : revenus distribués ;
    - 2021 : revenus de capitaux mobiliers.

    De 1997 à 2014, aucune retenue libératoire ne frappe ces revenus pour un résident. Ne sont
    pas couverts : la retenue de 35 % sur les dépôts à terme (10 juin au 31 décembre 2020) et
    l'impôt libératoire sur la plus-value de cession de titres.
    """

    def formula_1990_01_01(foyer_fiscal, period, parameters):
        retenue_source = parameters(
            period.start
        ).impot_revenu.capitaux_mobiliers.retenue_source
        return _retenue_titres_anonymes(
            foyer_fiscal, period, retenue_source, obligations=False
        )

    def formula_1992_01_01(foyer_fiscal, period, parameters):
        # La loi de finances pour 1992 est exécutoire le 2 janvier 1992 : ses taux sont lus à
        # cette date pour les revenus de 1992.
        retenue_source = parameters(
            period.start.offset(1, "day")
        ).impot_revenu.capitaux_mobiliers.retenue_source
        return _retenue_titres_anonymes(
            foyer_fiscal, period, retenue_source, obligations=True
        )

    def formula_1993_01_01(foyer_fiscal, period, parameters):
        retenue_source = parameters(
            period.start
        ).impot_revenu.capitaux_mobiliers.retenue_source
        return _retenue_titres_anonymes(
            foyer_fiscal, period, retenue_source, obligations=True
        )

    def formula_1997_01_01(foyer_fiscal, period):
        return foyer_fiscal.empty_array()

    def formula_2015_01_01(foyer_fiscal, period, parameters):
        return _retenue_revenus_distribues(foyer_fiscal, period, parameters)

    def formula_2021_01_01(foyer_fiscal, period, parameters):
        taux = parameters(
            period.start
        ).impot_revenu.capitaux_mobiliers.retenue_source.taux_liberatoire
        return _retenue_revenus_distribues(
            foyer_fiscal, period, parameters
        ) + taux * foyer_fiscal(
            "revenus_capitaux_mobiliers_retenue_liberatoire", period
        )

    def formula_2022_01_01(foyer_fiscal, period, parameters):
        return _retenue_revenus_distribues(foyer_fiscal, period, parameters)


class impot_total_du(Variable):
    value_type = float
    entity = FoyerFiscal
    label = "Impôt Total Dû (IRPP au barème + Forfaitaire + Retenues Libératoires)"
    definition_period = YEAR

    def formula(foyer_fiscal, period):
        return (
            foyer_fiscal("irpp", period=period)
            + foyer_fiscal("impot_regime_forfaitaire_du", period=period)
            + foyer_fiscal("impot_sur_retenue_liberatoire", period=period)
        )


class exoneration(Variable):
    value_type = bool
    entity = FoyerFiscal
    label = "Exoneration de l'impôt sur le revenu des personnes physiques"
    definition_period = YEAR
    end = "2016-12-31"

    def formula_2014(foyer_fiscal, period, parameters):
        # Les éligibles ne doivent percevoir que des salaires et des pensions
        rng = foyer_fiscal("rng", period=period)
        tspr = foyer_fiscal("tspr", period=period)
        eligble = rng == tspr
        # Condition de revenu
        deduction_famille = foyer_fiscal("deduction_famille", period=period)
        condition_de_revenu = (rng - deduction_famille) <= parameters(
            period.start
        ).impot_revenu.exoneration.seuil
        return eligble * condition_de_revenu


class irpp(Variable):
    value_type = float
    entity = FoyerFiscal
    label = "Impôt sur le revenu des personnes physiques"
    definition_period = YEAR

    def formula(foyer_fiscal, period):
        impot_revenu_brut = foyer_fiscal("impot_revenu_brut", period=period)
        exoneration = foyer_fiscal("exoneration", period=period)
        return impot_revenu_brut * not_(exoneration)


class credit_impot_etranger(Variable):
    value_type = float
    default_value = 0.0
    entity = FoyerFiscal
    label = "Crédit d'impôt imputable sur les revenus de source étrangère"
    definition_period = YEAR


class irpp_salarie_preleve_a_la_source(Variable):
    value_type = float
    entity = Individu
    label = "Impôt sur le revenu des personnes physiques prélevé à la source pour les salariés"
    definition_period = MONTH

    def formula(individu, period, parameters):
        salaire_imposable = individu("salaire_imposable", period=period)
        # Les déductions pour charges de famille ne s'appliquent qu'au salaire du chef de famille
        # (déclarant), pas à celui d'une personne à charge dont le revenu est ajouté au foyer (art. 5).
        deduction_famille_annuelle = individu.foyer_fiscal(
            "deduction_famille", period=period.this_year
        ) * individu.has_role(FoyerFiscal.DECLARANT_PRINCIPAL)

        return calcule_impot_revenu_brut(
            salaire_imposable,
            deduction_famille_annuelle,
            period,
            parameters,
        )


class acomptes_provisionnels(Variable):
    value_type = float
    entity = Individu
    label = "Acomptes provisionnels versés durant l'année"
    definition_period = YEAR


class retenues_source_non_salariales(Variable):
    value_type = float
    entity = Individu
    label = (
        "Retenues à la source subies sur les autres revenus (loyers, honoraires, etc.)"
    )
    definition_period = YEAR


class irpp_net_a_payer(Variable):
    value_type = float
    entity = FoyerFiscal
    label = "IRPP net des acomptes et prélèvements à la source"
    definition_period = YEAR

    def formula(foyer_fiscal, period, parameters):
        impot_total = foyer_fiscal("impot_total_du", period)
        ras_salaires = foyer_fiscal.sum(
            foyer_fiscal.members(
                "irpp_salarie_preleve_a_la_source", period, options=[ADD]
            )
        )
        acomptes = foyer_fiscal.sum(
            foyer_fiscal.members("acomptes_provisionnels", period)
        )
        ras_autres = foyer_fiscal.sum(
            foyer_fiscal.members("retenues_source_non_salariales", period)
        )
        credits_etranger = foyer_fiscal("credit_impot_etranger", period)
        net = impot_total - ras_salaires - acomptes - ras_autres - credits_etranger
        return net


# Utils


def calcule_base_imposable(
    salaire_mensuel, deduction_famille_annuelle, period, parameters
):
    revenu_assimile_salaire = salaire_mensuel
    smig_40h_mensuel = parameters(period.start).marche_travail.smig_40h_mensuel
    smig = revenu_assimile_salaire <= smig_40h_mensuel
    tspr = parameters(period.start).impot_revenu.tspr
    abattement_frais_professionnels = min_(
        tspr.abat_sal * revenu_assimile_salaire, tspr.max_abat_sal / 12
    )

    # Déduction supplémentaire au salaire minimum : à partir des revenus de 2004 (loi n° 2004-90, article 49).
    abattement_smig = tspr.abattement_pour_salaire_minimum if period.start.year >= 2004 else 0
    if period.start.year >= 2011:
        revenu_assimile_salaire_apres_abattement = max_(
            revenu_assimile_salaire
            - abattement_frais_professionnels
            - max_(
                smig * tspr.abattement_pour_salaire_minimum,
                (revenu_assimile_salaire <= tspr.smig_ext)
                * tspr.abattement_pour_salaire_minimum,
            ),
            0,
        )
    else:
        revenu_assimile_salaire_apres_abattement = max_(
            revenu_assimile_salaire
            - abattement_frais_professionnels
            - smig * abattement_smig,
            0,
        )

    non_exonere = revenu_assimile_salaire_apres_abattement >= 0
    if 2014 <= period.start.year <= 2016:
        non_exonere = (
            12 * revenu_assimile_salaire_apres_abattement - deduction_famille_annuelle
        ) > parameters(period.start).impot_revenu.exoneration.seuil

    return non_exonere, revenu_assimile_salaire_apres_abattement


def calcule_impot_revenu_brut(
    salaire_mensuel, deduction_famille_annuelle, period, parameters
):
    non_exonere, revenu_assimile_salaire_apres_abattement = calcule_base_imposable(
        salaire_mensuel, deduction_famille_annuelle, period, parameters
    )
    bareme = parameters(period.start).impot_revenu.bareme
    return (
        non_exonere
        * bareme.calc(
            12 * revenu_assimile_salaire_apres_abattement - deduction_famille_annuelle
        )
    ) / 12
