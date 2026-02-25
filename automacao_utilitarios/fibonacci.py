"""
Sequência de Fibonacci
Recebe do usuário quantas posições deseja calcular e exibe
o resultado usando o algoritmo recursivo do módulo fibonacci_modulo.
Bibliotecas: os (nativa) + fibonacci_modulo (local)
"""

import fibonacci_modulo as fib

if __name__ == "__main__":
    print("=== Calculadora de Fibonacci ===\n")

    # Loop: valida entrada do usuário antes de calcular
    while True:
        entrada = input("Informe a posição da sequência a calcular (ex: 10): ").strip()

        if not entrada:
            print("Entrada em branco. Informe um número inteiro não negativo.\n")
            continue

        try:
            n = int(entrada)

            if n < 0:
                print("Informe um número inteiro não negativo.\n")
                continue

            # Chama a função recursiva do módulo
            resultado = fib.fibonacci_recursivo(n)
            print(f"\nFibonacci({n}) = {resultado}")
            break

        except ValueError:
            print("Valor inválido. Informe apenas números inteiros.\n")
        except Exception as e:
            print(f"Erro ao calcular: {e}\n")
