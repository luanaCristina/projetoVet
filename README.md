# 🐾 Sistema de Gestão — Clínica Veterinária e Petshop

Sistema web completo desenvolvido com **Python (Flask)**, **HTML/CSS** e **MySQL na nuvem (Aiven)**.

---

## 📐 PARTE 1: ARQUITETURA E BANCO DE DADOS

### Diagrama Entidade-Relacionamento (DER) — Mermaid

```mermaid
erDiagram
    CLIENTE ||--o{ PET : "possui"
    CLIENTE ||--o{ CONSULTA : "agenda"
    PET ||--o{ CONSULTA : "recebe"
    VETERINARIO ||--o{ CONSULTA : "realiza"

    CLIENTE {
        INT id PK "AUTO_INCREMENT"
        VARCHAR nome "NOT NULL, até 150 caracteres"
        VARCHAR telefone "até 20 caracteres"
        VARCHAR email "até 150 caracteres"
    }

    VETERINARIO {
        INT id PK "AUTO_INCREMENT"
        VARCHAR nome "NOT NULL, até 150 caracteres"
        VARCHAR crmv "NOT NULL, até 20 caracteres"
    }

    PET {
        INT id PK "AUTO_INCREMENT"
        VARCHAR nome "NOT NULL, até 100 caracteres"
        VARCHAR especie "NOT NULL, até 50 caracteres"
        VARCHAR raca "até 80 caracteres"
        INT cliente_id FK "referencia cliente.id"
    }

    CONSULTA {
        INT id PK "AUTO_INCREMENT"
        DATETIME data_consulta "NOT NULL"
        TEXT diagnostico "sem limite prático"
        INT cliente_id FK "referencia cliente.id"
        INT pet_id FK "referencia pet.id"
        INT veterinario_id FK "referencia veterinario.id"
    }
```

### Relacionamentos

| De           | Para      | Tipo   | Regra                           |
|-------------|-----------|--------|----------------------------------|
| Cliente     | Pet       | 1:N    | Um cliente pode ter vários pets |
| Cliente     | Consulta  | 1:N    | Um cliente pode ter várias consultas |
| Pet         | Consulta  | 1:N    | Um pet pode ter várias consultas |
| Veterinário | Consulta  | 1:N    | Um veterinário atende várias consultas |

### Integridade Referencial

Todas as chaves estrangeiras usam `ON DELETE CASCADE`: ao excluir um cliente, todos os seus pets e consultas são removidos automaticamente.

---

## 📁 Estrutura de Arquivos

```
projetoVet/
├── app.py                  # Aplicação Flask (rotas, CRUD, conexão)
├── requirements.txt        # Dependências Python
├── Procfile                # Configuração para Render/Gunicorn
├── .env.example            # Modelo de variáveis de ambiente
├── .gitignore              # Arquivos ignorados pelo Git
├── schema.sql              # Script DDL completo
├── README.md               # Este guia
└── templates/
    ├── base.html           # Layout base (CSS + navegação)
    ├── index.html          # Painel inicial
    ├── clientes.html       # CRUD de clientes
    ├── veterinarios.html   # CRUD de veterinários
    ├── pets.html           # CRUD de pets
    ├── consultas.html      # Agendamento de consultas
    └── relatorios.html     # Relatório com INNER JOIN
```

### 📄 Tabela Descritiva dos Arquivos Gerados

| Arquivo | Tecnologia | Função |
|---------|-----------|--------|
| `app.py` | Python / Flask | Aplicação principal com conexão ao Aiven, rota `/setup-db` para criação automática de tabelas, CRUD completo das 4 entidades e relatório com INNER JOIN |
| `schema.sql` | SQL (MySQL) | Script DDL com CREATE TABLE, PRIMARY KEY, FOREIGN KEY e ON DELETE CASCADE |
| `requirements.txt` | pip | Lista de dependências: Flask, mysql-connector-python, gunicorn, python-dotenv |
| `Procfile` | Render/Heroku | Configuração de inicialização do servidor web com Gunicorn |
| `.env.example` | dotenv | Modelo com as variáveis de ambiente necessárias para conexão ao banco |
| `.gitignore` | Git | Impede que arquivos sensíveis (`.env`, `venv/`, `__pycache__/`) sejam versionados |
| `templates/base.html` | HTML / CSS / Jinja2 | Layout base responsivo com CSS embutido, barra de navegação e sistema de alertas (Flash Messages) |
| `templates/index.html` | HTML / Jinja2 | Painel inicial com cards informativos e botão para inicializar o banco de dados |
| `templates/clientes.html` | HTML / Jinja2 | Formulário de cadastro e tabela de listagem de clientes com botão de exclusão |
| `templates/veterinarios.html` | HTML / Jinja2 | Formulário de cadastro e tabela de listagem de veterinários |
| `templates/pets.html` | HTML / Jinja2 | Formulário com select dinâmico (tutor) e tabela de listagem com JOIN |
| `templates/consultas.html` | HTML / Jinja2 | Formulário de agendamento com selects dinâmicos (cliente, pet, veterinário) e listagem |
| `templates/relatorios.html` | HTML / Jinja2 | Tabela de relatório completo com dados de 4 tabelas via INNER JOIN |

---

## 🚀 PARTE 2: COMO EXECUTAR O PROJETO

### Pré-requisitos

- Python 3.10+ instalado ([download](https://www.python.org/downloads/))
- pip (gerenciador de pacotes do Python — já vem com o Python)
- Conta gratuita no [Aiven](https://aiven.io) para o MySQL na nuvem
- Git + conta no GitHub

---

### 🖥️ Opção A: Rodar no Computador Local

```bash
# 1. Clone o repositório
git clone https://github.com/seu-usuario/projetoVet.git
cd projetoVet

# 2. Crie o ambiente virtual
python -m venv venv

# 3. Ative o ambiente virtual
# No Linux / Mac:
source venv/bin/activate
# No Windows (CMD):
venv\Scripts\activate
# No Windows (PowerShell):
venv\Scripts\Activate.ps1

# 4. Instale as dependências
pip install -r requirements.txt

# 5. Crie o arquivo .env a partir do modelo
cp .env.example .env
# No Windows: copy .env.example .env

# 6. Edite o arquivo .env com os dados da sua conta Aiven
# (veja a seção "Configuração no Aiven" mais abaixo)

# 7. Execute a aplicação
python app.py
```

✅ Acesse **http://localhost:5000** no navegador.  
✅ Na página inicial, clique em **⚙️ Inicializar Banco de Dados** para criar as tabelas.

---

### ☁️ Opção B: Rodar no GitHub Codespaces (sem instalar nada)

1. Suba o projeto para um repositório no GitHub.
2. No repositório, clique em **Code → Codespaces → Create codespace on main**.
3. Aguarde o ambiente carregar (leva ~1 min).
4. No terminal integrado do Codespace, execute:

```bash
# Instalar dependências
pip install -r requirements.txt

# Definir variáveis de ambiente (substitua pelos seus dados do Aiven)
export DB_HOST="seu-host.aivencloud.com"
export DB_PORT="12345"
export DB_USER="avnadmin"
export DB_PASSWORD="sua_senha_aqui"
export DB_NAME="defaultdb"
export SECRET_KEY="qualquer_texto_seguro"

# Rodar a aplicação
python app.py
```

5. O Codespace detectará a porta 5000 e mostrará um popup — clique em **Open in Browser**.
6. Clique em **⚙️ Inicializar Banco de Dados** na página inicial.

---

### 🔄 Resumo dos Comandos Principais

| Ação | Comando |
|------|---------|
| Criar ambiente virtual | `python -m venv venv` |
| Ativar ambiente (Linux/Mac) | `source venv/bin/activate` |
| Ativar ambiente (Windows) | `venv\Scripts\activate` |
| Instalar dependências | `pip install -r requirements.txt` |
| Rodar o servidor local | `python app.py` |
| Rodar com Gunicorn (produção) | `gunicorn app:app` |
| Parar o servidor | `Ctrl + C` no terminal |

---

### ⚠️ Problemas Comuns

| Problema | Solução |
|----------|---------|
| `ModuleNotFoundError: No module named 'flask'` | Verifique se o ambiente virtual está ativado e rode `pip install -r requirements.txt` |
| `Access denied for user` | Confirme se as variáveis `DB_USER` e `DB_PASSWORD` no `.env` estão corretas |
| `Can't connect to MySQL server` | Verifique `DB_HOST` e `DB_PORT`. O Aiven pode levar alguns minutos para ativar o serviço |
| `ssl.SSLError` | O Aiven exige SSL. Se estiver usando MySQL local para testes, mude `ssl_disabled=True` no `app.py` |
| Porta 5000 já em uso | Mude a porta: `export PORT=5001` antes de rodar, ou pare o processo que está usando a 5000 |

---

## 📘 PARTE 3: GUIA PASSO A PASSO PARA ALUNOS

### 1️⃣ Criando uma Conta e Configurando o Aiven (MySQL na Nuvem)

> 🔗 **Link direto**: [https://console.aiven.io/signup](https://console.aiven.io/signup)

#### Passo 1 — Criar a conta

1. Acesse [https://aiven.io](https://aiven.io) e clique em **"Get Started Free"** (canto superior direito).
2. Crie a conta usando:
   - **E-mail + senha**, ou
   - **Login com Google** (mais rápido para alunos), ou
   - **Login com GitHub**
3. Confirme o e-mail se solicitado.
4. No primeiro acesso, o Aiven pode pedir para criar uma **organização** — dê qualquer nome (ex: `minha-escola`).

#### Passo 2 — Criar o serviço MySQL

1. No painel, clique em **"+ Create service"** (botão azul).
2. Selecione o tipo de serviço: **MySQL**.
3. Escolha o provedor de nuvem: **Google Cloud**, **AWS** ou **Azure** (qualquer um funciona).
4. Escolha a região mais próxima (ex: `google-southamerica-east1` para São Paulo).
5. Selecione o plano: **Hobbyist** (gratuito — inclui 1 banco, ideal para aprendizado).
6. Dê um nome ao serviço (ex: `mysql-vetclinic`) e clique em **"Create service"**.
7. ⏳ Aguarde 2-3 minutos até o status mudar de *Rebuilding* para **Running** (bolinha verde).

#### Passo 3 — Obter os dados de conexão

1. Clique no serviço MySQL que você criou.
2. Na aba **Overview**, localize a seção **Connection information**.
3. Copie os seguintes dados:

| Variável no `.env` | Campo no painel Aiven | Exemplo |
|--------------------|-----------------------|---------|
| `DB_HOST` | **Host** | `mysql-vetclinic-minha-escola.g.aivencloud.com` |
| `DB_PORT` | **Port** | `12345` |
| `DB_USER` | **User** | `avnadmin` |
| `DB_PASSWORD` | **Password** (clique no 👁️ para revelar) | `AVNS_xxxxxxxxxxxxxx` |
| `DB_NAME` | **Database** | `defaultdb` |

> 💡 **Dica**: Você pode clicar em **"Copy"** ao lado de cada campo para copiar o valor automaticamente.

#### Passo 4 — Testar a conexão (opcional)

No painel do Aiven, vá na aba **Databases** para verificar se o banco `defaultdb` existe. Você também pode usar a aba **Query Editor** para executar SQL diretamente no navegador.

---

### 🐍 O que é o Flask? (Contexto para os alunos)

> 🔗 **Documentação oficial**: [https://flask.palletsprojects.com/](https://flask.palletsprojects.com/)  
> 🔗 **Instalação**: [https://pypi.org/project/Flask/](https://pypi.org/project/Flask/)

**Flask** é um micro-framework web para Python. Ele permite criar aplicações web (sites, APIs, sistemas) de forma simples e rápida.

#### Por que usamos Flask neste projeto?

| Característica | Explicação |
|---------------|------------|
| **Leve e simples** | Poucas linhas de código para criar uma rota funcional |
| **Fácil de aprender** | Ideal para quem está começando com desenvolvimento web |
| **Sem regras rígidas** | Você organiza o projeto como preferir |
| **Integra com qualquer banco** | MySQL, PostgreSQL, SQLite, MongoDB... |
| **Jinja2 (templates)** | Motor de templates que permite usar Python dentro do HTML |

#### Como o Flask funciona neste projeto?

```
Navegador do Aluno → Faz requisição HTTP (GET/POST)
       ↓
Flask (app.py) → Recebe a requisição e identifica a rota
       ↓
Python executa → Conecta ao MySQL, faz a query SQL
       ↓
Template HTML → Flask renderiza o HTML com os dados
       ↓
Resposta → Página HTML é enviada de volta ao navegador
```

#### Instalação do Flask (já incluída no requirements.txt)

```bash
# Instalar individualmente (não precisa se usar requirements.txt)
pip install Flask

# Verificar se instalou corretamente
python -c "import flask; print(flask.__version__)"
```

#### Links úteis para estudar Flask

| Recurso | Link |
|---------|------|
| Documentação oficial (EN) | [https://flask.palletsprojects.com/](https://flask.palletsprojects.com/) |
| Tutorial Quickstart | [https://flask.palletsprojects.com/en/stable/quickstart/](https://flask.palletsprojects.com/en/stable/quickstart/) |
| Flask no PyPI | [https://pypi.org/project/Flask/](https://pypi.org/project/Flask/) |
| Repositório GitHub | [https://github.com/pallets/flask](https://github.com/pallets/flask) |
| Jinja2 (templates) | [https://jinja.palletsprojects.com/](https://jinja.palletsprojects.com/) |
| mysql-connector-python | [https://pypi.org/project/mysql-connector-python/](https://pypi.org/project/mysql-connector-python/) |
| Gunicorn (servidor produção) | [https://gunicorn.org/](https://gunicorn.org/) |
| python-dotenv | [https://pypi.org/project/python-dotenv/](https://pypi.org/project/python-dotenv/) |

---

### 🔗 Links das Plataformas utilizadas no Projeto

| Plataforma | Uso no Projeto | Link |
|-----------|---------------|------|
| **Aiven** | Banco MySQL na nuvem | [https://aiven.io](https://aiven.io) |
| **GitHub** | Hospedagem do código-fonte | [https://github.com](https://github.com) |
| **GitHub Codespaces** | Ambiente de desenvolvimento na nuvem | [https://github.com/codespaces](https://github.com/codespaces) |
| **Render** | Deploy gratuito da aplicação web | [https://render.com](https://render.com) |
| **PythonAnywhere** | Alternativa de deploy Python | [https://www.pythonanywhere.com](https://www.pythonanywhere.com) |
| **Python** | Linguagem de programação | [https://www.python.org](https://www.python.org) |
| **Flask** | Framework web | [https://flask.palletsprojects.com](https://flask.palletsprojects.com) |

---

### 2️⃣ Execução no GitHub Codespaces

1. Suba o projeto para um repositório no GitHub.
2. No repositório, clique em **Code → Codespaces → Create codespace on main**.
3. No terminal do Codespace, execute:

```bash
# Instalar dependências
pip install -r requirements.txt

# Definir variáveis de ambiente temporárias
export DB_HOST="seu-host.aivencloud.com"
export DB_PORT="12345"
export DB_USER="avnadmin"
export DB_PASSWORD="sua_senha"
export DB_NAME="defaultdb"
export SECRET_KEY="minha_chave_secreta"

# Executar a aplicação
python app.py
```

4. O Codespace abrirá automaticamente a porta 5000. Clique em "Open in Browser".
5. Na página inicial, clique em **⚙️ Inicializar Banco de Dados** para criar as tabelas.

---

### 3️⃣ Deploy Online (Render)

1. Acesse [https://render.com](https://render.com) e conecte seu GitHub.
2. Clique em **New → Web Service**.
3. Selecione o repositório do projeto.
4. Configure:
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn app:app`
5. Em **Environment Variables**, adicione cada variável:
   - `DB_HOST`, `DB_PORT`, `DB_USER`, `DB_PASSWORD`, `DB_NAME`, `SECRET_KEY`
6. Clique em **Deploy**. Aguarde a build finalizar.
7. Acesse a URL fornecida pelo Render e inicialize o banco.

> **Alternativa: PythonAnywhere**
> 1. Suba o código para PythonAnywhere via Git.
> 2. Crie um Web App com Flask.
> 3. Configure as variáveis no arquivo `.env` ou no painel WSGI.

---

### 4️⃣ Explicação Teórica dos Conceitos

#### 📊 Tipos de Dados MySQL usados no projeto

| Tipo        | Descrição                          | Capacidade Mín.     | Capacidade Máx.           | Usado em            |
|------------|-------------------------------------|---------------------|---------------------------|---------------------|
| `INT`      | Número inteiro                      | -2.147.483.648      | 2.147.483.647             | IDs (chaves)        |
| `VARCHAR(n)` | Texto variável até n caracteres   | 0 caracteres        | Até 65.535 bytes total    | Nome, email, CRMV   |
| `DATETIME` | Data e hora completa                | 1000-01-01 00:00:00 | 9999-12-31 23:59:59       | Data da consulta    |
| `TEXT`     | Texto longo sem limite definido     | 0 caracteres        | 65.535 caracteres (~64KB) | Diagnóstico         |

#### 🔑 Dicionário de Comandos SQL

| Comando / Conceito       | Significado                                                                          |
|--------------------------|--------------------------------------------------------------------------------------|
| `CREATE TABLE`           | Cria uma nova tabela no banco de dados                                               |
| `PRIMARY KEY`            | Define a coluna como identificador único de cada registro (não repete, não é nulo)   |
| `AUTO_INCREMENT`         | O banco gera automaticamente o próximo número sequencial                             |
| `FOREIGN KEY`            | Cria um vínculo entre duas tabelas (garante que o ID referenciado exista)             |
| `ON DELETE CASCADE`      | Ao deletar o registro pai, todos os filhos vinculados são deletados automaticamente  |
| `NOT NULL`               | O campo é obrigatório — não aceita valor vazio                                       |
| `INSERT INTO`            | Insere um novo registro na tabela                                                    |
| `SELECT`                 | Consulta/recupera dados de uma ou mais tabelas                                       |
| `INNER JOIN`             | Combina registros de duas tabelas onde há correspondência nas chaves                 |
| `DELETE FROM`            | Remove registros de uma tabela                                                       |
| `ORDER BY`              | Ordena os resultados (ASC = crescente, DESC = decrescente)                            |

#### 🐍 Dicionário de Trechos Python/Flask

| Trecho                       | Significado                                                                      |
|------------------------------|----------------------------------------------------------------------------------|
| `@app.route('/rota')`        | Decorador que vincula uma URL a uma função Python                                |
| `methods=['GET', 'POST']`    | Define quais métodos HTTP a rota aceita (GET=ler, POST=enviar dados)             |
| `request.form['campo']`      | Captura o valor digitado pelo usuário no formulário HTML                          |
| `cursor = conn.cursor()`     | Cria um "ponteiro" para executar comandos SQL no banco                           |
| `cursor.execute(sql, params)` | Executa um comando SQL com parâmetros seguros (previne SQL Injection)            |
| `conn.commit()`              | Confirma/salva as alterações feitas no banco de dados                            |
| `cursor.fetchall()`          | Retorna todos os resultados de um SELECT como lista de dicionários               |
| `render_template('x.html')`  | Renderiza um arquivo HTML e envia como resposta ao navegador                     |
| `redirect(url_for('func'))`  | Redireciona o usuário para outra rota após uma ação                              |
| `flash('msg', 'tipo')`       | Envia uma mensagem temporária para ser exibida na próxima página carregada       |
| `get_flashed_messages()`     | No template, recupera as mensagens flash para exibir como alertas visuais        |
| `os.getenv('VARIAVEL')`      | Lê uma variável de ambiente (configuração externa, sem expor senhas no código)   |

---

## 🔗 Consulta SQL do Relatório (INNER JOIN com 4 tabelas)

```sql
SELECT
    consulta.id AS consulta_id,
    consulta.data_consulta,
    consulta.diagnostico,
    cliente.nome AS nome_cliente,
    cliente.telefone AS telefone_cliente,
    pet.nome AS nome_pet,
    pet.especie,
    pet.raca,
    veterinario.nome AS nome_veterinario,
    veterinario.crmv
FROM consulta
INNER JOIN cliente ON consulta.cliente_id = cliente.id
INNER JOIN pet ON consulta.pet_id = pet.id
INNER JOIN veterinario ON consulta.veterinario_id = veterinario.id
ORDER BY consulta.data_consulta DESC;
```

**Explicação**: Esta query combina dados de 4 tabelas usando `INNER JOIN`. Somente registros que possuem correspondência em **todas** as tabelas são retornados. Isso garante que o relatório mostra apenas consultas com cliente, pet e veterinário válidos.

---

## 📝 Licença

Projeto educacional — livre para uso em sala de aula.
