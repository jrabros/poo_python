from datetime import date
from peewee import *

db = SqliteDatabase("escola.db",
                    detect_types=True,
                    timeout=10,
                    pragmas={
                                "foreign_keys": 1, #ligando suporte a chaves estrangeiras
                                "journal_mode": "wal", # Write-Ahead Logging
                                "synchronous": "normal", #tornar o banco menos corrompido
                                "cache_size": -1024 * 64,
                                "temp_store": "memory",
                             },
                    )

class BaseModel(Model):
    class Meta:
        #configurações Globais que vão funcionar em todas as tabelas do banco
        database = db
        legacy_table_names = False


class Aluno(BaseModel):

    #Atributos que virar campos no Banco
    nome = CharField(max_length=100, null=False, index=True)
    ano_nasc = IntegerField(null=False)
    cr = DecimalField(max_digits=3, decimal_places=1, auto_round=True, null=False, default=0.0)
    curso = CharField(max_length=50, null=False, index=True)

    @property
    def idade(self) -> int:
        return (date.today().year) - self.ano_nasc

    class Meta:
        # configurações exclusivas para tabela de Alunos
        table_name = "alunos"
        order_by = ("nome",)
        constraints = [
            Check("LENGTH(TRIM(nome)) >= 3"),
            Check(f"ano_nasc BETWEEN 1900 AND {date.today().year}"),
            Check("CR >= 0.0 AND cr <= 10.0"),
            Check("LENGTH(TRIM(curso)) >= 2"),
        ]