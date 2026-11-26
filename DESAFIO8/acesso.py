import sqlite3

banco = sqlite3.connect("meubanco.db")
cur = banco.cursor()
cur.execute("SELECT * FROM amigos")

lista = cur.fetchall()

print(lista)

cur.close()
banco.close()