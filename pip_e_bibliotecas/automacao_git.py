"""
Automação de Commits Git com PyAutoGUI
Automatiza o fluxo completo de commit e push no Git:
configura credenciais, executa add/commit/push e limpa
credenciais ao final por segurança.
Bibliotecas: pyautogui (pip), time (nativa)
Instalação: pip install pyautogui
ATENÇÃO: Mantenha o terminal ativo na tela ao executar!
"""

import pyautogui as auto
import time


def tirar_credenciais() -> None:
    """Remove credenciais globais do Git após o push por segurança."""
    auto.write("git config --global --unset-all user.name")
    auto.press("enter")
    time.sleep(0.5)
    auto.write("git config --global --unset-all user.email")
    auto.press("enter")
    time.sleep(0.5)


def main() -> None:
    """
    Fluxo completo de push automático via GUI:
    1. Coleta credenciais e mensagem de commit
    2. Configura git config global
    3. Executa git add . → commit → push
    4. Remove credenciais ao final
    """
    auto.PAUSE = 0.5  # Pausa automática entre cada comando

    usuario = input("Informe o user.name: ").strip()
    email = input("Informe o user.email: ").strip().lower()
    commit = input("Informe a mensagem de commit: ").strip()

    print("\nIniciando automação em 3 segundos... Mantenha o terminal ativo!")
    time.sleep(3)

    # Remove credenciais anteriores para evitar conflito
    tirar_credenciais()

    # Navega para a pasta raiz do projeto
    auto.write("cd ..")
    auto.press("enter")
    time.sleep(0.5)

    # Configura credenciais do usuário
    auto.write(f'git config --global user.name "{usuario}"')
    auto.press("enter")
    time.sleep(0.5)

    auto.write(f'git config --global user.email "{email}"')
    auto.press("enter")
    time.sleep(0.5)

    # Executa o fluxo de versionamento
    auto.write("git add .")
    auto.press("enter")
    time.sleep(0.5)

    auto.write(f'git commit -m "{commit}"')
    auto.press("enter")
    time.sleep(1)

    auto.write("git push")
    auto.press("enter")
    time.sleep(5)  # Aguarda conclusão do push

    # Remove credenciais ao final por segurança
    tirar_credenciais()
    print("Push concluído e credenciais removidas!")


if __name__ == "__main__":
    main()
