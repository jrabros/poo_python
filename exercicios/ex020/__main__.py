import peewee

db = peewee.SqliteDatabase("cad.db")

class Pessoa(peewee.Model):
    nome = peewee.CharField(max_length = 40, unique = True, null = False)
    bairro = peewee.CharField(max_length = 10)

    class Meta:
        database = db
        table_name = "tab_pessoa"

try:
    with db.connection_context():
        db.create_tables([Pessoa])
except Exception as e:
    print(f"Algo deu errado: {e}")

# Inclusão de pessoas
try:
    with db.connection_context():
        nova, status = Pessoa.get_or_create(nome="Pedro", bairro="Botafogo")
        if status:
            print("Nova pessoa cadastrada com sucesso")
        else:
            print("Não foi possível cadastrar")
except Exception as e:
    print(f"Algo deu errado: {e}")


# Alteração de dados
try:
    with db.connection_context():
        pess = Pessoa.get_by_id(1)
        pess.nome = "Karla"
        pess.save()
        print("Alteração realizada com sucesso!")
except Pessoa.DoesNotExist:
    print("A pessoa não foi encontrada")

# Listagem de pessoas
galera = Pessoa.select().order_by(Pessoa.nome)

# Exclusão de pessoas
try:
    with db.connection_context():
        pess = Pessoa.get_by_id(4)
        pess.delete_instance()
        print("Registro apagado com sucesso!")
except Pessoa.DoesNotExist:
    print("A pessoa não foi encontrada")

# print(galera.sql())
try:
    with db.connection_context():
        if galera.exists():
            for p in galera:
                print(f"{p.nome} mora em {p.bairro}")
        else:
            print('Pessoa não foi encontrada')
except Exception as e:
    print(f"Algo deu errado: {e}")