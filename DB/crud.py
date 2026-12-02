import sqlite3

nome_banco = "cadastro.db"

def criar_banco():
    try:
        with sqlite3.connect(nome_banco) as db:
            cur = db.cursor()
            cur.execute("CREATE TABLE IF NOT EXISTS pessoas (cod INTEGER PRIMARY KEY AUTOINCREMENT, nome TEXT NOT NULL, altura REAL NOT NULL);")
            return True
        
    except sqlite3.Error as erro:
        print(f"Falha na criação do banco: {erro}")
        return False

def cadastrar():
    pass

def listar_pessoas():
    pass

def atualizar():
    pass

def deletar():
    pass

def buscar():
    pass