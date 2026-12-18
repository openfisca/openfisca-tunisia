"""Revenus catégoriels."""


def somme_membres(foyer_fiscal, variable, period, options=None):
    """Somme d'un revenu individuel sur tous les membres du foyer fiscal.

    Code de l'IRPP et de l'IS, article 5, alinéa 1 : le chef de famille est imposé sur ses revenus
    et ceux de ses enfants à charge (sauf imposition distincte, qui se modélise en plaçant l'enfant
    dans son propre foyer fiscal, comme déclarant). Les époux, imposés séparément, ont chacun leur
    foyer : la somme porte donc sur le déclarant et ses personnes à charge.
    """
    if options is None:
        return foyer_fiscal.sum(foyer_fiscal.members(variable, period=period))
    return foyer_fiscal.sum(
        foyer_fiscal.members(variable, period=period, options=options)
    )
