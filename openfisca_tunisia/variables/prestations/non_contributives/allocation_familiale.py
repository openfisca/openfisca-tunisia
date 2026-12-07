"""Allocations familiales non contributives (programme Amen social).

- Enfants de moins de six ans : article 11 bis de la loi organique n° 2019-10, ajouté par le
  décret-loi n° 2022-8 du 31 janvier 2022 ; montant fixé par l'arrêté conjoint du 1er avril 2022
  (paramètre `prestations.non_contributives.allocation_familiale`, à compter du 8 avril 2022).
- Enfants de 6 à 18 ans : décret n° 2025-426 du 2 octobre 2025 ; montant fixé par l'arrêté
  conjoint du 3 novembre 2025 (paramètre `prestations.non_contributives.allocation_familiale_6_18`,
  à compter du 9 novembre 2025).

Bénéficiaires : les familles pauvres et les familles à revenu limité ; « les familles à revenu
limité affiliées à l'un des régimes de sécurité sociale sont exclues » (arrêté du 3 novembre 2025,
article premier). Les textes n'excluent pas expressément les familles pauvres affiliées : la
formule suit leur lettre.

Correspondance retenue, comme pour `menage_amen_social_pauvre_ou_revenu_limite` : famille pauvre
→ carte AMG1 (`amg_1`), famille à revenu limité → carte AMG2 (`amg_2`). L'affiliation du ménage
est lue sur `couverture_sociale_legale` de l'un de ses membres.
"""

from openfisca_tunisia.variables.base import *


class allocation_familiale_non_contributive(Variable):
    value_type = float
    entity = Menage
    label = "Allocations familiales non contributives (familles pauvres et familles à revenu limité non affiliées)"
    definition_period = MONTH

    def formula(menage, period, parameters):
        return menage("allocation_familiale_non_contributive_0_5", period) + menage(
            "allocation_familiale_non_contributive_6_18", period
        )


class menage_affilie_securite_sociale(Variable):
    value_type = bool
    entity = Menage
    label = "Un membre du ménage bénéficie d'un régime légal de sécurité sociale"
    definition_period = MONTH

    def formula(menage, period):
        return menage.any(menage.members("couverture_sociale_legale", period))


class eligible_allocation_familiale_non_contributive(Variable):
    value_type = bool
    entity = Menage
    label = "Famille pauvre, ou famille à revenu limité non affiliée à un régime de sécurité sociale"
    definition_period = MONTH

    def formula(menage, period):
        pauvre = menage("amg_1", period)
        revenu_limite = menage("amg_2", period)
        affilie = menage("menage_affilie_securite_sociale", period)
        return pauvre + revenu_limite * not_(affilie)


class eligible_allocation_familiale_non_contributive_0_5(Variable):
    value_type = bool
    entity = Menage
    label = "Eligibilité à l'allocation familiale non contributive pour les enfants de moins de six ans"
    definition_period = MONTH

    def formula_2022_04_08(menage, period):
        return menage("eligible_allocation_familiale_non_contributive", period)


class eligible_allocation_familiale_non_contributive_6_18(Variable):
    value_type = bool
    entity = Menage
    label = "Eligibilité à l'allocation familiale non contributive pour les enfants de 6 à 18 ans"
    definition_period = MONTH

    def formula_2025_11_09(menage, period):
        return menage("eligible_allocation_familiale_non_contributive", period)


class allocation_familiale_non_contributive_0_5(Variable):
    value_type = float
    entity = Menage
    label = "Allocation familiale non contributive pour les enfants de moins de six ans"
    definition_period = MONTH

    def formula_2022_04_08(menage, period, parameters):
        age = menage.members("age", period)
        eligible = menage("eligible_allocation_familiale_non_contributive_0_5", period)
        nb_enfants = menage.sum((age >= 0) * (age <= 5), role=Menage.ENFANT)
        montant = parameters(period).prestations.non_contributives.allocation_familiale
        return eligible * nb_enfants * montant


class allocation_familiale_non_contributive_6_18(Variable):
    value_type = float
    entity = Menage
    label = "Allocation familiale non contributive pour les enfants de 6 à 18 ans"
    definition_period = MONTH

    def formula_2025_11_09(menage, period, parameters):
        # « âgés de 6 ans à 18 ans » : les textes ne disent pas si la dix-huitième année est
        # comprise ; elle l'est ici.
        age = menage.members("age", period)
        eligible = menage("eligible_allocation_familiale_non_contributive_6_18", period)
        nb_enfants = menage.sum((age >= 6) * (age <= 18), role=Menage.ENFANT)
        montant = parameters(
            period
        ).prestations.non_contributives.allocation_familiale_6_18
        return eligible * nb_enfants * montant
