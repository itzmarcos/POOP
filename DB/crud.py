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
        ("1", "Maria", "1.60"),
        ("2", "Joao", "1.80"),
        ("3", "Cleiton", "1.90"),
        ("4", "Mariane", "1.95"),
    ]

    try:
        with sqlite3.connect(nome_banco) as db:
            cur = db.cursor()
            cur.executemany("INSERT INTO pessoas (cod, nome, altura) VALUES (?, ?, ?)", cad_pessoas)

    except sqlite3.Error as erro:
        print(f"Falha ao fazer o cadastro em massa! {erro}")

def cadastrar():
    print(' --- NOVO CADASTRO DE PESSOA --- ')

    val_nome = input("Nome: ").strip()
    if not val_nome:
        print("ERROR, o nome é um campo obrigatorio")
        return False

    val_altura = input('Altura: ').strip().replace(",",".")
    if not val_altura:
        print("[ERROR] Idade é um campo obrigatorio")
        return False

    try:
        altura = float(val_altura)
        if altura <= 0.30 or altura > 3.0:
            print('[ERROR] Valor incoerente para altura!')
            return False

    except ValueError:
        print('[ERROR] A altura precisa ser um numero')
        return False

    try:
        with sqlite3.connect(nome_banco) as db:
            cur = db.cursor()
            cur.execute('INSERT INTO pessoas (nome, altura) VALUES (?, ?)', (val_nome, val_altura))
            print(f'Cadastro de {val_nome} realizado com sucesso')
            return True
    except sqlite3.Error as erro:
        print(f'[ERROR] Falha no cadastro do banco: {erro}')
        return False

def listar_pessoas():
    print('---- LISTAGEM COMPLETA DE PESSOAS CADASTRADAS -----')
    try:
        with sqlite3.connect(nome_banco) as db:
            cur = db.cursor()
            cur.execute('SELECT cod, nome, altura FROM pessoas ORDER BY nome;')
            primeiro = cur.fetchone()
            if not primeiro:
                print(f'[AVISO] NENHUMA PESSOA FOI CADASTRADA ATÉ AGORA')
                return True
            
            print(f"\n" + "=" * 45)
            print(f'{'COD':<6} {'NOME':<28} {'ALTURA':>8}')
            print(f'-' * 45)
            
            vcod, vnome, valtura = primeiro
            print(f'{vcod:<6} {vnome:<28} {valtura:>8}')
            
            for vcod, vnome, valtura in cur:
                print(f'{vcod:<6} {vnome:<28} {valtura:>8}m')

            print(f'\n' + "=" * 45)

            return True

    except sqlite3.Error as erro:
        print(f'[ERROR] FALHA AO ACESSAR O BANCO: {erro}')
        return False
            

def atualizar():
    print('--- ATUALIZAR DADOS CADASTRAIS ---')

    listar_pessoas()

    entrada_cod = input('Informe codigo: ').strip()
    if not entrada_cod.isdigit():
        print('[ERRO] Codigo invalido!')
        return False

    vcod = int(entrada_cod)

    try:
        with sqlite3.connect(nome_banco) as db:
            cur = db.cursor()
            cur.execute('SELECT nome, altura FROM pessoas WHERE cod=?;',(vcod,))
            pessoa = cur.fetchone()

            if not pessoa:
                print(f'[ERROR] Pessoa com codigo {vcod} não encontrada no banco de dados.')

            vnome, valtura = pessoa

            print(f'[ALERTA] Pressione [ENTER] sem digita nada para manter o valor atual.')

            nnome = input(f'Novo nome [{vnome}]: ').strip()
            if not nnome:
                nnome = vnome

            naltura = input(f'Nova altura [{valtura:.2f}m]: ').strip().replace(",", ".")
            if not naltura:
                naltura = vnome
            else:
                try:
                    nalturaf = float(naltura)
                    if nalturaf <= 0 or nalturaf > 3:
                        print('[ERROR] ALTURA INVALIDA')
                        return False
                except ValueError:
                    print(f'[ERROR] A altura deve ser um numero real.')
                    return False

            cur.execute('UPDATE pessoas SET nome = ?, altura = ? WHERE cod = ?;', (nnome, nalturaf, vcod))
            print(f'Cadastro de {nnome} alterado com SUCESSO!')
            return True
    except sqlite3.Error as erro:
        print(f'[ERROR] FALHA NO BANCO: {erro}')


    except sqlite3.Error as erro:
        print(f'[ERROR] Falha no banco {erro}')

def deletar():
    print('---- EXCLUSÃO DE DADOS ----')

    listar_pessoas()

    entrada_cod = input(f'Informe COD: ').strip()
    if not entrada_cod.isdigit():
        print('[ERROR] CODIGO INVALIDO')
        return False

    vcod = int(entrada_cod)

    try:
        with sqlite3.connect(nome_banco) as db:
            cur = db.cursor()
            cur.execute('SELECT nome, altura FROM pessoas WHERE cod = ?;', (vcod,))
            pessoa = cur.fetchone()

            if not pessoa:
                print(f'[ERROR] Pessoa com codigo {vcod} não encontrada.')
                return False

            vnome, valtura = pessoa

            print(f'\n Encontrei o registro {vnome} com {valtura:.2f}m de altura')

            conf = input('Deseja realmente deletar: [S/N] ').upper()

            if conf != "S":
                print('[AVISO] Exclusão foi cancelada')
                return True

            cur.execute('DELETE FROM pessoas WHERE cod = ?;', (vcod,))
            print(f'[AVISO] Acabei de deletar os dados de {vnome}')
            return True
        
    except sqlite3.Error as erro:
        print(f'[ERROR] FALHA AO DELETAR: {erro}')



def buscar():
    print('\n --- BUSCA DE PESSOA POR NOME --- ')

    termo = input('Nome (ou parte dele): ')
    if not termo:
        print('[AVISO] NENHUM TERMO FOI INFORMADO')
        return False
    
    try:
        with sqlite3.connect(nome_banco) as db:
            cur = db.cursor()
            cur.execute("SELECT cod, nome, altura FROM pessoas WHERE nome LIKE ? ORDER BY nome;", (f"%{termo}%",))

            primeiro = cur.fetchone()
            if not primeiro:
                print(f"[AVSO] Nenhuma pessoa fo encontrada com o '{termo}'.")
                return True

            print(f"\n" + "=" * 45)
            print(f'{'COD':<6} {'NOME':<28} {'ALTURA':>8}')
            print(f'-' * 45)

            vcod, vnome, valtura = primeiro
            print(f'{vcod:<6} {vnome:<28} {valtura:>8}')

            for vcod, vnome, valtura in cur:
                print(f'{vcod:<6} {vnome:<28} {valtura:>8}m')

            print(f'\n' + '=' * 45)
            return True
        
    except sqlite3.Error as erro:
        print(f'[ERROR] FALHA AO BUSCAR NO BANCO: {erro}')
        return False