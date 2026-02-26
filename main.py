from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
app = FastAPI()


class NomePostRequest(BaseModel):
    nome: str


nomi = []


@app.post("/nome")
def post_nome(nomeReq: NomePostRequest):
    nomi.append(nomeReq.nome)


@app.get("/nome")
def get_nome():
    return nomi


@app.get("/")
def saluta():
    return {"message":"Ciao!"}


@app.delete("/nome/{nome}")
def delete_nome(nome: str):
    if nome not in nomi:
        raise HTTPException(status_code=404, detail="Nome non trovato")
    while nome in nomi:
        nomi.remove(nome)
    return {"deleted": nome, "remaining": nomi}
