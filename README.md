# Local AI Chatbot

A minimal full-stack chatbot application built with **FastAPI**, **Ollama**, and a local open-source language model.

The project includes:

- A FastAPI backend exposing a `/chat` endpoint
- A simple HTML/CSS/JavaScript frontend
- Local inference through Ollama
- An open-source model such as `qwen2.5:1.5b`

## Project Architecture

```text
User message
    ↓
Frontend interface
    ↓
FastAPI backend
    ↓
Ollama local API
    ↓
Open-source language model
    ↓
Assistant response
```

## Technologies Used

```text
Python
FastAPI
Uvicorn
Ollama
Qwen / Mistral / Llama open-source models
HTML
CSS
JavaScript
```


## Project Structure

```text

local-ai-chatbot/
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   ├── schemas.py
│   │   └── ollama_client.py
│   └── requirements.txt
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── app.js
├── screenshots/
├── .gitignore
└── README.md