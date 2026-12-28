"""Abstract regimes definition."""
import numpy as np
from openfisca_core.errors.variable_not_found_error import VariableNotFoundError
from openfisca_core.model_api import ETERNITY, MONTH, YEAR, Variable, date, max_, min_, set_input_divide_by_period
from openfisca_tunisia_pension.entities import Individu
from openfisca_tunisia_pension.tools import revalorise
'Régime des salariés agricoles.'
from openfisca_core.model_api import YEAR, Variable, max_, min_, where
from openfisca_tunisia_pension.entities import Individu
from openfisca_tunisia_pension.regimes.regime import AbstractRegimeEnAnnuites

class rsa_coefficient_multiplicateur(Variable):
    value_type = float
    entity = Individu
    default_value = 1.0
    label = "Coefficient multiplicateur de l'assiette des cotisations de l'année"
    definition_period = YEAR

class rsa_cotisation(Variable):
    value_type = float
    entity = Individu
    definition_period = YEAR
    label = 'cotisation retraite employeur'

    def formula(individu, period, parameters):
        NotImplementedError

class rsa_duree_assurance(Variable):
    value_type = int
    entity = Individu
    definition_period = YEAR
    label = "Durée d'assurance (trimestres validés)"

class rsa_duree_assurance_annuelle(Variable):
    value_type = float
    entity = Individu
    definition_period = YEAR
    label = "Durée d'assurance (en trimestres validés l'année considérée)"

class rsa_eligible(Variable):
    value_type = bool
    entity = Individu
    label = "L'individu est éligible à une pension"
    definition_period = YEAR

    def formula(individu, period, parameters):
        """Article 48 de la loi n° 81-6 du 12 février 1981 (JORT n° 9, p. 270).

            Condition a) : 60 ans au moins (>=, et non >). Condition b) : un stage de
            40 trimestres de cotisations effectives ou assimilées.

            Hypothèse : la condition c) de l'article 48, la cessation de toute
            activité assujettie, n'est pas modélisée.
            """
        rsa = parameters(period).retraite.rsa
        duree_assurance = individu('rsa_duree_assurance', period=period)
        age = individu('age', period=period)
        return (duree_assurance >= 4 * rsa.stage_requis) * (age >= rsa.age_legal)

class rsa_liquidation_date(Variable):
    value_type = date
    entity = Individu
    definition_period = ETERNITY
    label = 'Date de liquidation'
    default_value = date(2250, 12, 31)

class rsa_majoration_pension(Variable):
    value_type = int
    entity = Individu
    definition_period = MONTH
    label = 'Majoration de pension'

    def formula(individu, period, parameters):
        NotImplementedError

class rsa_pension(Variable):
    value_type = float
    entity = Individu
    label = 'Pension du régime des salariés agricoles'
    definition_period = YEAR

    def formula(individu, period, parameters):
        """Pension annuelle : éligibilité × taux × salaire de référence.

            Aucune pension minimale n'est appliquée : le régime ordinaire n'en comporte
            pas (l'article 96 de la loi n° 81-6, ajouté par la loi n° 89-73, vaut pour le
            régime agricole amélioré), et le plancher de 0,4 SMAG du paramètre
            `pension_min`, sans texte, ne mord pas : 40 % × 300 jours × coefficient
            (au moins 1) dépasse 0,4 SMAG.
            """
        eligible = individu('rsa_eligible', period)
        pension_brute = individu('rsa_pension_brute', period)
        return eligible * pension_brute

class rsa_pension_brute(Variable):
    value_type = float
    entity = Individu
    definition_period = YEAR
    label = 'Pension brute'

    def formula(individu, period, parameters):
        taux_de_liquidation = individu('rsa_taux_de_liquidation', period)
        salaire_de_reference = individu('rsa_salaire_de_reference', period)
        return taux_de_liquidation * salaire_de_reference

class rsa_pension_maximale(Variable):
    value_type = float
    default_value = np.inf
    entity = Individu
    definition_period = YEAR
    label = 'Pension maximale'

    def formula(individu, period, parameters):
        NotImplementedError

class rsa_pension_minimale(Variable):
    value_type = float
    entity = Individu
    definition_period = YEAR
    label = 'Pension minimale'

    def formula(individu, period, parameters):
        NotImplementedError

class rsa_pension_servie(Variable):
    value_type = float
    entity = Individu
    definition_period = YEAR
    label = 'Pension servie'

    def formula(individu, period, parameters):
        annee_de_liquidation = individu('rsa_liquidation_date', period).astype('datetime64[Y]').astype(int) + 1970
        if all(annee_de_liquidation > period.start.year):
            return individu.empty_array()
        last_year = period.last_year
        pension_au_31_decembre_annee_precedente = individu('rsa_pension_au_31_decembre', last_year)
        revalorisation = parameters(period).rsa.revalarisation_pension_servie
        pension = individu('rsa_pension_au_31_decembre', period)
        return revalorise(pension_au_31_decembre_annee_precedente, pension, annee_de_liquidation, revalorisation, period)

class rsa_salaire_de_base(Variable):
    value_type = float
    entity = Individu
    definition_period = MONTH
    label = 'Salaire de base (salaire brut)'
    set_input = set_input_divide_by_period

class rsa_salaire_de_reference(Variable):
    value_type = float
    entity = Individu
    label = 'Salaire de référence du régime des salariés agricoles'
    definition_period = YEAR

    def formula_1981_01_01(individu, period, parameters):
        """Article 50 de la loi n° 81-6 du 12 février 1981 (JORT n° 9, p. 270).

            Salaire de référence annuel = SMAG journalier × 300 jours × coefficient
            multiplicateur moyen des trois ou des cinq dernières années, la période la
            plus avantageuse étant retenue (le plus grand des deux coefficients moyens).
            Ces années précèdent l'année d'ouverture du droit, laquelle n'est donc pas
            comptée.

            Hypothèses, le texte se taisant :
            - le coefficient moyen est pondéré par les trimestres validés de chaque
              année (`rsa_duree_assurance_annuelle`) ; les années sans trimestre sont
              ignorées ; sans aucun trimestre sur la période, elle ne compte pas, et
              sans trimestre sur aucune des deux périodes le coefficient est 1
              (ouvrier ordinaire) ;
            - le SMAG est celui en vigueur au 1er janvier de l'année d'ouverture du
              droit.
            """
        rsa = parameters(period).retraite.rsa
        smag_journalier = parameters(period).marche_travail.smag_journalier
        salaire_reference = rsa.salaire_reference

        def coefficient_moyen(nombre_annees):
            somme_ponderee = 0
            trimestres = 0
            for rang in range(1, int(nombre_annees) + 1):
                annee = period.offset(-rang, 'year')
                valides = individu('rsa_duree_assurance_annuelle', annee)
                coefficient = individu('rsa_coefficient_multiplicateur', annee)
                somme_ponderee = somme_ponderee + valides * coefficient
                trimestres = trimestres + valides
            return where(trimestres > 0, somme_ponderee / max_(trimestres, 1), 0)
        coefficient = max_(coefficient_moyen(salaire_reference.periode_courte_annees), coefficient_moyen(salaire_reference.periode_longue_annees))
        coefficient = where(coefficient > 0, coefficient, 1)
        return smag_journalier * salaire_reference.jours_annuels_smag * coefficient

class rsa_taux_de_liquidation(Variable):
    value_type = float
    entity = Individu
    definition_period = YEAR
    label = 'Taux de liquidation de la pension'

    def formula(individu, period, parameters):
        """Article 49 de la loi n° 81-6 du 12 février 1981 (JORT n° 9, p. 270).

            40 % du salaire de référence pour 40 trimestres, puis 0,5 % par trimestre
            au-delà, sans excéder 80 %. Au dessous du stage, aucune pension n'est due
            (article 48) : le taux n'est alors pas utilisé.
            """
        rsa = parameters(period).retraite.rsa
        duree_assurance = individu('rsa_duree_assurance', period=period)
        trimestres_de_base = 4 * rsa.periode_remplacement_base
        taux_de_base = rsa.taux_annuite_base * rsa.periode_remplacement_base
        majoration = rsa.taux_annuite_supplementaire / 4 * max_(duree_assurance - trimestres_de_base, 0)
        return min_(taux_de_base + majoration, rsa.plaf_taux_pension)