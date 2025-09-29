# FastAPI Chat Refatorado

Sistema de chat em tempo real desenvolvido com FastAPI, MongoDB Atlas e WebSockets, refatorado seguindo boas práticas de organização, manutenção e escalabilidade.

# Características

- Arquitetura Modular: Código organizado em módulos separados por responsabilidade
- Validação Pydantic: Modelos de dados com validação automática
- Tratamento de Erros: Validação robusta e mensagens de erro claras
- WebSockets: Comunicação em tempo real entre clientes
- MongoDB Atlas: Persistência de dados na nuvem
- CORS: Suporte para requisições cross-origin

## Estrutura do Projeto

```
fastapi-chat-refactored/
├── app/
│   ├── __init__.py
│   ├── main.py              # Aplicação principal FastAPI
│   ├── config.py            # Configurações centralizadas
│   ├── database.py          # Conexão MongoDB e utilitários
│   ├── ws_manager.py        # Gerenciador de WebSockets
│   ├── models.py            # Modelos Pydantic
│   ├── routes/
│   │   ├── __init__.py
│   │   └── messages.py      # Rotas REST para mensagens
│   └── static/
│       └── index.html       # Interface web do chat
├── .env                     # Variáveis de ambiente
├── requirements.txt         # Dependências Python
└── README.md               # Este arquivo
```

# Configuração

# 1. Instalar Dependências

bash
pip install -r requirements.txt


# 2. Configurar Variáveis de Ambiente

Edite o arquivo .env com suas configurações do MongoDB Atlas:

env
MONGO_URL=mongodb+srv://usuario:senha@cluster.mongodb.net/
MONGO_DB=chatdb


# 3. Executar a Aplicação

bash
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload


A aplicação estará disponível em: http://localhost:8000

# Uso

# Interface Web

Acesse http://localhost:8000 para usar a interface web do chat.

# API REST

# Listar Mensagens

http
GET /rooms/{room}/messages?limit=20&before_id=optional_id


# Criar Mensagem

http
POST /rooms/{room}/messages
Content-Type: application/json

{
    "username": "João",
    "content": "Olá, mundo!"
}


# WebSocket

Conecte-se ao endpoint WebSocket para comunicação em tempo real:

javascript
const ws = new WebSocket('ws://localhost:8000/ws/sala-geral');

// Enviar mensagem
ws.send(JSON.stringify({
    username: "João",
    content: "Mensagem em tempo real"
}));


# Melhorias Implementadas

# Organização Modular

- config.py: Centraliza todas as configurações da aplicação
- database.py: Isola a lógica de conexão e manipulação do banco de dados
- ws_manager.py: Encapsula o gerenciamento de conexões WebSocket
- models.py: Define modelos Pydantic para validação de dados
- routes/: Organiza as rotas REST em módulos separados

# Validação Pydantic

- MessageIn: Valida dados de entrada com regras de negócio
- MessageOut: Padroniza formato de saída das mensagens
- WebSocketMessage: Valida mensagens recebidas via WebSocket
- MessagesResponse: Estrutura resposta da listagem de mensagens

# Tratamento de Erros

- Validação de IDs inválidos para paginação (erro 400)
- Prevenção de mensagens vazias ou apenas com espaços
- Tratamento gracioso de conexões WebSocket perdidas
- Validação automática de dados com Pydantic

# Configurações Externas

- Variáveis de ambiente centralizadas em config.py
- Configurações de CORS, limites e validações parametrizáveis
- Separação clara entre configuração e lógica de negócio

# Tecnologias Utilizadas

- FastAPI: Framework web moderno e rápido
- MongoDB Atlas: Banco de dados NoSQL na nuvem
- Motor: Driver assíncrono para MongoDB
- Pydantic: Validação de dados e serialização
- WebSockets: Comunicação bidirecional em tempo real
- Python 3.11+: Linguagem de programação

# Desenvolvimento

# Executar em Modo de Desenvolvimento

bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000


# Estrutura de Dados

As mensagens são armazenadas no MongoDB com a seguinte estrutura:

json
{
    "_id": "ObjectId",
    "room": "nome-da-sala",
    "username": "nome-do-usuario",
    "content": "conteudo-da-mensagem",
    "created_at": "2024-01-01T12:00:00.000Z"
}




