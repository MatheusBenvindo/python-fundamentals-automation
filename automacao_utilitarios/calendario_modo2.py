"""
Calendário Anual — Modo 2 (via módulo nativo)
Versão alternativa que chama diretamente o módulo calendar
do Python via subprocess, exibindo o calendário completo
do ano informado.
Bibliotecas: calendar, os, subprocess (nativas)
"""

import calendar
import os
import subprocess

os.system("cls" if os.name == "nt" else "clear")

try:
    # Entrada com .strip() para higienização
    ano = int(input("Digite o ano para exibir o calendário (a partir de 1900): ").strip())

    if ano < 1900:
        print("Ano inválido. Informe um ano a partir de 1900.")
    else:
        os.system("cls" if os.name == "nt" else "clear")
        # Chama o módulo calendar diretamente como script do Python
        subprocess.run(["python", "-m", "calendar", str(ano)])

except ValueError:
    print("Entrada inválida. Informe apenas números inteiros.")
except Exception as e:
    print(f"Erro ao exibir calendário: {e}")
