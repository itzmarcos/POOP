import sqlite3

try:
    with sqlite3.connect("meubanco.db") as banco:
        banco.row_factory = sqlite3.Row
        cur = banco.cursor()
        cur.execute("SELECT * FROM amigos")

        # lista = cur.fetchall()
        # print(lista)

        for amigo in cur:
            print(f"{amigo['nome']} nasceu em {amigo['nascimento']}")
except sqlite3.Error as erro:
    print(f'Falha no banco: {erro}')
except Exception as erro:
    print(f'Algo deu errado {erro}')


