from anotacao import *

def exibir():
    print('=' * 30)
    print('    SISTEMA DE REGISTRO')
    print('=' * 30)
    print('1 - Registrar')
    print('2 - Listar Pessoas')
    print('3 - Atualizar')
    print('4 - Deletar')
    print('5 - Pesquisar')
    print('0 - Exit')


def main():
    #registra_total()

    if not criar_banco():
        print('ERROR, algo aconteceu ao criar o registro de dados!')
        raise SystemExit

    while True:
        exibir()
        opcao = input('Opção: ').strip()

        match opcao:
            case '1':
                if not registrar():
                    print(f'FALHA AO TENTA REGISTRAR')
            case '2':
                if not listar_pessoas():
                    print(f"FALHA NA VISUALIZAÇÃO DE DADOS")
            case '3':
                if not atualizar():
                    print('FALHA AO ATUALIZAR OS DADOS')
            case '4':
                if not deletar():
                    print('FALHA AO DELETAR OS DADOS')
            case '5':
                if not Pesquisar():
                    print('FALHA AO PESQUISAR DADOS')
            case '0':
                print('SISTEMA FINALIZADO!')
                break
        input('Pressione ENTER para continuar...')
if __name__ == "__main__":
    main()