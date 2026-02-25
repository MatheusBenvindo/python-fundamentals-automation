"""
Cinema Ingressos — Sistema de Bilheteria
Recebe nome e idade do usuário, exibe programação e valida
se o usuário tem idade mínima para o filme escolhido.
Emite ingresso com data/hora da compra via datetime.
Bibliotecas: os, datetime (nativas)
"""

import os
import datetime

# Captura data e hora no momento em que o programa inicia
data = datetime.date.today().strftime("%d/%m/%Y")
hora = datetime.datetime.now().strftime("%H:%M:%S")

# Programação da semana
FILMES = {
    "1": {"nome": "A Roda Quadrada",          "classificacao": 0},
    "2": {"nome": "A Volta Dos Que Não Foram", "classificacao": 12},
    "3": {"nome": "Poeira Em Alto Mar",         "classificacao": 14},
    "4": {"nome": "As Tranças Do Rei Careca",   "classificacao": 16},
    "5": {"nome": "A Vingança Do Peixe Frito",  "classificacao": 18},
}

try:
    # Coleta dados do espectador
    nome = input("Informe o seu nome: ").strip().title()
    idade = int(input("Informe sua idade: ").strip())

    # Loop de seleção de sala
    while True:
        os.system("cls" if os.name == "nt" else "clear")
        print(f"{'=' * 20} CINE COBRA {'=' * 20}")
        for sala, dados in FILMES.items():
            classif = "Livre" if dados["classificacao"] == 0 else f"{dados['classificacao']} anos"
            print(f"  Sala {sala} - {dados['nome']} — {classif}")
        print("=" * 52)

        sala = input("\nInforme a sala desejada (1–5): ").strip()

        if sala not in FILMES:
            print("Sala inexistente. Favor escolher outra sala.")
            input("Pressione Enter para continuar...")
            continue

        filme = FILMES[sala]["nome"]
        idade_minima = FILMES[sala]["classificacao"]

        if idade >= idade_minima:
            # Emite o ingresso formatado
            os.system("cls" if os.name == "nt" else "clear")
            print(f"\n{'=' * 20} INGRESSO CINE COBRA {'=' * 20}")
            print(f"  Filme   : {filme}")
            classif_txt = "Livre" if idade_minima == 0 else f"{idade_minima} anos"
            print(f"  Classe  : {classif_txt}")
            print(f"  Titular : {nome}")
            print(f"  Comprado: {data} às {hora}")
            print(f"{'=' * 62}")
            print("  🎬 Tenha um ótimo filme!")
            break
        else:
            print(f"\n{nome} não tem idade suficiente para assistir '{filme}'.")
            print("Favor escolher outro filme.")
            input("Pressione Enter para continuar...")

except ValueError:
    print("Entrada inválida. Verifique os dados informados.")
except Exception as e:
    print(f"Não foi possível comprar o ingresso: {e}")
