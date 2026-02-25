"""
Mapeamento de Rede e Sistema
Coleta e exibe informações do sistema operacional, usuário,
endereço IP e portas TCP/UDP abertas.
Demonstra uso de bibliotecas avançadas: platform, psutil, socket.
Bibliotecas: os, platform, psutil (pip), socket (nativa)
Instalação: pip install psutil
"""

import os
import platform
import psutil
import socket


def exibir_info_sistema() -> None:
    """Exibe informações básicas do sistema operacional e usuário."""
    print("=" * 50)
    print("        INFORMAÇÕES DO SISTEMA")
    print("=" * 50)
    print(f"  Sistema Operacional : {platform.system()} {platform.release()}")
    print(f"  Usuário             : {os.environ.get('USERNAME', 'N/A')}")

    try:
        ip = socket.gethostbyname(socket.gethostname())
        print(f"  Endereço IPv4       : {ip}")
    except Exception as e:
        print(f"  Endereço IPv4       : Não disponível ({e})")


def exibir_portas_abertas() -> None:
    """Lista todas as portas TCP e UDP abertas no sistema."""
    try:
        print("\n" + "=" * 50)
        print("        PORTAS ABERTAS NO SISTEMA")
        print("=" * 50)

        conexoes = psutil.net_connections(kind="inet")

        # Filtra e organiza portas TCP em modo LISTEN
        portas_tcp = sorted(set(
            conn.laddr.port for conn in conexoes
            if conn.status == psutil.CONN_LISTEN
        ))

        # Filtra portas UDP
        portas_udp = sorted(set(
            conn.laddr.port for conn in conexoes
            if conn.type == socket.SOCK_DGRAM
        ))

        print(f"\n  Portas TCP ({len(portas_tcp)} abertas):")
        for p in portas_tcp:
            print(f"    → TCP {p}")

        print(f"\n  Portas UDP ({len(portas_udp)} abertas):")
        for p in portas_udp:
            print(f"    → UDP {p}")

    except Exception as e:
        print(f"  Erro ao listar portas: {e}")


if __name__ == "__main__":
    exibir_info_sistema()
    exibir_portas_abertas()
    print("\n" + "=" * 50)
