Auth API - Sistema de Autenticação
🔐 API de Registro e Login com Python (Flask) + MongoDB ou Node.js + MongoDB

📋 Tabela de Conteúdo
Funcionalidades

Tecnologias

Pré-requisitos

Configuração

Endpoints

Testando no Postman

Estrutura do Projeto

Conceitos de Engenharia de Software

Melhorias Futuras

🚀 Funcionalidades
✅ Registro de usuário (email, senha e nome)
✅ Login com JWT (token de autenticação)
✅ Validação de dados (email único, campos obrigatórios)
✅ Senhas criptografadas (usando bcrypt)

💻 Tecnologias
Backend: Python (Flask) ou Node.js (Express)

Banco de Dados: MongoDB (local ou Atlas)

Autenticação: JWT (JSON Web Tokens)

Ferramentas: Postman (para testes)

📌 Pré-requisitos
Python 3.8+ (para Flask) ou Node.js 14+ (para Express)

MongoDB rodando localmente ou Atlas

Postman (para testar endpoints)

⚙️ Configuração
1. Clone o repositório
bash
git clone https://github.com/seu-usuario/auth-api.git
cd auth-api
2. Configure o ambiente
Python (Flask)
bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate    # Windows
pip install -r requirements.txt
Node.js (Opcional)
bash
cd node-version
npm install
3. Configure o MongoDB
Local: Instale e inicie o MongoDB (instruções aqui)

Atlas: Use uma string de conexão remota

4. Crie o arquivo .env
env
MONGO_URI=mongodb://localhost:27017/authdb
JWT_SECRET=sua_chave_secreta_aqui
5. Execute o servidor
Python
bash
python app.py
Node.js
bash
node server.js
🔗 Endpoints
Método	Endpoint	Descrição	Body (JSON)
POST	/register	Registra um novo usuário	{ "email": "user@test.com", "password": "123456", "name": "Nome" }
POST	/login	Faz login e retorna JWT	{ "email": "user@test.com", "password": "123456" }
📤 Testando no Postman
1. Registro
Método: POST

URL: http://localhost:5000/register

Body (JSON):

json
{
    "email": "teste@email.com",
    "password": "senha123",
    "name": "Fulano Silva"
}
2. Login
Método: POST

URL: http://localhost:5000/login

Body (JSON):

json
{
    "email": "teste@email.com",
    "password": "senha123"
}
Resposta (Token JWT):

json
{
    "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
}
📂 Estrutura do Projeto
Versão Python
text
.
├── app.py             → Inicialização do Flask
├── controllers.py     → Lógica das rotas (register/login)
├── models.py          → Modelo do banco de dados (User)
├── utils.py           → Funções de segurança (hash, JWT)
├── requirements.txt   → Dependências
└── .env               → Variáveis de ambiente
Versão Node.js
text
.
├── server.js          → Servidor principal
├── models/User.js     → Modelo do MongoDB
├── routes/auth.js     → Rotas de autenticação
├── package.json       → Dependências
└── .env               → Variáveis de ambiente
🛠 Conceitos de Engenharia de Software
✅ SOLID → Separação de responsabilidades (MVC)
✅ Clean Code → Funções pequenas e nomes claros
✅ Segurança → Bcrypt (senhas) + JWT (tokens)
✅ Tratamento de Erros → Códigos HTTP semânticos (400, 401, 500)
✅ Variáveis de Ambiente → Dados sensíveis protegidos

🔜 Melhorias Futuras
🔹 Validação de e-mail (regex)
🔹 Confirmação por e-mail
🔹 Recuperação de senha
🔹 Logs de erro
🔹 Testes automatizados (pytest / Jest)

📝 Licença
MIT License © 2023 - Seu Nome

