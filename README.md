# 🥷 NinjaFinance

Sistema de gestão financeira pessoal desenvolvido como projeto da disciplina **Programação para Internet**.

O NinjaFinance permite que usuários gerenciem contas, categorias, receitas, despesas e acompanhem sua situação financeira através de dashboards interativos, relatórios em PDF, exportação/importação de dados e registro de logs.

---

# 📋 Sobre o Projeto

O objetivo do NinjaFinance é fornecer uma plataforma simples e intuitiva para controle financeiro pessoal, permitindo ao usuário:

* Gerenciar múltiplas contas financeiras
* Organizar receitas e despesas por categorias
* Visualizar indicadores financeiros
* Gerar relatórios em PDF
* Exportar e importar dados em JSON
* Exportar logs em XML
* Anexar documentos às transações
* Acompanhar movimentações através de dashboards e gráficos

O sistema foi desenvolvido seguindo boas práticas de arquitetura em camadas utilizando Flask, MySQL e MongoDB.

---

# 🚀 Tecnologias Utilizadas

## Backend

* Python 3
* Flask
* JWT Authentication
* ReportLab
* PyMySQL

## Banco de Dados

### Banco Principal

* MySQL

### Banco de Logs

* MongoDB

## Frontend

* HTML5
* CSS3
* JavaScript
* Chart.js

## Ferramentas

* Git
* GitHub
* VS Code
* Insomnia

---

# 🏗 Arquitetura do Projeto

O projeto foi desenvolvido utilizando:

```text
MVC
+
Service Layer
+
DAO Pattern
+
Middlewares
```

Estrutura principal:

```text
app/
├── controllers/
├── dao/
├── services/
├── routes/
├── middlewares/
├── templates/
├── static/
├── database/
└── __init__.py
```

---

# 📂 Estrutura do Projeto

```text
NinjaFinance/
│
├── app/
│   ├── controllers/
│   ├── dao/
│   ├── services/
│   ├── routes/
│   ├── middlewares/
│   ├── templates/
│   ├── static/
│   └── database/
│
├── venv/
├── run.py
├── requirements.txt
└── README.md
```

---

# 🔐 Autenticação

O sistema utiliza autenticação baseada em JWT (JSON Web Token).

Fluxo:

```text
Login
↓
Geração do Token JWT
↓
Armazenamento no navegador
↓
Envio do token nas requisições protegidas
```

Exemplo de cabeçalho:

```http
Authorization: Bearer SEU_TOKEN
```

---

# 👤 Funcionalidades de Usuário

## Usuários

* Cadastro
* Consulta
* Atualização
* Exclusão

Endpoints:

```http
GET     /usuarios
GET     /usuarios/<id>
POST    /usuarios
PUT     /usuarios/<id>
DELETE  /usuarios/<id>
```

---

# 🏦 Gestão de Contas

Permite ao usuário gerenciar diferentes tipos de conta:

* Conta Corrente
* Poupança
* Dinheiro
* Investimento
* Outros

Funcionalidades:

* Cadastro
* Consulta
* Atualização
* Exclusão

Endpoints:

```http
GET     /contas
GET     /contas/<id>
POST    /contas
PUT     /contas/<id>
DELETE  /contas/<id>
```

---

# 🏷 Gestão de Categorias

Permite classificar receitas e despesas.

Exemplos:

* Alimentação
* Transporte
* Moradia
* Educação
* Salário
* Investimentos

Endpoints:

```http
GET     /categorias
GET     /categorias/<id>
POST    /categorias
PUT     /categorias/<id>
DELETE  /categorias/<id>
```

---

# 💰 Gestão de Transações

Permite o registro de movimentações financeiras.

Funcionalidades:

* Cadastro de receitas
* Cadastro de despesas
* Associação com contas
* Associação com categorias
* Controle de recorrência

Endpoints:

```http
GET     /transacoes
GET     /transacoes/<id>
POST    /transacoes
PUT     /transacoes/<id>
DELETE  /transacoes/<id>
```

---

# 📊 Dashboard Financeiro

O sistema possui um dashboard interativo contendo:

## Indicadores

* Saldo Total
* Total de Receitas
* Total de Despesas
* Quantidade de Transações

## Gráficos

### Gastos por Categoria

Gráfico de Pizza utilizando Chart.js.

### Receitas x Despesas

Gráfico de Barras utilizando Chart.js.

---

# 📄 Relatórios PDF

Permite gerar relatórios financeiros em PDF.

Informações apresentadas:

* Usuário
* Data de geração
* Saldo Total
* Total de Receitas
* Total de Despesas
* Quantidade de Transações

Endpoint:

```http
GET /relatorios/resumo-financeiro-pdf
```

---

# 📤 Exportação de Dados

Permite exportar informações em JSON.

Tabelas suportadas:

* Usuários
* Contas
* Categorias
* Transações

Endpoint:

```http
GET /exportar-json/<tabela>
```

---

# 📥 Importação de Dados

Permite importar registros a partir de arquivos JSON.

Endpoint:

```http
POST /importar-json/<tabela>
```

---

# 📝 Logs do Sistema

O sistema registra eventos em MongoDB.

Exemplos:

* Login
* Cadastro
* Atualização
* Exclusão
* Erros

---

# 📑 Exportação XML

Permite exportar os logs do sistema em formato XML.

Endpoint:

```http
GET /logs/exportar-xml
```

---

# 📎 Upload de Anexos

Permite associar documentos às transações.

Exemplos:

* Comprovantes
* Recibos
* Notas fiscais

Endpoint:

```http
POST /anexos/transacao/<id_transacao>
```

---

# 🎨 Interface Web

## Login

```text
/login-page
```

## Dashboard

```text
/dashboard-page
```

## Transações

```text
/transacoes-page
```

## Cadastros

```text
/cadastros-page
```

---

# 🗄 Banco de Dados

## MySQL

Principais tabelas:

```text
usuarios
contas
categorias
transacoes
anexos_transacao
```

## MongoDB

Coleção:

```text
logs
```

---

# ⚙️ Como Executar o Projeto

## 1. Clonar o Repositório

```bash
git clone https://github.com/SEU-USUARIO/NinjaFinance.git
```

## 2. Entrar na Pasta

```bash
cd NinjaFinance
```

## 3. Criar Ambiente Virtual

```bash
python -m venv venv
```

## 4. Ativar Ambiente Virtual

### Windows

```bash
venv\Scripts\activate
```

### Mac/Linux

```bash
source venv/bin/activate
```

## 5. Instalar Dependências

```bash
pip install -r requirements.txt
```

## 6. Configurar Variáveis de Ambiente

Criar arquivo `.env`:

```env
MYSQL_HOST=localhost
MYSQL_USER=root
MYSQL_PASSWORD=senha
MYSQL_DATABASE=ninjafinance_db

MONGO_URI=mongodb://localhost:27017

JWT_SECRET_KEY=seu_segredo
```

## 7. Executar Aplicação

```bash
python run.py
```

---

# 📚 Conceitos Aplicados

* Programação Orientada a Objetos
* MVC
* DAO Pattern
* Service Layer
* REST API
* JWT Authentication
* CRUD
* Middleware
* JSON
* XML
* Upload de Arquivos
* Relatórios PDF
* MongoDB
* MySQL
* Frontend Integrado com API

---

# 👨‍💻 Autor

**Caio Toscano**

Engenharia de Computação – UNIVAP

Projeto desenvolvido para a disciplina de Programação para Internet.

---

# 📜 Licença

Projeto acadêmico desenvolvido para fins educacionais.
Todos os direitos reservados ao autor.
