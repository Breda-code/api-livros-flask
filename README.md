## 📚 API CRUD de Livros com Flask + SQLite

API REST desenvolvida em Python utilizando Flask e SQLite para praticar conceitos de backend e persistência de dados.

---

## 🚀 Tecnologias utilizadas

* Python 3
* Flask
* SQLite

---

## 📌 Funcionalidades

✔ Listar todos os livros
✔ Buscar livro por ID
✔ Adicionar novo livro
✔ Atualizar livro existente
✔ Excluir livro

---

## 🛠 Estrutura do Projeto

```
api-livros-flask/
│
├── app.py
├── requirements.txt
├── .gitignore
└── README.md
```

---

## ▶ Como executar o projeto

### 1️⃣ Clonar o repositório

```bash
git clone https://github.com/Breda-code/api-livros-flask.git
```

### 2️⃣ Entrar na pasta

```bash
cd api-livros-flask
```

### 3️⃣ Instalar dependências

```bash
pip install -r requirements.txt
```

### 4️⃣ Executar a aplicação

```bash
python app.py
```

A API será iniciada em:

```
http://localhost:5000
```

Método	Rota	Descrição
GET	/livros	Lista todos os livros
GET	/livros/{id}	Busca livro por ID
POST	/livros	Adiciona novo livro
PUT	/livros/{id}	Atualiza livro
DELETE	/livros/{id}	Remove livro

```

## Objetivo do projeto

```

Projeto desenvolvido para consolidar conhecimentos em:

* Estrutura de APIs REST
* Manipulação de banco de dados com SQLite
* Métodos HTTP
* Organização de backend com Flask

