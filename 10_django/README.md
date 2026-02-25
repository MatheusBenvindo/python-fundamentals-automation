# Django — Aplicação Web com CRUD Completo

Aplicação web desenvolvida com Django, demonstrando o ciclo completo de desenvolvimento: modelos, views, URLs, templates e banco de dados SQLite integrado.

## Estrutura

```
projeto_crud/
├── manage.py           # CLI do Django
├── projeto_crud/       # Configurações do projeto (settings, urls, wsgi)
├── crud_app/           # App principal
│   ├── models.py       # Modelos de dados (ORM Django)
│   ├── views.py        # Lógica das páginas
│   ├── urls.py         # Roteamento de URLs
│   ├── forms.py        # Formulários Django
│   └── templates/      # Templates HTML
└── db_crud.db          # Banco SQLite gerado automaticamente
```

## Funcionalidades

- ✅ Listagem de registros
- ✅ Criação via formulário
- ✅ Edição de registros existentes
- ✅ Exclusão com confirmação
- ✅ Admin Django configurado

## Como Executar

```bash
cd 10_django/projeto_crud
pip install django
python manage.py migrate
python manage.py runserver
```

Acesse: [http://127.0.0.1:8000](http://127.0.0.1:8000)
