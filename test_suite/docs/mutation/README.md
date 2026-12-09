# Mutation testing — resultado

- **Ferramenta:** mutmut 2.5.1
- **Módulo mutado:** `backend/routers/users.py` (os 5 endpoints CRUD da API)
- **Testes usados:** suíte de unidade (`tests_unit`) e testes de API in-process (`tests_api/inprocess`). Nenhuma das duas precisa de servidor rodando.
- **Configuração:** [`setup.cfg`](../../../setup.cfg) na raiz e o runner [`test_suite/mutation/run_tests.py`](../../mutation/run_tests.py)

## Score

| Mutantes gerados | Mortos 🎉 | Sobreviventes 🙁 | Timeout | Suspeitos | **Score (mortos / total)** |
| :---: | :---: | :---: | :---: | :---: | :---: |
| 44 | 34 | 10 | 0 | 0 | **77,3%** |

Arquivos gerados pela ferramenta:

- Saída do `mutmut run`: [`mutmut_run.log`](mutmut_run.log)
- Saída do `mutmut results`: [`mutmut_results.txt`](mutmut_results.txt)
- Relatório JUnit XML (`mutmut junitxml`; cada mutante sobrevivente aparece como *failure*): [`mutmut_junit.xml`](mutmut_junit.xml)
- Relatório HTML (`mutmut html`): [`html/index.html`](html/index.html)

## O que os testes detectaram

Os mutantes mortos cobrem todo o comportamento observável dos endpoints:

- Rotas trocadas (`"/"` → `"XX/XX"`) ou decorators removidos.
- Status HTTP alterados (201 → 202, 204 → 205, 404 → 405).
- Condição de existência invertida (`not in` → `in`) em GET, PUT e DELETE.
- Mensagem de erro alterada (`"User not found"` → `"XXUser not foundXX"`).
- Contador de IDs adulterado (`+= 1` → `= 1`, `-= 1`, `+= 2`).
- Registro salvo como `None`, chave `"id"` renomeada e dicionário quebrado (`**` → `*`).

## Mutantes sobreviventes e análise

Os 10 sobreviventes ficam nos `print()` de depuração de `create_user()`:

| ID | Mutação |
| :---: | :--- |
| 12, 28 | `print("=" * 50)` → `print("XX=XX" * 50)` |
| 14, 30 | `print("=" * 50)` → `print("=" * 51)` |
| 15 | texto de `"5. BACKEND: create_user() endpoint hit"` alterado |
| 16 | texto de `"   Received data: {user}"` alterado |
| 17 | texto de `"   Will assign ID: ..."` alterado |
| 21 | texto de `"6. BACKEND: Created user dict: ..."` alterado |
| 23 | texto de `"7. BACKEND: Stored in database..."` alterado |
| 27 | texto de `"8. BACKEND: Returning new_user to frontend"` alterado |

Esses `print()` só escrevem no console do servidor. Eles não mudam a resposta HTTP nem o banco em memória, e nenhum requisito do sistema fala dessa saída. Na prática, são mutantes equivalentes do ponto de vista funcional. Matá-los exigiria testes que verificam o texto exato de mensagens de log, e esses testes seriam frágeis sem trazer ganho. Por isso, decidimos não escrever esses testes.

Sem esses 10 mutantes, os testes mataram **34 de 34 (100%)** dos mutantes que alteram comportamento observável.

Os mutantes 13 e 29 (`"=" * 50` → `"=" / 50`) também estão em `print()`, mas morreram porque levantam `TypeError` em tempo de execução.

## Observação sobre o runner

O mutmut 2.x só considera um mutante morto quando o pytest sai com código 1. Mutantes que quebram a importação do módulo (por exemplo, `router = None`) fazem o pytest sair com código 4 (erro de coleta), e o mutmut os contaria como sobreviventes. O script [`run_tests.py`](../../mutation/run_tests.py) converte qualquer código de saída diferente de 0 em 1, porque a suíte falhou e o mutante foi detectado.

## Como reproduzir

Na **raiz** do repositório:

```bash
pip install -r test_suite/requirements.txt -r test_suite/mutation/requirements.txt
mutmut run
mutmut results
mutmut show <id>   # mostra o diff de um mutante
mutmut html        # gera o relatório em ./html
```
