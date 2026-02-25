"""
Calculadora de Combustível — Etanol x Gasolina
Determina qual combustível é mais vantajoso financeiramente
com base na regra dos 70%: compensa etanol se custar até 70%
do valor da gasolina.
Bibliotecas: os (nativa)
"""

import os

# Limpa a tela no início do programa
os.system("cls" if os.name == "nt" else "clear")

# Loop principal: permite recalcular quantas vezes o usuário quiser
while True:
    try:
        # Entrada de dados com .strip() para remover espaços e replace para aceitar vírgula
        etanol = float(input("Informe o valor do etanol: R$ ").strip().replace(",", "."))
        gasolina = float(input("Informe o valor da gasolina: R$ ").strip().replace(",", "."))

        # Cálculo percentual: etanol em relação à gasolina
        calculo = (etanol / gasolina) * 100
        result = "gasolina" if calculo > 70 else "etanol"

        print(f"\nResultado: {calculo:.2f}% — Compensa abastecer com {result}.\n")

        # Pergunta se deseja recalcular
        opcao = input("Deseja refazer o cálculo? (s/n): ").strip().lower()
        match opcao:
            case "s":
                os.system("cls" if os.name == "nt" else "clear")
                continue
            case "n":
                print("Programa encerrado.")
                break
            case _:
                print("Opção inválida. Encerrando.")
                break

    except ValueError:
        print("Valor inválido. Informe apenas números.")
    except Exception as e:
        print(f"Não foi possível executar a operação: {e}")
