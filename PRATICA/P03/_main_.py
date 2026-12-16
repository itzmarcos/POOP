from anotacao import *

def exibir():
    print('=' * 30)
    print('    SISTEMA DE REGISTRO')
    print('=' * 30)
    print('1 - Registrar')
    print('2 - Listar Pessoas')
    print('3 - Atualizar')
    print('4 - Deletar')
    print('0 - Exit')


def main():
    registra_total()

    if not criar_banco():
        print('ERROR, algo aconteceu ao criar o registro de dados!')
        raise SystemExit

if __name__ == "__main__":
    main()