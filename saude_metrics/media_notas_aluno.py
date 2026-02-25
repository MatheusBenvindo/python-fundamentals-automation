"""
Média de Notas e Situação do Aluno
Recebe múltiplas notas de um aluno (0–10) e calcula a média.
Informa se o aluno foi aprovado, ficou em recuperação ou reprovado.
Aprovado: média >= 7 | Recuperação: 5 <= média < 7 | Reprovado: < 5
Bibliotecas: os (nativa)
"""

import os

# Lista que armazena as notas durante a sessão
lista_notas = []

print("=== Calculadora de Média de Notas ===\n")

# Loop: professor insere quantas notas quiser
while True:
    try:
        # Entrada com .strip() para evitar espaços acidentais
        nota = float(input("Informe uma nota (0–10) ou pressione Enter para calcular: ").strip().replace(",", "."))

        # Valida o intervalo da nota
        if 0 <= nota <= 10:
            confirmar = input(f"Confirmar nota {nota}? (s/n): ").strip().lower()
            if confirmar == "s":
                lista_notas.append(nota)
                print(f"Nota {nota} adicionada. Total de notas: {len(lista_notas)}\n")
            else:
                print("Nota descartada.\n")
        else:
            print("Nota inválida. Informe um valor entre 0 e 10.\n")
            continue

        # Pergunta se deseja inserir outra nota
        continuar = input("Deseja inserir outra nota? (s/n): ").strip().lower()
        if continuar != "s":
            break

    except ValueError:
        print("Entrada inválida. Informe apenas números.\n")
    except Exception as e:
        print(f"Erro: {e}")

# Cálculo e exibição do resultado final
if lista_notas:
    os.system("cls" if os.name == "nt" else "clear")
    print("=== Resultado Final ===\n")
    for i, n in enumerate(lista_notas, 1):
        print(f"Nota {i}: {n:.2f}")

    media = sum(lista_notas) / len(lista_notas)
    print(f"\nMédia das notas: {media:.2f}")

    # Classificação da situação do aluno
    if media >= 7:
        print("Situação: ✅ Aprovado")
    elif 5 <= media < 7:
        print("Situação: ⚠️  Em recuperação")
    else:
        print("Situação: ❌ Reprovado")
else:
    print("Nenhuma nota foi inserida.")
