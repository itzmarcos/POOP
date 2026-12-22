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

    listar_pessoas()

    val_nome = input('Nome: ').strip()
    if not val_nome:
        print('ERROR, o nome é obrigatorio...')
        return False
    
    if not all(palavra.isalpha() for palavra in val_nome.split()):
        print('ERROR, digite apenas letras no nome!')
        return False
    
    val_valor = input('Valor: ').strip().replace(',', '.')
    if not val_valor:
        print('ERROR, valor invalido!')
        return False

    if not val_valor.isdigit():
        print('ERROR, digite apenas números!')
        return False

    try:
        with sqlite3.connect(anotacao) as db:
            cur = db.cursor()
            cur.execute('INSERT INTO pessoas (nome, valor) VALUES (?, ?)', (val_nome, val_valor))
            print(f'Registro de {val_nome} realizado com SUCESSO')
            return True

    except sqlite3.Error as erro:
        print(f'FALHA AO REGISTRA DADOS {erro}')
        return False

def listar_pessoas():
    try:
        with sqlite3.connect(anotacao) as db:
            cur = db.cursor()
            cur.execute('SELECT cod, nome, valor FROM pessoas ORDER BY nome')
            primeiro = cur.fetchone()
            if not primeiro:
                print(f'ERROR, nao houve nenhum dado registrado até agora')
                return True
            
            print("=" * 45)
            print(f"{'COD':<6} {'NOME':<28} {'VALOR':>8}")
            print("=" * 45)

            vcod, vnome, vvalor = primeiro
            print(f"{vcod:<6} {vnome:<28} ${vvalor:>8}")

            for vcod, vnome, vvalor in cur:
                print(f"{vcod:<6} {vnome:<28} ${vvalor:>8}")

            print("=" * 45)
            
            return True
            
    except sqlite3.Error as erro:
        print(f'FALHA NA VISUALIZAÇÃO DE DADOS {erro}')
        return False

def atualizar():

    listar_pessoas()

    cod = input("codigo: ").strip()
    if not cod.isdigit():
        print("[ERROR] codigo invalido!")
        return False

    vcod = int(cod)

    try:
        with sqlite3.connect(anotacao) as db:
            cur = db.cursor()
            cur.execute('SELECT nome, valor FROM pessoas WHERE cod=?;', (vcod,))
            pessoa = cur.fetchone()

            if not pessoa:
                print(f"[ERROR] Pessoa com codigo {vcod} não encontrada nos registros")

            vnome, vvalor = pessoa
            print(f"[ALERTA] Pressione [ENTER] sem digita nada para manter o valor atual.")

            nnome = input(f'Nome [{vnome}]: ').strip()
            if not nnome:
                nnome = vnome

            nvalor = input(f'Valor [{vvalor}]: ').strip().replace(',', '.')
            if not nvalor:
                nvalor = vvalor

            else:
                try:
                    if not nvalor.isdigit():
                            print('ERROR, digite apenas números!')
                            return False

                except ValueError:
                    print('DIGITE UM NUMERO, VALOR INVALIDO')
                    return False

            cur.execute('UPDATE pessoas SET nome = ?, valor = ? WHERE cod = ?;', (nnome, vvalor, vcod))
            print(f"REGISTRO DE {nnome} ALTERADO COM SUCESSO!")
            return True

    except sqlite3.Error as erro:
        print(f'[ERROR] FALHA NO BANCO: {erro}')

    except sqlite3.Error as erro:
        print(f'[ERROR] falha no banco de dados {erro}')

def deletar():

    print('Deletar devedor')

    listar_pessoas()

    cod = input('Cod: ').strip()
    if not cod.isdigit():
        print('Codigo invalido!')
        return False

    vcod = int(cod)

    try:
        with sqlite3.connect(anotacao) as db:
            cur = db.cursor()
            cur.execute('SELECT nome, valor FROM pessoas WHERE cod = ?;', (vcod,))
            pessoa = cur.fetchone()

            if not pessoa:
                print(f'[ERROR] Pessoa do {vcod} não encontrada')
                return False

            vnome, vvalor = pessoa

            print(f"\n Encontrei o registro {vnome} com o {vvalor}$")

            conf = input('Deseja realmente deletar: [S/N]').upper()

            if conf != "S":
                print('[AVISO] Exclusão foi cancelada')
                return True

            cur.execute('DELETE FROM pessoas WHERE cod = ?;',(vcod,))
            print(f'[AVISO] Dados deletado de {vnome}')
            return True

    except sqlite3.Error as erro:
        print(f'[ERROR] FALHA AO DELETAR {erro}')

def Pesquisar():

    termo = input('Nome: ')
    if not termo:
        print(f'[ERROR] NOME NÃO ENCONTRADO!')

    try:
        with sqlite3.connect(anotacao) as db:
            cur = db.cursor()
            cur.execute('SELECT cod, nome, valor FROM pessoas WHERE nome LIKE ? ORDER BY nome;', (f"%{termo}%",))

        primeiro = cur.fetchone()
        if not primeiro:
            print(f"[AVISO] NENHUMA PESSOA FOI ENCONTRADA COM O '{termo}'.")
            return True

        print('-' * 45)
        print(f'{'COD':<6} {'NOME':<28} {'VALOR':>8}')
        print('-' * 45)

        vcod, vnome, vvalor = primeiro
        print(f"{vcod:<6} {vnome:<28} {vvalor:>8}")

        for vcod, vnome, vvalor in cur:
            print(f"{vcod:<6} {vnome:<28} {vvalor:>8}")

        print('=' * 45)

        if vvalor > 1000:
            print(f'\033[31mTU JA PERDEU ESSES {vvalor} E NEM SABE \033[0m')

        elif vvalor > 500:
            print(f'\033[33mTA DEVENDO {vvalor} REAIS, É MELHOR COBRAR\033[0m')
        
        else:
            print(f'\033[32mTA DEVENDO APENAS {vvalor}, DA PRA RELAXAR\033[0m')
        print('=' * 45)

        print(f'\n' + '-' * 45)
        return True

    except sqlite3.Error as e:
        print(f'[ERROR] FALHA NOS DADOS {e}')
        return False