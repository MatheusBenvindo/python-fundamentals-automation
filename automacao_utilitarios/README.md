# Automação e Utilitários

Scripts que demonstram automação de tarefas usando exclusivamente bibliotecas nativas do Python: manipulação de datas, exibição de calendários e algoritmos recursivos.

## Scripts

| Arquivo | Descrição | Biblioteca |
|---|---|---|
| `relogio_tempo_real.py` | Relógio atualizado a cada segundo | `time`, `datetime`, `KeyboardInterrupt` |
| `calendario_anual.py` | Exibe calendário completo de um ano | `calendar.TextCalendar` |
| `calendario_modo2.py` | Calendário via subprocess do módulo nativo | `subprocess`, `calendar` |
| `fibonacci.py` | Entrada do usuário + cálculo recursivo | `try/except`, importação de módulo |
| `fibonacci_modulo.py` | Função recursiva de Fibonacci (módulo) | recursão, docstring, type hints |

## Executar

```bash
python relogio_tempo_real.py       # Encerre com Ctrl+C
python calendario_anual.py
python fibonacci.py
```

## Destaques Técnicos

- Tratamento seguro de `KeyboardInterrupt` no relógio
- Modularização: `fibonacci.py` importa `fibonacci_modulo.py`
- Type hints e docstrings completos no módulo
