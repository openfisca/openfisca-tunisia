#! /usr/bin/env bash
# Retire les libellés arabes (label_ar, short_label_ar, description_ar) de units.yaml et des
# paramètres, dans la copie de travail d'un job de déploiement (jamais commitée).
#
# Les validateurs stricts de @tax-benefit/openfisca-json-model rejettent ces clés
# (« Unexpected entry ») : sans ce retrait, l'explorateur des paramètres et la conversion DBnomics
# échouent. openfisca-json-model les admet depuis 5.2.0 : le script ne sert plus qu'au job
# deploy_parameters, tant que le verrou de l'explorateur installe une version antérieure ;
# à retirer quand l'explorateur sera passé à 5.2.0.
#
# Requiert yq (mikefarah, v4), préinstallé sur les exécuteurs ubuntu de GitHub.
set -euo pipefail

cd "$(dirname "$0")/.."
expression='del(.. | select(tag == "!!map") | (.label_ar, .short_label_ar, .description_ar))'

count=0
while IFS= read -r file; do
  yq -i "$expression" "$file"
  count=$((count + 1))
done < <(grep -rlE '^\s*(label_ar|short_label_ar|description_ar):' openfisca_tunisia/units.yaml openfisca_tunisia/parameters)

remaining=$(grep -rlE '^\s*(label_ar|short_label_ar|description_ar):' openfisca_tunisia/units.yaml openfisca_tunisia/parameters | wc -l || true)
echo "Libellés arabes retirés de ${count} fichiers ; fichiers restants : ${remaining}."
test "$remaining" -eq 0
