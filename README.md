# 🎬 YouTube Summarizer

API REST que resume vídeos do YouTube automaticamente usando **IA (Groq + LLaMA)**. Cole o ID ou a URL completa de qualquer vídeo e receba um resumo estruturado em segundos.

![FastAPI](https://img.shields.io/badge/FastAPI-0.136-009688?style=flat&logo=fastapi)
![Python](https://img.shields.io/badge/Python-3.11-3776AB?style=flat&logo=python)
![Groq](https://img.shields.io/badge/Groq-LLaMA_3.3-F55036?style=flat)
![License](https://img.shields.io/badge/License-MIT-green?style=flat)

---

## ✨ Funcionalidades

- 📝 Resume vídeos do YouTube via IA (Groq + LLaMA 3.3)
- 🔗 Aceita ID do vídeo **ou** URL completa do YouTube
- 💾 Histórico de resumos salvo no banco de dados (SQLite)
- 🎨 Interface moderna e responsiva com Tailwind CSS
- 📚 Documentação automática via Swagger UI (`/docs`)

---

## 🚀 Tecnologias

- [FastAPI](https://fastapi.tiangolo.com/) — framework web moderno e rápido
- [Groq](https://groq.com/) — inferência de IA ultrarrápida (gratuita)
- [LLaMA 3.3](https://groq.com/) — modelo de linguagem de última geração
- [youtube-transcript-api](https://github.com/jdepoix/youtube-transcript-api) — extração de legendas
- [SQLAlchemy](https://www.sqlalchemy.org/) — ORM para banco de dados
- [SQLite](https://www.sqlite.org/) — banco de dados local
- [Jinja2](https://jinja.palletsprojects.com/) — templates HTML
- [Tailwind CSS](https://tailwindcss.com/) — estilização moderna

---

## 📁 Estrutura do Projeto

```
youtube-summarizer/
├── app/
│   ├── main.py          # Entry point e configuração do FastAPI
│   ├── routes.py        # Endpoints da API
│   ├── summarizer.py    # Lógica de transcrição e resumo com IA
│   ├── database.py      # Conexão com SQLite
│   ├── models.py        # Modelo de dados (histórico)
│   └── templates/
│       └── index.html   # Interface web
├── .env                 # Variáveis de ambiente (não versionado)
├── .env.example         # Exemplo de variáveis de ambiente
├── .gitignore
├── requirements.txt
└── README.md
```

---

## ⚙️ Como rodar localmente

### Pré-requisitos

- Python 3.9+
- Chave de API gratuita do [Groq](https://console.groq.com/keys)

### 1. Clone o repositório

```bash
git clone https://github.com/Fe-xp7/youtube-summarizer.git
cd youtube-summarizer
```

### 2. Crie e ative o ambiente virtual

```bash
# Linux/Mac
python3 -m venv venv
source venv/bin/activate

# Windows
python -m venv venv
venv\Scripts\activate
```

### 3. Instale as dependências

```bash
pip install -r requirements.txt
```

### 4. Configure as variáveis de ambiente

```bash
cp .env.example .env
```

Edite o `.env`:

```env
GROQ_API_KEY=sua_chave_aqui
GROQ_MODEL=llama-3.3-70b-versatile
```

### 5. Rode a API

```bash
uvicorn app.main:app --reload
```

Acesse: `http://127.0.0.1:8000`

Documentação: `http://127.0.0.1:8000/docs`

---

## 📌 Endpoints

| Método | Rota | Descrição |
|--------|------|-----------|
| `GET` | `/` | Interface web |
| `POST` | `/summarize` | Gera resumo de um vídeo |
| `GET` | `/history` | Retorna histórico de resumos |

### Exemplo de requisição

```json
POST /summarize
{
  "video_id": "dQw4w9WgXcQ"
}
```

Também aceita URL completa:

```json
POST /summarize
{
  "video_id": "https://www.youtube.com/watch?v=dQw4w9WgXcQ"
}
```

### Resposta

```json
{
  "video_id": "dQw4w9WgXcQ",
  "summary": "1. Tema Principal: ...\n2. Pontos Principais: ...\n3. Conclusão: ..."
}
```

---

## ⚠️ Limitação conhecida em produção

A biblioteca `youtube-transcript-api` pode ter dificuldades ao rodar em servidores cloud (Render, AWS, etc.) porque o YouTube bloqueia requisições de IPs de provedores de nuvem.

**Solução recomendada para produção:**
- Utilizar a [YouTube Data API v3](https://developers.google.com/youtube/v3) oficial com chave do Google
- Ou configurar um proxy para contornar o bloqueio de IP

O projeto funciona perfeitamente em ambiente local.

---

## 🛠️ Possíveis melhorias futuras

- [ ] Integração com YouTube Data API v3 oficial
- [ ] Suporte a múltiplos idiomas no resumo
- [ ] Exportar resumo em PDF
- [ ] Autenticação de usuários
- [ ] Deploy com proxy para contornar bloqueio do YouTube

---

## 📄 Licença

MIT License — sinta-se livre para usar e modificar.

---

Desenvolvido por [Felipe Santos](https://github.com/Fe-xp7)
