"""
Calendário Anual
Exibe o calendário completo de um ano informado pelo usuário.
Aceita qualquer ano a partir de 1900.
Bibliotecas: calendar, os (nativas)
"""

import os
import calendar

os.system("cls" if os.name == "nt" else "clear")

try:
    # Entrada com .strip() para higienização
    ano = int(input("Digite o ano para exibir o calendário (a partir de 1900): ").strip())

    if ano < 1900:
        print("Ano inválido. Informe um ano a partir de 1900.")
    else:
        os.system("cls" if os.name == "nt" else "clear")
        print(f"Calendário do ano {ano}\n")
        print("=" * 60)

        # Exibe mês a mês com TextCalendar
        cal = calendar.TextCalendar()
        for mes in range(1, 13):
            print(cal.formatmonth(ano, mes))

except ValueError:
    print("Entrada inválida. Informe apenas números inteiros.")
except Exception as e:
    print(f"Erro ao exibir calendário: {e}")
