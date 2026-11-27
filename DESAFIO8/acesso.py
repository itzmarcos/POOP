import sqlite3

busca = input("Nome: ").strip()

try:
    with sqlite3.connect("meubanco.db") as banco:
        banco.row_factory = sqlite3.Row
        cur = banco.cursor()
        cur.execute("SELECT * FROM amigos WHERE nome LIKE ?", (f"%{busca}%",))
        # lista = cur.fetchall()
        # print(lista)
        total = 0
        for total, amigo in enumerate(cur, start=1):
            print(f"{amigo['nome']} nasceu em {amigo['nascimento']}")

        print(f'Total encontrado {total}')  
except sqlite3.Error as erro:
    print(f'Falha no banco: {erro}')
except Exception as erro:
    print(f'Algo deu errado {erro}')


