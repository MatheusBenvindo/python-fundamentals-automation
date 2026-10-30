<!-- course-navigation:start -->
<p>
  <a href="https://github.com/MatheusBenvindo/MatheusBenvindo/blob/main/CURSOS.md#python-e-ia"><img alt="Índice de materiais" src="https://img.shields.io/badge/MATERIAIS-Python%20e%20IA-005DAA?style=flat-square" /></a>
</p>

[← Catálogo de cursos e projetos](https://github.com/MatheusBenvindo/MatheusBenvindo/blob/main/CURSOS.md) · [Perfil](https://github.com/MatheusBenvindo)

<!-- course-navigation:end -->

# Core Python & Business Logic

> **Repositório de Fundamentos Técnicos em Python** — Scripts organizados por domínio, com foco em lógica de negócio, automação de tarefas, tratamento de erros e eficiência algorítmica.

Este repositório demonstra a **base técnica** necessária para desenvolvimento de software robusto, análise de dados e automação de processos — competências essenciais para qualquer papel em Desenvolvimento, Dados ou Engenharia de Software.

---

## Estrutura do Repositório

| Pasta | Descrição | Bibliotecas |
|---|---|---|
| [`calculos_financeiros/`](./calculos_financeiros/) | Scripts de cálculo financeiro e geométrico | `math`, `os` |
| [`saude_metrics/`](./saude_metrics/) | Calculadoras de métricas de saúde | `os` |
| [`automacao_utilitarios/`](./automacao_utilitarios/) | Automação de tarefas com bibliotecas nativas | `calendar`, `datetime`, `time` |
| [`sistemas_interativos/`](./sistemas_interativos/) | Sistemas interativos com OOP e CRUD em memória | `os`, `datetime`, `json`, `random` |
| [`pip_e_bibliotecas/`](./pip_e_bibliotecas/) | Scripts com bibliotecas externas via `pip` | `deep_translator`, `pyautogui`, `psutil` |
| [`07_banco_conexao/`](./07_banco_conexao/) | CRUD com banco de dados relacional (SQLite) | `sqlalchemy`, `pandas`, `openpyxl` |
| [`08_GUI/`](./08_GUI/) | Interfaces gráficas com Tkinter | `tkinter` |
| [`10_django/`](./10_django/) | Aplicação web com Django (CRUD completo) | `django` |

---

## Práticas Técnicas Aplicadas

- ✅ **Tratamento de erros** — `try/except` em todos os pontos de input
- ✅ **Higienização de entradas** — `.strip()` em todas as entradas de texto
- ✅ **Estruturas modernas** — `match/case` (Python 3.10+)
- ✅ **Programação Orientada a Objetos** — Classes com encapsulamento e métodos
- ✅ **Funções Lambda** — Expressões compactas para cálculos reutilizáveis
- ✅ **Recursão** — Fibonacci com função recursiva modularizada
- ✅ **Separação de responsabilidades** — Módulos importados (`classe.py`, `modulo.py`)
- ✅ **Documentação** — Docstrings e comentários explicativos em todos os scripts

---

## Bibliotecas Nativas Demonstradas

```python
import calendar   # Geração de calendários formatados
import math       # Funções matemáticas (pi, pow)
import datetime   # Data/hora do sistema
import time       # Controle de tempo e sleep
import os         # Interação com o sistema operacional
import json       # Serialização e persistência de dados
import random     # Geração de números aleatórios
import socket     # Informações de rede
import platform   # Detecção do sistema operacional
```

---

## Como Executar

```bash
# Exemplo: script de cálculo de combustível
python calculos_financeiros/combustivel_etanol_gasolina.py

# Exemplo: calculadora de IMC
python saude_metrics/calculadora_imc.py

# Exemplo: sistema bancário com POO
python sistemas_interativos/banco_cobra.py

# Exemplo: CRUD com SQLite
python 07_banco_conexao/01_crud_uma_entidade/main.py
```

---

## Sobre

Este repositório faz parte de um programa contínuo de capacitação em Python aplicado a contextos reais de negócio, com progressão de fundamentos até aplicações web com Django e análise de dados com Pandas.

🔗 [Portfólio Principal](https://github.com/MatheusBenvindo)


## Navegação dos materiais

| Pasta ou arquivo | Acesso |
|---|---|
| 00_atividades | [Abrir pasta](./00_atividades) |
| 01_projeto_console | [Abrir pasta](./01_projeto_console) |
| 02_manipulacao_arquivos | [Abrir pasta](./02_manipulacao_arquivos) |
| 03_funcoes | [Abrir pasta](./03_funcoes) |
| 04_orientação_a_objetos | [Abrir pasta](./04_orienta%C3%A7%C3%A3o_a_objetos) |
| 05_pip | [Abrir pasta](./05_pip) |
| 06_dados | [Abrir pasta](./06_dados) |
| 07_banco_conexao | [Abrir pasta](./07_banco_conexao) |
| 08_GUI | [Abrir pasta](./08_GUI) |
| 09_front_end | [Abrir pasta](./09_front_end) |
| 10_django | [Abrir pasta](./10_django) |
| automacao_utilitarios | [Abrir pasta](./automacao_utilitarios) |
| calculos_financeiros | [Abrir pasta](./calculos_financeiros) |
| pip_e_bibliotecas | [Abrir pasta](./pip_e_bibliotecas) |
| saude_metrics | [Abrir pasta](./saude_metrics) |
| sistemas_interativos | [Abrir pasta](./sistemas_interativos) |

