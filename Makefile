install:
	uv sync
run:
	uv run python3 -m src
debug:
	uv run python3 -m pdb src/__main__.py
clean:
	find . -type d -name __pycache__ -exec rm -rf {} +
	find . -type d -name .mypy_cache -exec rm -rf {} +
lint:
	flake8 .
	mypy . --warn-return-any \
	--warn-unused-ignores \
	--ignore-missing-imports \
	--disallow-untyped-defs \
	--check-untyped-defs
lint-strict:
	flake8 .
	mypy . --strict