# Pip & Bibliotecas Externas

Scripts que demonstram o uso de bibliotecas instaladas via `pip`, expandindo as capacidades do Python para tradução, automação de interface e monitoramento de rede.

## Scripts

| Arquivo | Descrição | Biblioteca |
|---|---|---|
| `tradutor_google.py` | Traduz qualquer texto para PT-BR via Google Translate | `deep-translator` |
| `automacao_desktop.py` | Automatiza ações no desktop (abre Word e digita) | `pyautogui` |
| `automacao_git.py` | Automatiza fluxo completo de commit e push Git | `pyautogui` |
| `mapeamento_rede.py` | Exibe SO, IP e portas TCP/UDP abertas no sistema | `psutil`, `platform`, `socket` |

## Instalação

```bash
pip install deep-translator pyautogui psutil
```

## Executar

```bash
python tradutor_google.py
python mapeamento_rede.py
# ATENÇÃO: não mova o mouse ao executar os scripts de automação
python automacao_desktop.py
python automacao_git.py
```
