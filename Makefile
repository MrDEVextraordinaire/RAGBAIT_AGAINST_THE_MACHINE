all:run

install:
	uv sync

run:
	uv run python3 -m src

debug:
	uv run python3 -m pdb -m src

clean:
	rm -rf __pycache__ src/__pycache__ .mypy_cache

lint:
	flake8 .
	mypy .--warn-return-any--warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs--check-untyped-defs
