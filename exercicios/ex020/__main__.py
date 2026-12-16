import peewee

db = peewee.SqliteDatabase("cad.db")

class Pessoa(peewee.Model):
    nome = peewee.CharField(max_length = 40, unique = True, null = False)
    bairro = peewee.CharField(max_length = 10)

    class Meta:
        database = db
        table_name = "tab_pessoa"

db.connect()
db.create_tables([Pessoa])

# Listagem de pessoas
galera = Pessoa.select().order_by(Pessoa.nome)

# print(galera.sql())
if galera.exists():
    for p in galera:
        print(f"{p.nome} mora em {p.bairro}")
else:
    print('Pessoa não foi encontrada')

db.close()