"""
Calculadora de IMC — Índice de Massa Corporal
Calcula o IMC do usuário com base em peso e altura,
e fornece um diagnóstico conforme tabela padronizada.
Bibliotecas: os (nativa)
"""

import os

# Loop: o usuário pode calcular quantas vezes quiser
while True:
    try:
        # Entradas com .strip() e .title() para higienização
        nome = input("Informe o seu nome: ").strip().title()
        peso = float(input("Informe o seu peso em kg: ").strip().replace(",", "."))
        altura = float(input("Informe a sua altura em metros: ").strip().replace(",", "."))

        # Fórmula do IMC: peso / altura²
        imc = peso / (altura ** 2)

        # Diagnóstico conforme tabela da OMS
        if imc < 18.5:
            diagnostico = "Abaixo do peso"
        elif 18.5 <= imc < 25:
            diagnostico = "Peso ideal"
        elif 25 <= imc < 30:
            diagnostico = "Acima do peso"
        elif 30 <= imc < 35:
            diagnostico = "Obeso"
        elif 35 <= imc < 40:
            diagnostico = "Obesidade nível 2"
        else:
            diagnostico = "Obesidade mórbida"

        print(f"\n{nome}, seu IMC é {imc:.2f}.")
        print(f"Diagnóstico: {diagnostico}\n")

        # Pergunta continuação com validação de entrada
        while True:
            opcao = input("Deseja calcular novamente? (s/n): ").strip().lower()
            if opcao in ("s", "n"):
                break
            print("Opção inválida. Digite s ou n.")

        if opcao == "n":
            break
        os.system("cls" if os.name == "nt" else "clear")

    except ValueError:
        print("Valor inválido. Verifique peso e altura informados.")
    except ZeroDivisionError:
        print("Altura não pode ser zero.")
    except Exception as e:
        print(f"Erro ao calcular: {e}")

print("Programa encerrado.")
