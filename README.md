# FLARENAMIC — Control Center
## Aplicação de Gestão Empresarial

---

## 🚀 COMO CORRER NO VS CODE

### 1. Instalar dependências
Abrir o terminal no VS Code (Ctrl + `) e correr:
```
pip install flask
```

### 2. Correr a aplicação
```
python app.py
```

### 3. Abrir no browser
```
http://localhost:5000
```

---

## 📁 ESTRUTURA DO PROJETO

```
flarenamic/
│
├── app.py              ← Servidor Flask (rotas e API)
├── data.py             ← Dados da aplicação (futuro: base de dados)
├── requirements.txt    ← Dependências Python
│
├── templates/
│   └── index.html      ← Interface principal (HTML + CSS + JS)
│
└── static/
    ├── img/
    │   └── logo.jpg    ← Logo da Flarenamic
    ├── css/            ← (para futuro CSS externo)
    └── js/             ← (para futuro JS externo)
```

---

## 🔌 API ENDPOINTS

| Método | URL                    | Descrição              |
|--------|------------------------|------------------------|
| GET    | /api/stats             | Estatísticas gerais    |
| GET    | /api/projetos          | Lista de projetos      |
| POST   | /api/projetos          | Criar projeto          |
| PUT    | /api/projetos/<id>     | Atualizar projeto      |
| DELETE | /api/projetos/<id>     | Eliminar projeto       |
| GET    | /api/clientes          | Lista de clientes      |
| POST   | /api/clientes          | Criar cliente          |
| GET    | /api/oportunidades     | Pipeline CRM           |
| GET    | /api/eventos           | Eventos e formações    |
| GET    | /api/stock             | Stock de materiais     |
| POST   | /api/stock             | Adicionar item         |
| PUT    | /api/stock/<id>        | Atualizar item         |
| DELETE | /api/stock/<id>        | Remover item           |

---

## 📋 MÓDULOS

- ✅ Dashboard — Estatísticas e visão geral
- ✅ CRM — Pipeline de oportunidades
- ✅ Eventos — Agenda e formações
- ✅ Stock — Gestão de materiais
- 🔜 Projetos — Gestão completa
- 🔜 Clientes — CRM industrial
- 🔜 Equipa — Recursos humanos
- 🔜 Financeiro — Faturas e rentabilidade

---

## 🗺️ PRÓXIMOS PASSOS

1. **Base de dados** → Ligar ao Supabase (PostgreSQL)
2. **Login** → Autenticação de utilizadores
3. **Faturas** → Leitura e análise de PDFs
4. **Hosting** → Publicar no servidor Webtuga
