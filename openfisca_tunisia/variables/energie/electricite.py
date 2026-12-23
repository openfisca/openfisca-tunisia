"""Facture d'électricité basse tension résidentielle de la STEG (tranche économique)."""

import numpy as np

from openfisca_tunisia.variables.base import *  # noqa analysis:ignore


class electricite_consommation_mensuelle(Variable):
    value_type = float
    entity = Menage
    label = "Consommation mensuelle d'électricité du ménage (kWh)"
    definition_period = MONTH
    unit = 'kWh'


class electricite_prix_energie_hors_taxes(Variable):
    value_type = float
    entity = Menage
    label = "Prix hors taxes de l'énergie électrique facturé au ménage (millimes par mois)"
    reference = 'Grilles de la STEG, basse tension, tranche économique résidentielle (energie.electricite)'
    definition_period = MONTH
    unit = 'millimes'
    documentation = '''
    Tarif économique (abonnés de 1 et 2 kVA) supposé. Jusqu'au seuil du prix unique (inclus), ou sur toute la
    consommation depuis la grille du 1er mai 2022, prix de la tranche atteinte sur toute la consommation ; au-delà
    du seuil (grilles de 2014 à 2019), prix par palier. Hors redevance de puissance, taxes, surtaxe municipale et
    taxe au profit du Fonds de transition énergétique.
    '''

    def formula_2014_05_01(menage, period, parameters):
        kwh = menage('electricite_consommation_mensuelle', period)
        p = parameters(period).energie.electricite
        bareme = p.tarifs_par_tranche
        # Une consommation égale à une borne appartient à la tranche inférieure (1-50, 51-100, ...).
        tranche = np.searchsorted(bareme.thresholds[1:], kwh, side='left')
        prix_unique = kwh * np.array(bareme.amounts)[tranche]
        prix_paliers = p.prix_par_palier.calc(kwh)
        tout_a_la_tranche = p.prix_de_la_tranche_atteinte_sur_toute_la_consommation
        return where(tout_a_la_tranche + (kwh <= p.seuil_du_prix_unique), prix_unique, prix_paliers)
