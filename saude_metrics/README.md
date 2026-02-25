# Saúde e Métricas

Scripts de cálculo e classificação de métricas de saúde, com validação de intervalos e feedback personalizado ao usuário.

## Scripts

| Arquivo | Descrição | Conceitos |
|---|---|---|
| `calculadora_imc.py` | Calcula IMC com diagnóstico baseado na tabela OMS | `try/except`, `.strip()`, `.title()` |
| `media_notas_aluno.py` | Calcula média de notas e situação do aluno (aprovado/recuperação/reprovado) | `list`, `sum()`, `len()`, validação |

## Executar

```bash
python calculadora_imc.py
python media_notas_aluno.py
```

## Fórmulas

- **IMC**: `peso / altura²`
- **Média**: `sum(notas) / len(notas)`
