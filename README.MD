# 🎬 CineLog API
 
API REST para catálogo de filmes com importação de avaliações em lote. Permite cadastrar, listar, filtrar, atualizar e remover filmes, e importar avaliações do público por meio de um arquivo CSV, com validação linha a linha e relatório de erros. Construída com Flask, MongoDB e autenticação JWT.
 
---
 
## ⚙️ Funcionalidades
 
- Autenticação com JWT (token com expiração de 30 minutos)
- Cadastro, listagem, busca, atualização parcial e remoção de filmes
- Filtro de filmes por gênero
- Importação de avaliações em lote via upload de arquivo CSV
- Validação de cada linha do CSV, com relatório das linhas inválidas
- Rotas de escrita protegidas por token; rotas de leitura públicas
- Testes automatizados com pytest
 
---
 
## 📐 Regras de negócio
 
**Filmes**
| Situação | Status |
|---|:---:|
| Requisição sem token ou com token inválido/expirado nas rotas protegidas | `401` |
| Id em formato inválido | `400` |
| Filme não encontrado | `404` |
| Corpo da requisição inválido ou com campos faltando | `400` |
| Atualização sem nenhum campo | `400` |
 
- A atualização é **parcial**: apenas os campos enviados são alterados, os demais permanecem como estavam.
 
**Upload de avaliações**
| Situação | Status |
|---|:---:|
| Nenhum arquivo enviado | `400` |
| Nome de arquivo vazio | `400` |
| Arquivo que não é `.csv` | `400` |
 
- Cada linha do CSV é validada individualmente. Linhas com dados inválidos (campo faltando, nota que não é número, data inválida) ou com **nota fora da faixa de 1 a 5** são ignoradas e listadas no relatório de erros.
- As linhas válidas são importadas de uma só vez ao final do processamento.
 
---
 
## 🗂️ Coleções (MongoDB)
 
- **filmes:** `_id`, titulo, genero, ano, duracao_min, sinopse (opcional)
- **avaliacoes:** `_id`, filme_id, nota (1 a 5), data, comentario (opcional)
 
A ligação entre uma avaliação e um filme é feita pelo campo `filme_id`, que guarda o id do filme como texto.
 
---
 
## 🔌 Endpoints
 
| Método | Rota | Protegida | Descrição |
|---|---|:---:|---|
| GET | `/` | ❌ | Mensagem de boas-vindas |
| POST | `/login` | ❌ | Autentica e retorna o token JWT |
| GET | `/filmes/` | ❌ | Lista os filmes |
| GET | `/filmes/?genero=Drama` | ❌ | Filtra os filmes por gênero |
| GET | `/filmes/<filme_id>` | ❌ | Busca um filme |
| POST | `/filmes/` | ✅ | Cadastra um filme |
| PUT | `/filmes/<filme_id>` | ✅ | Atualiza os campos enviados de um filme |
| DELETE | `/filmes/<filme_id>` | ✅ | Remove um filme |
| POST | `/avaliacoes/upload` | ✅ | Importa avaliações a partir de um CSV |
 
**Autenticação:** envie o token no header `Authorization: Bearer <token>`.
 
**Formato do CSV de avaliações:**
```csv
filme_id,nota,data,comentario
<id_do_filme>,5,2026-11-20,Obra-prima
<id_do_filme>,4,2026-11-21,Muito bom
```
 
**Exemplo de resposta do upload:**
```json
{
  "message": "Upload realizado com sucesso",
  "avaliacoes importadas": 3,
  "erros": [
    "A nota da avaliacao é invalida",
    "A linha 4 com dados invalidos"
  ]
}
```
 
---
 
## 🛠️ Tecnologias
 
- Python
- Flask
- MongoDB (PyMongo)
- Pydantic
- PyJWT
- pytest
- Postman (testes manuais das rotas)
 
---
 
## 🚀 Como executar
 
Pré-requisitos: Python 3 e MongoDB instalados.
 
**1. Clone o repositório:**
```bash
git clone https://github.com/guiamorim0/cinelog.git
cd cinelog
```
 
**2. Crie e ative um ambiente virtual:**
```bash
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # Linux/Mac
```
 
**3. Instale as dependências:**
```bash
pip install flask pymongo python-dotenv pydantic pyjwt pytest
```
 
**4. Crie um arquivo `.env` na raiz:**
```
MONGO_URI=mongodb://localhost:27017/cinelog
SECRET_KEY=sua_chave_secreta
```
 
**5. Suba a API:**
```bash
python run.py
```
 
A API fica disponível em `http://127.0.0.1:5000`.
 
> O login usa uma credencial fixa de demonstração, definida em `app/routes/auth_routes.py`.
 
---
 
## 🧪 Testes
 
A lógica de cálculo da média das notas fica isolada em uma função pura (`app/utils.py`), testada com pytest: média com várias notas, com uma nota, com lista vazia e arredondamento para uma casa decimal.
 
```bash
pytest
```
 
---
 
## 📂 Estrutura
 
```
cinelog/
├── app/
│   ├── __init__.py            # Application Factory e conexão com o MongoDB
│   ├── decorators.py          # Decorator token_required (validação do JWT)
│   ├── utils.py               # Função de cálculo da média
│   ├── models/
│   │   ├── user.py            # LoginPayLoad
│   │   ├── filme.py           # Filme, FilmeDBModel, UpdateFilme
│   │   └── avaliacao.py       # Avaliacao
│   └── routes/
│       ├── auth_routes.py     # Login e boas-vindas
│       ├── filme_routes.py    # CRUD de filmes
│       └── avaliacao_routes.py# Upload de avaliações
├── tests/
│   ├── __init__.py
│   └── test_utils.py
├── config.py                  # Configurações lidas do .env
├── run.py                     # Ponto de entrada
├── .env                       # Variáveis de ambiente (não versionado)
└── .gitignore
```
 
---
 
## 🧠 Conceitos aplicados
 
- Application Factory (`create_app`) e organização em Blueprints com `url_prefix`
- Configuração por variáveis de ambiente
- Autenticação com JWT e decorator personalizado para proteger rotas
- Validação de dados com Pydantic, incluindo o tratamento do `ObjectId` do MongoDB
- Atualização parcial com `$set` e `exclude_unset`
- Filtro dinâmico por query string
- Processamento de arquivo CSV em memória, com validação linha a linha e inserção em lote (`insert_many`)
- Diferenciação entre `400` (requisição inválida), `401` (não autenticado) e `404` (recurso inexistente)
- Lógica de negócio isolada em função pura e coberta por testes automatizados
 
---
 
## 👤 Autor
 
**Guilherme Zanchetti Amorim** — Estudante de Engenharia de Software (FIAP)
 
- GitHub: [github.com/guiamorim0](https://github.com/guiamorim0)
 