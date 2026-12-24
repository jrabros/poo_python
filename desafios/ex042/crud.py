from datetime import date
from models import *

def inicializar_banco() -> None:
    with db:
        db.create_tables([Aluno])