PYTHON ?= python3
CONFIG ?= config.txt

.PHONY: install run debug clean lint lint-strict package

install:
	$(PYTHON) -m pip install build "setuptools>=77.0.3" wheel flake8 mypy

run:
	$(PYTHON) a_maze_ing.py "$(CONFIG)"

debug:
	$(PYTHON) -m pdb a_maze_ing.py "$(CONFIG)"

clean:
	rm -rf build dist mazegen.egg-info .mypy_cache .pytest_cache
	rm -rf __pycache__ mazegen/__pycache__

lint:
	$(PYTHON) -m flake8 .
	$(PYTHON) -m mypy . --warn-return-any --warn-unused-ignores \
		--ignore-missing-imports --disallow-untyped-defs --check-untyped-defs

lint-strict:
	$(PYTHON) -m flake8 .
	$(PYTHON) -m mypy . --strict

package:
	$(PYTHON) -m build --wheel --no-isolation --outdir .
	rm -rf build mazegen.egg-info
