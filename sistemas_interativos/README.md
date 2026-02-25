# Sistemas Interativos

Aplicações com lógica de negócio completa: CRUD em memória, validação de regras, Programação Orientada a Objetos e persistência em JSON.

## Scripts

| Arquivo | Descrição | Conceitos |
|---|---|---|
| `cinema_ingressos.py` | Bilheteria com validação de faixa etária e emissão de ingresso | `dict`, `datetime`, `match/case` |
| `gerenciador_listas.py` | CRUD completo de nomes em lista | `list`, CRUD, `match/case` |
| `crud_usuarios.py` | Cadastro completo de usuários com dicionários | `dict`, `random`, timestamps automáticos |
| `conta_classe.py` | Classe `Conta` com depósito, saque e extrato JSON | POO, encapsulamento, `json` |
| `banco_cobra.py` | Sistema bancário que instancia a classe `Conta` | POO, importação de módulo, `match/case` |

## Executar

```bash
python cinema_ingressos.py
python gerenciador_listas.py
python crud_usuarios.py
python banco_cobra.py          # Depende de conta_classe.py
```

## Destaques Técnicos

- `cinema_ingressos.py` usa dicionário para mapear salas (elimina múltiplos `if/elif`)
- `banco_cobra.py` demonstra instanciação e uso de classe em arquivo separado
- `crud_usuarios.py` registra data/hora automaticamente via `datetime`
- `conta_classe.py` exporta extrato em formato JSON com `json.dump`
