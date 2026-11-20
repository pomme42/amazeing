MAIN_SCRIPT=a_maze_ing.py
SRC=./src $(MAIN_SCRIPT)
ENTRYPOINT=src/main.py

run: install
	python3 $(ENTRYPOINT)

install:
	uv sync

debug:
	python3 -m pdb $(MAIN_SCRIPT)

clean:
	find ./src -depth -name "__pycache__" -exec rm -r "{}" \;
	find ./src -depth -name ".mypy_cache" -exec rm -r "{}" \;

lint:
	flake8 $(SRC)
	mypy $(SRC) --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs

lint-strict:
	flake8 $(SRC)
	mypy $(SRC) --strict
