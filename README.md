# Esempio-FastApi-Davide-Scramuzza

Esempio in python di un server FastAPI con persistenza usando TinyDB.

## Requisiti

- Python 3.11+ (o compatibile)

## Installazione

```bash
python -m pip install fastapi uvicorn tinydb pydantic
```

## Avvio

```bash
uvicorn main:app --reload
```

Aggiunta di nuovi nomi via POST a `/nome`, lettura con GET e cancellazione con DELETE. La persistenza è gestita dal file `db.json`.
