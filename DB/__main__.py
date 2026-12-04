from crud import *

def exibir_menu():
    print("\n" + "=" * 30)
    print("    SISTEMA DE CADASTRO")
    print("\n" + "=" * 30)
    print("1 - Cadastrar pessoas")
    print("2 - Listar pessoas")
    print("3 - Atualizar pessoa")
    print("4 - Excluir pessoa")
    print("5 - Busca por nome")
    print("0 - Sair")
    print("\n" + "=" * 30)
def main():

    #cadastro_em_massa()

    if not criar_banco():
        print("Algum problema aconteceu ao criar o banco")
        raise SystemExit

    while True:
        exibir_menu()
        opcao = input("Opção: ").strip()

        match opcao:
            case "1":
                if not cadastrar():
                    print('\n [ERROR] Não foi possivel cadastrar')

            case "2":
                if not listar_pessoas():
                    print('\n[ERROR] Não foi possivel mostrar a listagem')

            case "3":
                if not atualizar():
                    print("\n[ERROR] Não foi possivel atualizar o cadastro")

            case "4":
                if not deletar():
                    print("\n[ERROR] Não foi possivel deletar a pessoa")

            case "5":
                if not buscar():
                    print("\n[ERROR] Não foi possivel buscar os dados")

            case "0":
                print("Encerrando o sistema..")
                break

            case _:
                print("[ERRO] OPÇÃO INVALIDA! Escolha entre 0 e 5." )

        input('Pressione ENTER para continuar...')
if __name__ == "__main__":
    main()