import sqlite3
from datetime import date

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
            txtnasc = amigo['nascimento']

            data = date.fromisoformat(str(txtnasc))
            

            print(f"{amigo['nome']} nasceu em {amigo['nascimento']}")
      
        if total == 0:
            print(f'Nenhum resultado encontrado')
        else:
            print(f'Total encontrado {total}')

        print(data)

except sqlite3.Error as erro:
    print(f'Falha no banco: {erro}')
except Exception as erro:
    print(f'Algo deu errado {erro}')



        



