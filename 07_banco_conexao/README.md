# Banco de Dados — CRUD com SQLAlchemy

CRUD completo com banco de dados relacional SQLite usando o ORM SQLAlchemy. Demonstra persistência real de dados, consultas com filtros dinâmicos e exportação para Excel.

## Estrutura

```
01_crud_uma_entidade/
├── main.py          # Ponto de entrada + menu interativo
├── entidades.py     # Definição do modelo (tabela Pessoa)
├── modulo.py        # Funções de negócio (cadastrar, listar, pesquisar, alterar, excluir, exportar)
└── database/        # Arquivo SQLite gerado automaticamente
```

## Funcionalidades

| Operação | Descrição |
|---|---|
| Cadastrar | Insere nova pessoa com validação de e-mail duplicado e data no formato dd/mm/aaaa |
| Listar | Exibe todos os registros do banco |
| Pesquisar | Filtra por ID, nome (LIKE), e-mail (LIKE) ou data de nascimento |
| Alterar | Atualiza campos individualmente com commit no ORM |
| Excluir | Exclui com confirmação do usuário |
| Exportar Excel | Gera `.xlsx` com pandas e openpyxl |

## Instalação

```bash
pip install sqlalchemy pandas openpyxl
```

## Executar

```bash
# Execute a partir da pasta 07_banco_conexao/
python 01_crud_uma_entidade/main.py
```
