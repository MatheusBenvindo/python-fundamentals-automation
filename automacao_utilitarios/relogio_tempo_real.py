"""
Relógio em Tempo Real
Exibe a hora atual atualizada a cada segundo no terminal.
Encerre com Ctrl+C de forma segura.
Bibliotecas: time, os, datetime (nativas)
"""

import time
import os
import datetime

print("Relógio em Tempo Real — Pressione Ctrl+C para encerrar\n")

try:
    # Loop infinito: atualiza o relógio a cada segundo
    while True:
        os.system("cls" if os.name == "nt" else "clear")

        # Captura data e hora atual do sistema
        agora = datetime.datetime.now()
        data = agora.strftime("%d/%m/%Y")
        hora = agora.strftime("%H:%M:%S")

        print("=" * 30)
        print(f"  Data  : {data}")
        print(f"  Hora  : {hora}")
        print("=" * 30)
        print("Pressione Ctrl+C para encerrar.")

        # Aguarda 1 segundo antes de atualizar
        time.sleep(1)

except KeyboardInterrupt:
    # Tratamento seguro do encerramento pelo usuário
    print("\n\nRelógio encerrado pelo usuário. Até logo!")
