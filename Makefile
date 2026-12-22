# Use uv for all Python/package commands. Override with: make UV=python to use system Python.
UV = uv run

all: test

uninstall:
	uv pip uninstall openfisca-tunisia -y 2>/dev/null || true

clean:
	rm -rf build dist
	find . -name '*.pyc' -exec rm \{\} \;

deps:
	uv pip install build twine

install:
	@# Install OpenFisca-Tunisia for development (editable).
	uv sync --extra dev

build: clean deps
	@# Build and install the package from wheel to test the distributed version.
	uv build
	uv pip uninstall openfisca-tunisia -y 2>/dev/null || true
	find dist -name "*.whl" -exec uv pip install {}[dev] \;

check-syntax-errors:
	$(UV) python -m compileall -q .

format-style:
	$(UV) ruff format .
	$(UV) ruff check --fix .

check-style:
	$(UV) ruff check .

check-path-length:
	$(UV) python openfisca_tunisia/scripts/check_path_length.py

check-yaml:
	@# `uv run` fournit yamllint au script, qui appelle le binaire par son nom.
	$(UV) .github/lint-changed-yaml-tests.sh

check-all-yaml:
	$(UV) yamllint openfisca_tunisia/parameters
	$(UV) yamllint tests

test: clean check-syntax-errors check-style check-yaml
	@echo "> Yaml tests..."
	$(UV) openfisca test --country-package openfisca_tunisia tests

# Audit des sources des paramètres : commande `ppg-source-audit` du socle socio-fiscal, lancée à la
# demande sans en faire une dépendance du paquet. Réglages et résolveur JORT : `socle.toml`,
# `scripts/audit_sources_jort.py`. Sans corpus JORT : `make source-audit AUDIT_OPTIONS=--no-resolve`.
SOCLE ?= $(HOME)/projets/socle-socio-fiscal
AUDIT_OPTIONS ?=
source-audit:
	uv run --with-editable $(SOCLE) ppg-source-audit --parameters openfisca_tunisia/parameters \
		--load --markdown reports/source_audit.md --csv /tmp/openfisca-tunisia-source-audit.csv $(AUDIT_OPTIONS)

# Le système des pensions exige l'extra [pension] (numba) : `uv sync --extra pension`.
test-pension:
	@echo "> Tests du système des pensions..."
	$(UV) openfisca test --country-package openfisca_tunisia_pension tests_pension
