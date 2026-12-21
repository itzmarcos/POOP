import peewee

db = peewee.SqliteDatabase("cad.db")

class Pessoa(peewee.Model):
    nome = peewee.CharField(max_length=40, unique=True, null=False)
    bairro = peewee.CharField(max_length=10)

    class Meta:
        database = db
        table_name = "tab_pessoa"


db.connect()
db.create_tables([Pessoa])

#Inclusão
nova, status = Pessoa.get_or_create(nome='Andre', bairro='Botafogo')
if status:
    print('Cadastro feito com sucesso')
else:
    print('Erro ao cadastrar!')

#alterar
try:
    pess = Pessoa.get_by_id(3)
    pess.nome = 'Barbara'
    pess.save()
except Pessoa.DoesNotExist:
    print('Pessoa não encontrada!')

#listagem
galera = Pessoa.select().order_by(Pessoa.nome)
if galera.exists():
    for p in galera:
        print(f'{p.nome} mora em {p.bairro}')
else:
    print('Pessoa não foi encontrada!')

db.close()