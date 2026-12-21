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
    print('Registro atualizado com sucesso!')
except Pessoa.DoesNotExist:
    print('Pessoa não encontrada!')
#Exclusão
try:
    pess = Pessoa.get_by_id(3)
    pess.delete_instance
    print("Registro apagado!")
except Pessoa.DoesNotExist:
    print('A pessoa a ser deletada não foi encontrada')


#listagem
galera = Pessoa.select().order_by(Pessoa.nome)
if galera.exists():
    for p in galera:
        print(f'{p.nome} mora em {p.bairro}')
else:
    print('Pessoa não foi encontrada!')

db.close()