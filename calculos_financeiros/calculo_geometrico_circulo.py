"""
Calculadora Geométrica de Círculo
Calcula área e comprimento (circunferência) de um círculo
com base no raio informado pelo usuário.
Bibliotecas: math, os (nativas)
"""

import os
import math

# Loop: permite calcular múltiplos círculos
while True:
    os.system("cls" if os.name == "nt" else "clear")
    print("Calculadora Geométrica de Círculo")
    print("1 - Calcular área de um círculo")
    print("2 - Calcular comprimento de uma circunferência")
    print("3 - Sair do programa\n")

    try:
        # Leitura da opção com .strip() para higienização da entrada
        escolha = input("Escolha uma opção: ").strip()

        if escolha == "1":
            raio = float(input("Digite o raio do círculo: ").strip().replace(",", "."))
            # Fórmula: π × r²
            area = math.pi * math.pow(raio, 2)
            print(f"Área do círculo: {area:.2f}")
            input("Pressione Enter para continuar...")

        elif escolha == "2":
            raio = float(input("Digite o raio da circunferência: ").strip().replace(",", "."))
            # Fórmula: 2 × π × r
            circunferencia = 2 * math.pi * raio
            print(f"Comprimento da circunferência: {circunferencia:.2f}")
            input("Pressione Enter para continuar...")

        elif escolha == "3":
            print("Saindo do programa.")
            break

        else:
            print("Opção inválida.")
            input("Pressione Enter para continuar...")

    except ValueError:
        print("Valor inválido. Informe apenas números.")
        input("Pressione Enter para continuar...")
    except Exception as e:
        print(f"Erro inesperado: {e}")
        input("Pressione Enter para continuar...")
