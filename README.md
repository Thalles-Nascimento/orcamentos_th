# Projeto Orçamentos

## Sobre

A ideia do projeto é facilitar o processo de criação de orçamentos.


## Estrutura de pastas

```text
orcamentos_th/
├── pyproject.toml          # Configuração do projeto Poetry e dependências
├── poetry.lock             # Versões exatas das dependências
├── README.md               # Documentação do projeto
├── .env.example            # Variáveis de ambiente
├── alembic.ini             # Arquivo de configuração do Alembic
├── src/
│   └── __init__.py     # Inicialização do pacote
│       ├── main.py     # Aplicação principal
│       ├── criptografia.py     # Funções de criptografia
│       └── database/
│           └── __init__.py
│           ├── db_connection.py     # Configuração da conexão com o banco de dados
│           ├── db_models.py         # Modelos de dados
└── tests/
    └── __init__.py         # Diretório reservado para testes
│       ├── conftest.py     # Configuração padrão de testes
│       ├── test_hashBcrypt.py     # Teste unitário da criptografia
│       ├── test_db.py     # Teste do banco de dados
```

## Dependências e Tecnologias

### Linguagem e gerenciamento

- Python 3.13
- Poetry

### Dependências para desenvolvimento

- Ruff
- Pytest
- Poe the Poet

### Criptografia

- Bcrypt

### Processamento

- Pandas


### Banco de dados

- MySQL
- SQLAlchemy
- PyMySQL
- Alembic

O projeto utiliza SQLAlchemy para persistência e PyMySQL para conexão com MySQL.
A URL de conexão é lida da variável `DATABASE_URL` no arquivo `.env` (Criar o arquivo .env seguindo o [`.env.example`](.env.example)).

### Visualização

- Streamlit

As dependências declaradas no projeto podem ser consultadas em `pyproject.toml`.

## Como executar

### 1. Pré-requisitos

- Python 3.13
- Poetry instalado
- Pipx instalado

### 2. Instalar as dependências

Na raiz do projeto, execute:

```bash
poetry install
```

```bash
pipx inject poetry poethepoet[poetry_plugin]
```

### 3. Configurar as variáveis de ambiente

Crie um arquivo `.env` na raiz do projeto. O arquivo não deve ser enviado ao repositório.

Exemplo:

```dotenv
DATABASE_URL=mysql+pymysql://<usuario>:<senha>@<host>:<porta>/<banco>
```

### 4. Executar o painel Streamlit

Após instalar as dependências, basta rodar o comando abaixo:

```bash
poetry run streamlit run src/main.py
```

Ou com o Poe the poet instalado
```bash
poetry app
```

## Testes

### Testes unitários

Os testes unitários estão implementados em
[`tests/test_hashBcrypt.py`](./tests/test_hashBcrypt.py) e validam as
operações de criptografia:

| Teste | Validação |
|---|---|
| `test_gerar_hash_formato_e_diferenca_da_senha` | Verifica o formato do hash Bcrypt e confirma que ele difere da senha original |
| `test_gerar_hash_diferentes` | Confirma que duas chamadas geram hashes diferentes |
| `test_verificar_hash_corretamente` | Valida a senha correta e rejeita uma senha incorreta |
| `test_gerar_hash_senha_vazia_levanta_erro` | Confirma que uma senha vazia gera `ValueError` com a mensagem de senha inválida |
| `test_nao_gerar_hash_acima_de_72_bytes` | Confirma que senhas com mais de 72 bytes são rejeitadas pelo limite do Bcrypt |
| `test_verificar_hash_senha_vazia_levanta_erro` | Confirma que o limite é avaliado na função de verificação do Bcrypt |

Para executar os testes e gerar o relatório HTML (Necessário ter instalado o Poe The Poet):

### Testes de banco de dados

Os testes de banco de dados estão implementados em
[`tests/test_db.py`](./tests/test_db.py) e validam a persistência de usuários
usando um banco SQLite em memória:

| Teste | Validação |
|---|---|
| `test_criar_usuario` | Cria um usuário, consulta-o pelo nome e confirma que ele foi persistido corretamente |

A sessão de teste é criada pela fixture `session`, em
[`tests/conftest.py`](./tests/conftest.py). Assim, o teste não depende de uma
conexão com o banco MySQL.

```bash
poetry test
```

### Resultado da cobertura

Relatório gerado em 27/12/2026 às 08:49. O relatório HTML está disponível em
[`htmlcov/index.html`](./htmlcov/index.html).

| Arquivo | Instruções | Cobertas | Cobertura |
|---|---:|---:|---:|
| `src/__init__.py` | 0 | 0 | 100% |
| `src/criptografia.py` | 12 | 12 | 100% |
| `src/database/__init__.py` | 0 | 0 | 100% |
| `src/database/db_connection.py` | 8 | 0 | 0% |
| `src/database/db_models.py` | 12 | 12 | 100% |
| `src/main.py` | 19 | 0 | 0% |
| **Total** | **51** | **24** | **47%** |

As funções de criptografia e o modelo de usuário estão cobertos. A conexão com
o banco de dados e a interface Streamlit ainda não possuem cobertura.

O painel ficará disponível no endereço informado pelo Streamlit, normalmente em `http://localhost:8501`.