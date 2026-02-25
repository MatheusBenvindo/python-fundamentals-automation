"""
Tradutor de Texto com Google Translator
Traduz qualquer texto para português do Brasil usando a
biblioteca deep_translator (wrapper do Google Translate).
Demonstra uso de funções, match/case e biblioteca externa via pip.
Bibliotecas: deep_translator (pip), os (nativa)
Instalação: pip install deep-translator
"""

from deep_translator import GoogleTranslator
import os


def limpar_tela() -> None:
    """Limpa o terminal de forma cross-platform."""
    os.system("cls" if os.name == "nt" else "clear")


def mostrar_menu() -> None:
    """Exibe o menu principal do tradutor."""
    print("=" * 40)
    print("       TRADUTOR DE TEXTO (PT-BR)")
    print("=" * 40)
    print("  1 - Traduzir texto")
    print("  2 - Sair do programa")
    print("=" * 40)


def traduzir_texto(tradutor: GoogleTranslator) -> None:
    """
    Solicita texto ao usuário e exibe a tradução.

    Args:
        tradutor: Instância configurada do GoogleTranslator.
    """
    texto_original = input("Digite o texto a traduzir: ").strip()
    if not texto_original:
        print("Nenhum texto informado.")
        return

    try:
        texto_traduzido = tradutor.translate(texto_original)
        limpar_tela()
        print(f"\nOriginal   : {texto_original}")
        print(f"Tradução   : {texto_traduzido}\n")
    except Exception as e:
        print(f"Erro ao traduzir: {e}")


def main() -> None:
    """Ponto de entrada do tradutor: configura e executa o loop principal."""
    # Configuração: detecção automática da língua de origem
    tradutor = GoogleTranslator(source="auto", target="pt")

    while True:
        limpar_tela()
        mostrar_menu()
        opcao = input("Informe a opção desejada: ").strip()
        limpar_tela()

        match opcao:
            case "1":
                traduzir_texto(tradutor)
                input("Pressione Enter para continuar...")
            case "2":
                print("Programa encerrado. Até logo!")
                break
            case _:
                print("Opção inválida. Tente novamente.")
                input("Pressione Enter para continuar...")


if __name__ == "__main__":
    main()
