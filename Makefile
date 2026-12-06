PORT ?= 8000

setup: install

install:
	uv sync

build: install

dev:
	uv run fastapi dev --port $(PORT)

start:
	uv run fastapi run --port $(PORT) --workers 4

render-start:
	uv run fastapi run --port $(PORT)

lint:
	uv run ruff check .

test:
	uv run pytest -vv
