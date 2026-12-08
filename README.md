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
A cada push na master, [este workflow](https://github.com/ViniciusCastroCoutinho/fastapi-react-full-stack-TEST/actions/workflows/python-app.yml) é executado. Ele roda o pytest para verificar se algum teste quebrou.  
Status:  
[![Pytest](https://github.com/ViniciusCastroCoutinho/fastapi-react-full-stack-TEST/actions/workflows/python-app.yml/badge.svg)](https://github.com/ViniciusCastroCoutinho/fastapi-react-full-stack-TEST/actions/workflows/python-app.yml)
