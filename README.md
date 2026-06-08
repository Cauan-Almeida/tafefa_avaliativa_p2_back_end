# REST API de Gerenciamento de Produtos

Esta é uma API RESTful completa desenvolvida com FastAPI e PostgreSQL, containerizada com Docker e testada automatizadamente com Pytest.

## Tecnologias Utilizadas

*   **FastAPI**: Framework web rápido e moderno para construção de APIs com Python.
*   **PostgreSQL**: Banco de dados relacional robusto.
*   **SQLAlchemy**: ORM (Object Relational Mapper) para interação com o banco de dados.
*   **Pydantic**: Validação de dados usando annotations do Python.
*   **Docker & Docker Compose**: Containerização e orquestração dos serviços (API e Banco de Dados).
*   **Pytest**: Framework para testes automatizados.

## Pré-requisitos

*   [Docker](https://docs.docker.com/get-docker/)
*   [Docker Compose](https://docs.docker.com/compose/install/)
*   (Opcional) Python 3.11+ para rodar localmente sem Docker

## Como Executar a Aplicação

1.  Clone este repositório:
    ```bash
    git clone https://github.com/Cauan-Almeida/tafefa_avaliativa_p2_back_end.git
    cd tafefa_avaliativa_p2_back_end
    ```

2.  Suba os containers (API e Banco de Dados) usando o Docker Compose:
    ```bash
    docker-compose up --build
    ```
    Isso fará o download da imagem do PostgreSQL, construirá a imagem da API e iniciará ambos os serviços.

3.  Acesse a documentação interativa (Swagger UI) gerada automaticamente pelo FastAPI:
    *   **URL:** [http://localhost:8000/docs](http://localhost:8000/docs)

    Lá você poderá testar todas as rotas CRUD (Create, Read, Update, Delete) da entidade de produtos.

## Como Executar os Testes Automatizados

Os testes automatizados foram construídos com `pytest` e validam o funcionamento correto de todas as operações CRUD da API. Para simplificar, os testes utilizam um banco de dados SQLite em memória ou arquivo local, evitando conflitos com o banco de produção.

### Opção 1: Executar localmente (Recomendado)

1.  Crie um ambiente virtual (opcional, mas recomendado):
    ```bash
    python -m venv venv
    # Windows
    venv\Scripts\activate
    # Linux/macOS
    source venv/bin/activate
    ```

2.  Instale as dependências:
    ```bash
    pip install -r requirements.txt
    ```

3.  Execute os testes:
    ```bash
    pytest tests/ -v
    ```

### Opção 2: Executar dentro do Container

Se os containers já estiverem rodando, você pode executar os testes dentro do container da aplicação:

```bash
docker-compose exec web pytest tests/ -v
```

## Estrutura do Projeto

*   `app/`: Código-fonte principal da aplicação.
    *   `main.py`: Ponto de entrada do FastAPI e definição das rotas.
    *   `models.py`: Modelos SQLAlchemy (representação das tabelas no BD).
    *   `schemas.py`: Modelos Pydantic (validação de dados de entrada/saída).
    *   `crud.py`: Funções de interação com o banco de dados.
    *   `database.py`: Configuração de conexão com o PostgreSQL.
*   `tests/`: Suite de testes automatizados com Pytest.
*   `docker-compose.yml`: Orquestração de serviços Docker.
*   `Dockerfile`: Receita de construção da imagem da API.
*   `requirements.txt`: Dependências do projeto Python.
