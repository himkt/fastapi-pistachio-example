# fastapi-pistachio-example

FastAPI application without alembic (separated DB migration and batch system).

- [pistachio](https://github.com/winebarrel/pistachio)
- [sqlmodel-export](https://github.com/himkt/sqlmodel-export)
- [fastapi-oneshot](https://github.com/himkt/fastapi-oneshot)

## Setup

Install uv, pistachio, and dependencies.

```sh
mise up
uv sync
```

Start PostgreSQL database.

```
docker compose up
```

## Demonstration 1: DB migration

It runs `sqlmodel-export` to generate .sql and `pista apply` to apply that on the database.

```
mise db-upgrade
```

## Demonstration 2: batch job

It runs `fastapi-oneshot` to run a single script to add a record on the database.

```sh
mise oneshot -- batches/oneshot/add_item.py -- --name sample
```
