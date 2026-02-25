# Manipulação de Arquivos e JSON

Scripts que demonstram leitura, escrita e manipulação de arquivos `.txt` e `.json` usando Python nativo.

## Estrutura

| Pasta | Tópico |
|---|---|
| `42_manipular_arquivo_parte_01` a `46` | Operações com arquivos de texto (`open`, `read`, `write`, `append`) |
| `47_json_parte_01` a `49` | Serialização e deserialização com `json.load` / `json.dump` |

> O arquivo `data.json` na raiz desta pasta é o dataset utilizado nos exercícios de JSON.

## Conceitos Demonstrados

- Modos de abertura: `r`, `w`, `a`, `r+`
- Context manager: `with open(...) as f:`
- Serialização JSON: `json.dumps`, `json.loads`, `json.dump`, `json.load`
- Encoding `utf-8` para caracteres especiais
