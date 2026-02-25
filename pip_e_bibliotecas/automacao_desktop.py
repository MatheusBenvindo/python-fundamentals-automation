"""
Automação de Interface — PyAutoGUI
Demonstra automação de ações no desktop: abre o Word,
aguarda o carregamento e digita uma mensagem automaticamente.
Bibliotecas: pyautogui (pip)
Instalação: pip install pyautogui
ATENÇÃO: Não mova o mouse durante a execução!
"""

import pyautogui as auto


def main() -> None:
    """
    Executa sequência de automação:
    1. Abre o menu Iniciar do Windows
    2. Busca e abre o Word
    3. Aguarda o carregamento
    4. Digita mensagem automaticamente
    """
    print("Iniciando automação em 3 segundos... Não mova o mouse!")
    auto.sleep(3)

    # Abre o menu Iniciar e pesquisa pelo Word
    auto.hotkey("win")
    auto.sleep(1)
    auto.write("word")
    auto.hotkey("enter")

    # Aguarda o Word carregar completamente
    auto.sleep(5)
    auto.hotkey("enter")
    auto.sleep(2)

    # Digita a mensagem no documento
    auto.write("Boo! Eu sou o fantasma da máquina, e vou te assombrar!!!")
    print("Automação concluída!")


if __name__ == "__main__":
    main()
