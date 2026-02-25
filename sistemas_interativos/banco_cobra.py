"""
Banco Cobra — Sistema Bancário com POO
Demonstra Programação Orientada a Objetos aplicada a um
sistema bancário: instancia a classe Conta e oferece
operações de depósito, saque, consulta e extrato em JSON.
Bibliotecas: os (nativa) + conta_classe (local)
"""

import os
import conta_classe as c

# Função utilitária para limpar o terminal
limpar = lambda: os.system("cls" if os.name == "nt" else "clear")

if __name__ == "__main__":

    # Coleta dados do titular para criação da conta
    print("=== BANCO COBRA — Abertura de Conta ===\n")
    try:
        titular = input("Nome do titular: ").strip().title()
        cpf = input("CPF do titular: ").strip()
    except Exception as e:
        print(f"Erro ao coletar dados: {e}")
        exit()

    # Instancia a conta com agência e número fixos (simulação)
    cc = c.Conta(titular=titular, cpf=cpf, agencia="1010-1", conta="10101-1", saldo=0.0)

    limpar()

    # Menu principal do banco
    while True:
        print(f"{'=' * 20} 🐍 BANCO COBRA 🐍 {'=' * 20}")
        print("  1 - Consultar dados")
        print("  2 - Depositar valor")
        print("  3 - Sacar valor")
        print("  4 - Imprimir extrato (gera JSON)")
        print("  5 - Sair do programa")
        print("=" * 60)

        opcao = input("Informe a operação desejada: ").strip()
        limpar()

        match opcao:

            # 1 — CONSULTA
            case "1":
                print("\n=== Dados da Conta ===")
                cc.consultar_dados()

            # 2 — DEPÓSITO
            case "2":
                try:
                    valor = float(input("Valor do depósito: R$ ").strip().replace(",", "."))
                    if valor > 0:
                        novo_saldo = cc.depositar(valor)
                        print(f"Depósito de R$ {valor:.2f} realizado. Saldo atual: R$ {novo_saldo:.2f}")
                    else:
                        print("Valor de depósito deve ser positivo.")
                except ValueError:
                    print("Valor inválido.")
                except Exception as e:
                    print(f"Erro no depósito: {e}")

            # 3 — SAQUE
            case "3":
                try:
                    valor = float(input("Valor do saque: R$ ").strip().replace(",", "."))
                    if valor <= 0:
                        print("Valor de saque deve ser positivo.")
                    elif valor > cc.saldo:
                        print(f"Saldo insuficiente. Saldo disponível: R$ {cc.saldo:.2f}")
                    else:
                        novo_saldo = cc.sacar(valor)
                        print(f"Saque de R$ {valor:.2f} realizado. Saldo atual: R$ {novo_saldo:.2f}")
                except ValueError:
                    print("Valor inválido.")
                except Exception as e:
                    print(f"Erro no saque: {e}")

            # 4 — EXTRATO
            case "4":
                try:
                    cc.imprimir_extrato()
                except Exception as e:
                    print(f"Não foi possível gerar extrato: {e}")

            # 5 — SAIR
            case "5":
                print("Programa encerrado. Até logo!")
                break

            # INVÁLIDO
            case _:
                print("Opção inválida.")

        input("\nPressione Enter para continuar...")
        limpar()
