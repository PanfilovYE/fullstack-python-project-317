PORT ?= 8000

setup: install build-css

install:
	uv sync
	npm ci

build: install build-css

build-css:
	npm run build:css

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
