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
├── orcamentos_th/
│   └── __init__.py     # Inicialização do pacote
│       ├── main.py     # Aplicação principal
└── tests/
    └── __init__.py         # Diretório reservado para testes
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

### 2. Instalar as dependências

Na raiz do projeto, execute:

```bash
poetry install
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

O painel ficará disponível no endereço informado pelo Streamlit, normalmente em `http://localhost:8501`.