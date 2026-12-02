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

    if not criar_banco():
        print("Algum problema aconteceu ao criar o banco")
        raise SystemExit

    while True:
        exibir_menu()
        opcao = input("Opção: ").strip()

        match opcao:
            case "1":
                pass

            case "2":
                pass

            case "3":
                pass

            case "4":
                pass

            case "5":
                pass

            case "0":
                print("Encerrando o sistema..")
                break

            case _:
                print("[ERRO] OPÇÃO INVALIDA! Escolha entre 0 e 5." )

        input('Pressione ENTER para continuar...')
if __name__ == "__main__":
    main()