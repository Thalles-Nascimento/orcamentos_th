# Projeto Orçamentos

## Sobre

A ideia do projeto é facilitar o processo de criação de orçamentos.


## Estrutura de pastas

```text
orcamentos_th/
├── pyproject.toml          # Configuração do projeto Poetry e dependências
├── poetry.lock             # Versões exatas das dependências
├── README.md               # Documentação do projeto
├── .env                    # Variáveis de ambiente
├── src/
│   └── __init__.py     # Inicialização do pacote
│       ├── main.py     # Aplicação principal
└── tests/
    └── __init__.py         # Diretório reservado para testes
│       ├── test_hashBcrypt.py     # Teste unitário da criptografia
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


<!-- ### Banco de dados

- MySQL
- SQLAlchemy
- PyMySQL -->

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

<!-- ### 3. Configurar as variáveis de ambiente

Crie um arquivo `.env` na raiz do projeto. O arquivo não deve ser enviado ao repositório.

Exemplo:

```dotenv
DB_HOST=<host>
DB_PORT=<port>
DB_NAME=<database>
DB_USER=<usuario>
DB_PASSWORD=<senha>
DB_TABLE=<tabela>
```

Variáveis utilizadas pelo projeto:

- `DB_HOST`: endereço do servidor MySQL.
- `DB_PORT`: porta do MySQL.
- `DB_NAME`: nome do banco de dados.
- `DB_USER`: usuário do banco.
- `DB_PASSWORD`: senha do banco.
- `DB_TABLE`: nome da tabela usado pelo processo de carga e pelo código atual da conexão. -->

### 3. Executar o painel Streamlit

Após instalar as dependências, basta rodar o comando abaixo:

```bash
poetry run streamlit run orcamentos_th/main.py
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

```bash
poetry test
```

O relatório de cobertura está disponível em
[`htmlcov/index.html`](./htmlcov/index.html).

### Resultado da cobertura

| Arquivo | Statements | Cobertos | Cobertura |
|---|---:|---:|---:|
| `src/__init__.py` | 0 | 0 | 100% |
| `src/criptografia.py` | 12 | 12 | 100% |
| `src/main.py` | 16 | 0 | 0% |
| **Total** | **28** | **12** | **43%** |

A implementação de criptografia está completamente coberta pelos testes. A
cobertura geral é reduzida porque a interface Streamlit em `main.py` não possui
testes unitários.

O painel ficará disponível no endereço informado pelo Streamlit, normalmente em `http://localhost:8501`.