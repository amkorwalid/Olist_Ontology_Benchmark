.PHONY: env build up down reset ps logs etl benchmark app psql pgadmin auto-ontology

env:            ## create .env from the template if missing
	@test -f .env || cp .env.example .env

build:          ## build all images
	docker compose build

on:
	docker compose up -d postgres fuseki pgadmin app

up:             ## start the databases
	docker compose up -d postgres fuseki

down:           ## stop everything, keep data
	docker compose down

reset:          ## stop everything and DELETE all volumes
	docker compose down -v

ps:
	docker compose ps

logs:
	docker compose logs -f

etl:            ## download, load PostgreSQL, build and load the graph
	docker compose run --rm etl

benchmark:      ## run conditions A and B (needs LLM_PROVIDER, LLM_MODEL and a key)
	docker compose run --rm benchmark

app:            ## start the Streamlit demo
	docker compose up -d app

auto-ontology:  ## start NVIDIA Auto Ontology (requires vendor/auto-ontology)
	docker compose --profile condition-c up -d auto-ontology

pgadmin:        ## Postgres web UI on http://localhost:5050
	docker compose up -d pgadmin

psql:
	docker compose exec postgres sh -c 'psql -U "$$POSTGRES_USER" -d "$$POSTGRES_DB"'
