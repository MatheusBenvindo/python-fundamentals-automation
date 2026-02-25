"""
CRUD de Usuários — Sistema de Cadastro Completo
Sistema completo de cadastro com dicionários: cadastrar,
listar, alterar, sortear e excluir usuários.
Demonstra manipulação de dicionários, listas, match/case e
integração com datetime para timestamps automáticos.
Bibliotecas: os, random, datetime (nativas)
"""

import os
import random
import datetime
from datetime import date

# Lista principal de usuários (dicionários)
usuarios = []

MENU = """
============ SISTEMA DE CADASTRO DE USUÁRIOS ============
  1 - Cadastrar novo usuário
  2 - Listar usuários
  3 - Alterar dados de um usuário
  4 - Sortear usuário
  5 - Excluir usuário
  6 - Sair do programa
========================================================="""


while True:
    os.system("cls" if os.name == "nt" else "clear")
    print(MENU)
    opcao = input("Informe a opção desejada: ").strip()
    os.system("cls" if os.name == "nt" else "clear")

    match opcao:

        # 1 — CADASTRO
        case "1":
            try:
                usuario = {}
                usuario["nome"]              = input("Nome: ").strip().title()
                usuario["data_nascimento"]   = input("Data de Nascimento (dd/mm/aaaa): ").strip()
                usuario["email"]             = input("E-mail: ").strip().lower()
                usuario["cpf"]               = input("CPF: ").strip()
                usuario["telefone"]          = input("Telefone: ").strip()
                usuario["genero"]            = input("Gênero: ").strip()
                # Timestamps automáticos
                usuario["data_cadastro"]     = date.today().strftime("%d/%m/%Y")
                usuario["hora_cadastro"]     = datetime.datetime.now().strftime("%H:%M:%S")

                usuarios.append(usuario)
                print(f"\nUsuário '{usuario['nome']}' cadastrado com sucesso.")
            except Exception as e:
                print(f"Não foi possível cadastrar o usuário: {e}")

        # 2 — LISTAGEM
        case "2":
            try:
                if not usuarios:
                    print("Nenhum usuário cadastrado.")
                else:
                    for i, u in enumerate(usuarios):
                        print(f"\nÍndice: {i}")
                        for chave, valor in u.items():
                            print(f"  {chave.replace('_', ' ').capitalize()}: {valor}")
                        print("-" * 40)
            except Exception as e:
                print(f"Não foi possível listar usuários: {e}")

        # 3 — ALTERAÇÃO
        case "3":
            try:
                if not usuarios:
                    print("Nenhum usuário cadastrado.")
                else:
                    i = int(input("Informe o índice a alterar: ").strip())
                    if 0 <= i < len(usuarios):
                        print(f"\n{'-'*20} Dados do usuário {'-'*20}")
                        for chave, valor in usuarios[i].items():
                            print(f"  {chave}: {valor}")
                        while True:
                            chave = input("\nChave a alterar (ou 'sair'): ").strip().lower()
                            if chave == "sair":
                                break
                            if chave in usuarios[i]:
                                usuarios[i][chave] = input(f"Novo valor para '{chave}': ").strip()
                                print("Alterado com sucesso.")
                            else:
                                print("Chave não encontrada.")
                    else:
                        print("Índice inválido.")
            except ValueError:
                print("Índice inválido.")
            except Exception as e:
                print(f"Não foi possível alterar: {e}")

        # 4 — SORTEIO
        case "4":
            try:
                if not usuarios:
                    print("Nenhum usuário cadastrado para sortear.")
                else:
                    sorteado = random.choice(usuarios)
                    print("Usuário sorteado:")
                    for chave, valor in sorteado.items():
                        print(f"  {chave.replace('_', ' ').capitalize()}: {valor}")
            except Exception as e:
                print(f"Não foi possível sortear: {e}")

        # 5 — EXCLUSÃO
        case "5":
            try:
                if not usuarios:
                    print("Nenhum usuário cadastrado.")
                else:
                    i = int(input("Informe o índice a excluir: ").strip())
                    if 0 <= i < len(usuarios):
                        for chave, valor in usuarios[i].items():
                            print(f"  {chave}: {valor}")
                        confirmar = input("\nConfirmar exclusão? (s/n): ").strip().lower()
                        if confirmar == "s":
                            del usuarios[i]
                            print("Usuário excluído com sucesso.")
                        else:
                            print("Exclusão cancelada.")
                    else:
                        print("Índice inválido.")
            except ValueError:
                print("Índice inválido.")
            except Exception as e:
                print(f"Não foi possível excluir: {e}")

        # 6 — SAIR
        case "6":
            print("Programa encerrado. Até logo!")
            break

        # INVÁLIDO
        case _:
            print("Opção inválida.")

    input("\nPressione Enter para continuar...")
