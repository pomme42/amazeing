run: install
	python3 src/main.py

install:
	uv sync

debug:
	python3 -m pdb src/main.py

clean:
	find ./src -depth -name "__pycache__" -exec rm -r "{}" \;
	find ./src -depth -name ".mypy_cache" -exec rm -r "{}" \;

lint:
	flake8 ./src
	mypy ./src --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs

lint-strict:
	flake8 ./src
	mypy ./src --strict
