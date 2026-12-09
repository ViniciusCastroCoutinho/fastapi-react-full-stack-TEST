# Testes
Todos os comandos devem ser executados dentro do diretório test_suite.
```bash
cd test_suite
```

## Instalação

```bash
pip install -r requirements.txt
```

## Testes unitários

Os testes unitários verificam diretamente as funções CRUD do backend,
sem iniciar o servidor HTTP.

Para executar somente os testes unitários:

```bash
pytest -m unit
```

## Backend e Frontend
Devem ser inicializados antes dos testes. Para instruções, veja o [readme do repositório original](original_repo_readme.md).

## Testes de UI
```bash
pytest -m ui
```

## Testes de API
```bash
pytest -m api
```

## Todos os Testes
```bash
pytest
```

## Matriz de Rastreabilidade
Tirada [dessa planilha](https://docs.google.com/spreadsheets/d/1nJE0d9C85uBf29PHhCaBjHT_IuervzlaiS2eBrRqWrY/edit?usp=sharing).  

| Teste do repositório | Caso de Teste Manual | Tipo de teste | Requisito | Comentários |
| :---: | :---: | :---: | :---: | :---: |
| test_ui_register_user | CT01 | UI | Criação de Usuário | |
| test_api_get_user_error | CT07 | API | Buscar usuário por ID | |
| test_api_edit_user | CT08 | API | Atualização de Usuários | |
| test_ui_edit_user | CT08 | UI | Atualização de Usuários | |
| test_api_edit_user_error | CT09 | API | Atualização de Usuários | |
| test_ui_delete_user | CT21 | UI | Deleção de Usuário | |
| test_api_list_users | Novo caso | API | Listagem de Usuários | Mesmo teste que CT05, mas por API em vez de UI |
| test_api_list_empty_users | Novo caso | API | Listagem de Usuários | Mesmo teste que CT06, mas por API em vez de UI |

## Evidência de Execução
![evidencia.png](test_suite/evidencia.png)

| Name                                         |    Stmts |     Miss |   Cover |
|--------------------------------------------- | -------: | -------: | ------: |
| conftest.py                                  |       39 |        4 |     90% |
| tests\_api\\test\_api\_edit\_user.py         |       14 |        0 |    100% |
| tests\_api\\test\_api\_edit\_user\_error.py  |       10 |        0 |    100% |
| tests\_api\\test\_api\_get\_user\_error.py   |        7 |        0 |    100% |
| tests\_api\\test\_api\_list\_empty\_users.py |        8 |        0 |    100% |
| tests\_api\\test\_api\_list\_users.py        |       14 |        0 |    100% |
| tests\_ui\\test\_ui\_delete\_user.py         |       15 |        2 |     87% |
| tests\_ui\\test\_ui\_edit\_user.py           |       28 |        3 |     89% |
| tests\_ui\\test\_ui\_register\_user.py       |       26 |        2 |     92% |
| **TOTAL**                                    |  **161** |   **11** | **93%** |

## Extras

### Pipeline de CI/CD
A cada push e a cada pull request na branch `main`, [este workflow](https://github.com/ViniciusCastroCoutinho/fastapi-react-full-stack-TEST/actions/workflows/python-app.yml) ([`.github/workflows/python-app.yml`](.github/workflows/python-app.yml)) é executado no GitHub Actions. Ele instala as dependências, sobe o backend (FastAPI) e o frontend (Vite) e roda o `pytest` com todas as suítes: unidade, UI (Selenium) e API. Se algum teste falha, o run falha e o badge fica vermelho.  
Status:  
[![Pytest](https://github.com/ViniciusCastroCoutinho/fastapi-react-full-stack-TEST/actions/workflows/python-app.yml/badge.svg)](https://github.com/ViniciusCastroCoutinho/fastapi-react-full-stack-TEST/actions/workflows/python-app.yml)

### Mocks ou stubs
Os testes do cliente HTTP `UsersApi` ([`test_tdd_users_api.py`](test_suite/tests_unit/test_tdd_users_api.py)) isolam a dependência externa `requests`, ou seja, a rede e o backend. Com `unittest.mock.patch("support.users_api.requests")`, o módulo inteiro é substituído por um `MagicMock`:

- Nenhuma requisição HTTP real é feita, então esses testes rodam sem o backend.
- Os testes verificam a **interação** com a dependência: método HTTP, URL e corpo JSON (`http.post.assert_called_once_with(...)`).
- Em `test_delete_all_removes_every_listed_user`, o mock funciona como **stub**: `http.get.return_value.json.return_value` devolve uma lista fixa de usuários, e o teste confere que `delete_all()` chama `DELETE` para cada um.

```python
@pytest.fixture
def http():
    with patch("support.users_api.requests") as mock_requests:
        yield mock_requests
```

### Mutation testing
Ferramenta: **mutmut 2.5.1**, aplicada a [`backend/routers/users.py`](backend/routers/users.py) (os 5 endpoints CRUD) com as suítes de unidade e de API in-process.

| Mutantes | Mortos | Sobreviventes | **Score** |
| :---: | :---: | :---: | :---: |
| 44 | 34 | 10 | **77,3%** |

Os 10 sobreviventes ficam nos `print()` de depuração de `create_user()`, que não alteram a resposta da API. Sem eles, os testes mataram 34 de 34 (100%) dos mutantes que alteram comportamento. A análise completa e os relatórios (log, JUnit XML e HTML) estão em [`test_suite/docs/mutation`](test_suite/docs/mutation/README.md).

Para executar (na **raiz** do repositório; a configuração fica em [`setup.cfg`](setup.cfg)):

```bash
pip install -r test_suite/requirements.txt -r test_suite/mutation/requirements.txt
mutmut run
mutmut results
```

### Testes de unidade
Suíte em pytest em [`test_suite/tests_unit`](test_suite/tests_unit), cobrindo 4 módulos do backend (sem subir servidor), além dos módulos de apoio testados no TDD (abaixo):

| Arquivo de teste | Módulo/classe testado |
| :--- | :--- |
| [`test_user.py`](test_suite/tests_unit/test_user.py) | `routers/users.py` (funções CRUD) |
| [`test_models.py`](test_suite/tests_unit/test_models.py) | `models.py` (classes `UserCreate` e `User`) |
| [`test_database.py`](test_suite/tests_unit/test_database.py) | `database.py` |
| [`test_main.py`](test_suite/tests_unit/test_main.py) | `main.py` (rotas e CORS) |

```bash
pytest -m unit
```

### TDD
Duas funcionalidades de apoio à automação de testes, em [`test_suite/support`](test_suite/support), foram feitas com o ciclo red-green-refactor. A aplicação (backend, frontend e mobile) não foi alterada. A saída do pytest em cada fase está em [`test_suite/docs/tdd`](test_suite/docs/tdd):

| Funcionalidade | Teste | Red | Green | Refactor |
| :--- | :--- | :---: | :---: | :---: |
| `make_user()`: fábrica de dados de usuário únicos e válidos | [`test_tdd_user_factory.py`](test_suite/tests_unit/test_tdd_user_factory.py) | [log](test_suite/docs/tdd/funcionalidade1_1_red.log) | [log](test_suite/docs/tdd/funcionalidade1_2_green.log) | [log](test_suite/docs/tdd/funcionalidade1_3_refactor.log) |
| `UsersApi`: cliente HTTP da API de usuários | [`test_tdd_users_api.py`](test_suite/tests_unit/test_tdd_users_api.py) | [log](test_suite/docs/tdd/funcionalidade2_1_red.log) | [log](test_suite/docs/tdd/funcionalidade2_2_green.log) | [log](test_suite/docs/tdd/funcionalidade2_3_refactor.log) |

- **Funcionalidade 1:** red: o módulo ainda não existia. Green: nome e e-mail aleatórios. Refactor: um contador sequencial garante a unicidade (antes ela dependia da sorte) e a geração aleatória virou a função `_random_text()`.
- **Funcionalidade 2:** red: o módulo ainda não existia. Green: um método por operação, cada um montando a URL. Refactor: a URL passou a ser montada uma vez só no construtor e em `_item_url()`. Os testes usam `unittest.mock` no lugar do `requests`, então não precisam do backend rodando.

Em cada refactor, toda a suíte de unidade foi executada de novo, sem regressões.

### Cobertura de código
Relatório do coverage.py (via pytest-cov) dos módulos testados pela suíte de unidade (backend e `test_suite/support`): **100% de linhas e de branches** (mínimo exigido: 70%).

- Relatório HTML: [`test_suite/docs/coverage_html/index.html`](test_suite/docs/coverage_html/index.html)
- Relatório XML: [`test_suite/docs/coverage.xml`](test_suite/docs/coverage.xml)
- Saída do terminal: [`test_suite/docs/coverage_unit.log`](test_suite/docs/coverage_unit.log)

Para gerar de novo (dentro de `test_suite`):

```bash
pytest -m unit -o addopts="-v" --cov=../backend --cov=support --cov-branch --cov-report=term-missing --cov-report=html:docs/coverage_html
```
