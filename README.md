# Local AI Chatbot with FastAPI and Phi-3

A minimal full-stack chatbot application built with **FastAPI**, a simple **HTML/CSS/JavaScript frontend**, and **Microsoft Phi-3 Mini Instruct** loaded locally through **Hugging Face Transformers**.

The project includes:

* A FastAPI backend exposing a `/chat` endpoint
* A simple HTML/CSS/JavaScript frontend
* Local inference using Hugging Face Transformers
* GPU acceleration with PyTorch and CUDA when available
* The open-source model `microsoft/Phi-3-mini-4k-instruct`

## Project Architecture

```text
User message
    ↓
Frontend interface
    ↓
FastAPI backend
    ↓
Hugging Face Transformers
    ↓
Microsoft Phi-3 Mini Instruct
    ↓
Assistant response
```

## Technologies Used

```text
Python
FastAPI
Uvicorn
PyTorch
CUDA
Hugging Face Transformers
Microsoft Phi-3 Mini Instruct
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
│   │   └── hf_phi3_client.py
│   └── requirements.txt
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── app.js
├── screenshots/
├── .gitignore
└── README.md
```

## Model

This project uses:

```text
microsoft/Phi-3-mini-4k-instruct
```

The model is loaded locally through Hugging Face Transformers.

On the first run, the model weights are downloaded automatically from Hugging Face and stored in the local Hugging Face cache.

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/SaaBoui/local-ai-chatbot.git
cd local-ai-chatbot
```

### 2. Create and activate a virtual environment

```bash
cd backend
python -m venv .venv
```

On Windows PowerShell:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

## Running the Backend

From the `backend` directory:

```bash
python -m uvicorn app.main:app --reload
```

The API will be available at:

```text
http://127.0.0.1:8000
```

Interactive API documentation:

```text
http://127.0.0.1:8000/docs
```

## API Endpoint

### POST `/chat`

Request body:

```json
{
  "message": "Hello, who are you?"
}
```

Response example:

```json
{
  "reply": "I am Phi, an AI developed by Microsoft, here to assist you with your queries."
}
```

## Running the Frontend

Open the following file in a browser:

```text
frontend/index.html
```

The frontend sends user messages to the FastAPI backend and displays the generated response.

## Notes

* The model may take some time to download on the first run.
* A CUDA-compatible NVIDIA GPU is recommended for faster inference.
* The model weights are not stored in this repository.
* The Python virtual environment is not included in the repository.

## Possible Improvements

* Add conversation memory
* Add streaming responses
* Add authentication
* Improve frontend design
* Add Docker support
* Add unit tests
* Add deployment instructions

## Author

Saad Bouita
