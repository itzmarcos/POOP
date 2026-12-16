import sqlite3

anotacao = "registro_db"

def criar_banco():
    try:
        with sqlite3.connect(anotacao) as db:
            cur = db.cursor()
            cur.execute("CREATE TABLE IF NOT EXISTIS pessoas (cod INTEGER PRIMARY KEY AUTOINCREMENT, nome TEXT NOT NULL, valor REAL NOT NULL)")
            return True

    except sqlite3.Error as erro:
        print(f'FALHA NA CRIAÇÃO DO DADOS {erro}')
        return False


def registra_total():
    cad_pessoa = [
        ('1', 'Rodrigo', '200'),
        ('2', 'Bruna', '1000')
    ]

    try:
        with sqlite3.connect(anotacao) as db:
            cur = db.cursor()
            cur.execute('INSERT INTO pessoas (cod, nome, valor) VALUES (?, ?, ?)', cad_pessoa)

    except sqlite3.Error as erro:
        print(f'FALHA NO REGISTRO TOTAL {erro}')