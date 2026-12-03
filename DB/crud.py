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
def cadastro_em_massa():
    cad_pessoas = [
        ("1", "Maria", "20")
        ("2", "Joao", "32")
        ("3", "Cleiton", "15")
        ("4", "Mariane", "21")
    ]

    try:
        with sqlite3.connect(nome_banco) as db:
            cur = db.cursor()
            cur.executemany("INSERT INTO pessoas (cod, nome, idade) VALUES (?, ?, ?)", cad_pessoas)

    except sqlite3.Error as erro:
        print("Falha ao fazer o cadastro em massa!")

def cadastrar():
    print(' --- NOVO CADASTRO DE PESSOA --- ')

    val_nome = input("Nome: ").strip()
    if not val_nome:
        print("ERROR, o nome é um campo obrigatorio")
        return False

    val_idade = input('Idade: ').strip()
    if not val_idade:
        print("[ERROR] Idade é um campo obrigatorio")
        return False

    try:
        val_idade = val_idade.replace(',', '.')

        val_idade = float(val_idade)

        print(f'Número válido: {val_idade}')

    except ValueError:
        print('Erro: você deve digitar um número!')

    try:
        with sqlite3.connect(nome_banco) as db:
            cur = db.cursor()
            cur.execute()

def listar_pessoas():
    pass

def atualizar():
    pass

def deletar():
    pass

def buscar():
    pass