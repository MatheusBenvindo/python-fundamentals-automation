"""
Circunferência com Funções Lambda
Demonstra o uso de funções lambda (funções anônimas) para
calcular área e comprimento de uma circunferência.
Bibliotecas: math, os (nativas)
"""

import math
import os

# Funções lambda: expressões compactas para cálculos matemáticos
area_circunferencia = lambda r: math.pi * r ** 2
comprimento_circunferencia = lambda r: 2 * math.pi * r
limpar = lambda: os.system("cls" if os.name == "nt" else "clear")

if __name__ == "__main__":
    try:
        # Entrada com .strip() e replace para aceitar vírgula decimal
        r = float(input("Informe o valor do raio: ").strip().replace(",", "."))

        # Aplica as lambdas ao raio informado
        a = area_circunferencia(r)
        comp = comprimento_circunferencia(r)

        limpar()
        print(f"Raio informado: {r}")
        print(f"Área da circunferência: {a:.4f}")
        print(f"Comprimento da circunferência: {comp:.4f}")

    except ValueError:
        print("Valor inválido. Informe apenas números.")
    except Exception as e:
        print(f"Não foi possível exibir os resultados: {e}")
