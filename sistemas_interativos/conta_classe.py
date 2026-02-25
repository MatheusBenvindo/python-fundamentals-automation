"""
Conta Bancária — Classe Conta
Define a entidade Conta com seus atributos e métodos:
depósito, saque, consulta de dados e impressão de extrato (JSON).
Importada pelo script banco_cobra.py.
"""

import json


class Conta:
    """
    Representa uma conta bancária com operações básicas.

    Atributos:
        titular (str): Nome do titular da conta.
        cpf (str): CPF do titular.
        agencia (str): Número da agência.
        conta (str): Número da conta.
        saldo (float): Saldo disponível.
    """

    def __init__(self, titular: str, cpf: str, agencia: str, conta: str, saldo: float = 0.0):
        self.titular = titular
        self.cpf = cpf
        self.agencia = agencia
        self.conta = conta
        self.saldo = saldo

    def consultar_dados(self) -> None:
        """Exibe os dados cadastrais e saldo atual."""
        print(f"  Titular : {self.titular}")
        print(f"  CPF     : {self.cpf}")
        print(f"  Agência : {self.agencia}")
        print(f"  Conta   : {self.conta}")
        print(f"  Saldo   : R$ {self.saldo:.2f}")

    def depositar(self, valor: float) -> float:
        """Adiciona valor ao saldo e retorna o novo saldo."""
        self.saldo += valor
        return self.saldo

    def sacar(self, valor: float) -> float:
        """Subtrai valor do saldo e retorna o novo saldo."""
        self.saldo -= valor
        return self.saldo

    def imprimir_extrato(self) -> None:
        """Salva os dados da conta em arquivo JSON (extrato)."""
        dados = {
            "Titular": self.titular,
            "CPF": self.cpf,
            "Agência": self.agencia,
            "Conta": self.conta,
            "Saldo": round(self.saldo, 2)
        }
        with open("extrato_conta.json", "w", encoding="utf-8") as f:
            json.dump(dados, f, ensure_ascii=False, indent=4)
        print("Extrato salvo em 'extrato_conta.json'.")
