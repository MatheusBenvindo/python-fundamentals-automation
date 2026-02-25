"""
Gerenciador de Listas de Nomes
CRUD completo em memória: cadastrar, listar, pesquisar,
alterar e excluir nomes de uma lista.
Demonstra match/case, try/except e manipulação de listas.
Bibliotecas: os (nativa)
"""

import os

# Lista vazia para armazenar os nomes durante a sessão
lista = []

MENU = """
============== GERENCIADOR DE LISTAS ==============
  1 - Cadastrar novo nome
  2 - Listar todos os nomes
  3 - Pesquisar nome
  4 - Alterar nome
  5 - Excluir nome
  6 - Sair do programa
==================================================="""

while True:
    os.system("cls" if os.name == "nt" else "clear")
    print(f"Nomes cadastrados: {lista}")
    print(MENU)

    try:
        operador = int(input("Digite o que deseja fazer: ").strip())
    except ValueError:
        print("Digite um número válido.")
        input("Pressione Enter para continuar...")
        continue

    match operador:

        # 1 — CADASTRO
        case 1:
            try:
                novo_item = input("Informe o nome a cadastrar: ").strip().title()
                if novo_item:
                    lista.append(novo_item)
                    print(f"'{novo_item}' inserido com sucesso.")
                else:
                    print("Nome não pode ser vazio.")
            except Exception as e:
                print(f"Não foi possível cadastrar: {e}")
            input("Pressione Enter para continuar...")

        # 2 — LISTAGEM
        case 2:
            if lista:
                print("\nNomes cadastrados:")
                for i, nome in enumerate(lista):
                    print(f"  [{i}] {nome}")
            else:
                print("A lista está vazia.")
            input("Pressione Enter para continuar...")

        # 3 — PESQUISA
        case 3:
            try:
                busca = input("Informe o nome a pesquisar: ").strip().title()
                if busca in lista:
                    print(f"'{busca}' encontrado na posição {lista.index(busca)}.")
                else:
                    print(f"'{busca}' não encontrado na lista.")
            except Exception as e:
                print(f"Erro na pesquisa: {e}")
            input("Pressione Enter para continuar...")

        # 4 — ALTERAÇÃO
        case 4:
            try:
                if not lista:
                    print("A lista está vazia.")
                else:
                    for i, nome in enumerate(lista):
                        print(f"  [{i}] {nome}")
                    posicao = int(input("Informe a posição a alterar: ").strip())
                    if 0 <= posicao < len(lista):
                        novo_nome = input("Informe o novo nome: ").strip().title()
                        if novo_nome:
                            lista[posicao] = novo_nome
                            print(f"Nome alterado com sucesso para '{novo_nome}'.")
                        else:
                            print("Nome não pode ser vazio.")
                    else:
                        print("Posição inválida.")
            except ValueError:
                print("Posição inválida.")
            except Exception as e:
                print(f"Erro ao alterar: {e}")
            input("Pressione Enter para continuar...")

        # 5 — EXCLUSÃO
        case 5:
            try:
                if not lista:
                    print("A lista está vazia.")
                else:
                    for i, nome in enumerate(lista):
                        print(f"  [{i}] {nome}")
                    posicao = int(input("Informe a posição a excluir: ").strip())
                    if 0 <= posicao < len(lista):
                        removido = lista.pop(posicao)
                        print(f"'{removido}' excluído com sucesso.")
                    else:
                        print("Posição inválida.")
            except ValueError:
                print("Posição inválida.")
            except Exception as e:
                print(f"Erro ao excluir: {e}")
            input("Pressione Enter para continuar...")

        # 6 — SAIR
        case 6:
            print("Encerrando o programa. Até logo!")
            break

        # OPÇÃO INVÁLIDA
        case _:
            print("Opção inválida. Tente novamente.")
            input("Pressione Enter para continuar...")
