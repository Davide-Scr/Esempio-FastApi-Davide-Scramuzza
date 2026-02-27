from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from tinydb import TinyDB, Query

app = FastAPI()

# persistent storage using TinyDB (stored in db.json)
db = TinyDB("db.json")

class NomePostRequest(BaseModel):
    nome: str

# helper to convert TinyDB entries to plain list
def _get_all_nomi():
    return [item["nome"] for item in db.all()]


@app.post("/nome")
def post_nome(nomeReq: NomePostRequest):
    # insert new name into TinyDB
    db.insert({"nome": nomeReq.nome})
    return {"added": nomeReq.nome}


@app.get("/nome")
def get_nome():
    # return all stored names
    return _get_all_nomi()


@app.get("/")
def saluta():
    return {"message":"Ciao!"}


@app.delete("/nome/{nome}")
def delete_nome(nome: str):
    # check existence
    query = Query()
    if not db.search(query.nome == nome):
        raise HTTPException(status_code=404, detail="Nome non trovato")
    # remove all matching entries
    db.remove(query.nome == nome)
    return {"deleted": nome, "remaining": _get_all_nomi()}
