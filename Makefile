MAIN_SCRIPT=a_maze_ing.py

run: install
	python3 $(MAIN_SCRIPT)

install:
	uv sync

debug: install
	python3 -m pdb $(MAIN_SCRIPT)

clean:
	find ./src -depth -name "__pycache__" -exec rm -r "{}" \;
	find ./src -depth -name ".mypy_cache" -exec rm -r "{}" \;

lint: install
	flake8 . --exclude .venv
	mypy . --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs
