.PHONY: ruff check run

all: ruff

ruff:
	uv run --dev ruff format
	uv run --dev ruff check --fix --unsafe-fixes

check:
	uv run --dev ty check .

run:
	uv run teewy