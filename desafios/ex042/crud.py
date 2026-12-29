from datetime import date
from models import *

def inicializar_banco() -> None:
    with db:
        db.create_tables([Aluno])

def listar_todos() -> list[Aluno]:
    try:
        with db:
            return list(Aluno.select())
    except Exception as e:
        print(f"Falha ao listar: {e}")