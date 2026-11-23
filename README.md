# Python: fundamentos e automação

Scripts organizados por assunto, do básico até CRUD com banco de dados, interface gráfica e uma aplicação Django.

| Pasta | O que tem | Bibliotecas |
|---|---|---|
| [`calculos_financeiros/`](./calculos_financeiros/) | Cálculos financeiros e geométricos | `math`, `os` |
| [`saude_metrics/`](./saude_metrics/) | Calculadoras de métricas de saúde | `os` |
| [`automacao_utilitarios/`](./automacao_utilitarios/) | Automação com bibliotecas nativas | `calendar`, `datetime`, `time` |
| [`sistemas_interativos/`](./sistemas_interativos/) | Sistemas com orientação a objetos e CRUD em memória | `json`, `random`, `datetime` |
| [`pip_e_bibliotecas/`](./pip_e_bibliotecas/) | Scripts com bibliotecas externas | `deep_translator`, `pyautogui`, `psutil` |
| [`07_banco_conexao/`](./07_banco_conexao/) | CRUD com SQLite | `sqlalchemy`, `pandas`, `openpyxl` |
| [`08_GUI/`](./08_GUI/) | Interfaces gráficas | `tkinter` |
| [`10_django/`](./10_django/) | Aplicação web com CRUD completo | `django` |

## O que os scripts praticam

- Tratamento de erros com `try/except` nas entradas do usuário.
- Limpeza de entradas com `.strip()`.
- `match/case` (Python 3.10 ou mais novo).
- Classes com encapsulamento e módulos separados (`classe.py`, `modulo.py`).
- Funções lambda e recursão (Fibonacci).

## Como executar

```bash
python calculos_financeiros/combustivel_etanol_gasolina.py
python saude_metrics/calculadora_imc.py
python sistemas_interativos/banco_cobra.py
python 07_banco_conexao/01_crud_uma_entidade/main.py
```

---

Faz parte do [índice de materiais e projetos](https://github.com/MatheusBenvindo/MatheusBenvindo/blob/main/CURSOS.md#python-e-ia) de Matheus Ribeiro.
