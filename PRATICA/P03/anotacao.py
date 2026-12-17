import sqlite3

anotacao = "registro.db"

def criar_banco():
    try:
        with sqlite3.connect(anotacao) as db:
            cur = db.cursor()
            cur.execute("CREATE TABLE IF NOT EXISTS pessoas (cod INTEGER PRIMARY KEY AUTOINCREMENT, nome TEXT NOT NULL, valor REAL NOT NULL)")
            return True

    except sqlite3.Error as erro:
        print(f'FALHA NA CRIAÇÃO DO DADOS {erro}')
        return False


def registra_total():
    cad_pessoa = [
        ('1', 'Rodrigo', '450'),
        ('2', 'Bruna', '900'),
        ('3', 'Jessica', '1500'),
    ]

    try:
        with sqlite3.connect(anotacao) as db:
            cur = db.cursor()
            cur.execute('INSERT INTO pessoas (cod, nome, valor) VALUES (?, ?, ?)', cad_pessoa)

    except sqlite3.Error as erro:
        print(f'FALHA NO REGISTRO TOTAL {erro}')



def registrar():

    val_nome = input('Nome: ').strip()
    if not val_nome:
        print('ERROR, o nome é obrigatorio...')
        return False
    
    val_valor = input('Valor: ').strip().replace(',', '.')
    if not val_valor:
        print('ERROR, valor invalido!')

    try:
        with sqlite3.connect(anotacao) as db:
            cur = db.cursor()
            cur.execute('INSERT INTO pessoas (cod, nome, valor) VALUES (?, ?, ?)', (val_nome, val_valor))
            print(f'Registro de {val_nome} realizado com SUCESSO')

    except sqlite3.Error as erro:
        print(f'FALHA AO REGISTRA DADOS {erro}')

def listar_pessoas():
    pass

def atualizar():
    pass

def deletar():
    pass