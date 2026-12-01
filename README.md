# AI Career Copilot

An AI-powered career assistant that uses Retrieval-Augmented Generation (RAG) to provide personalized career guidance based on a user's resume.

## Features

- User registration and login with JWT authentication
- Resume upload and text extraction
- Semantic search using BGE-M3 embeddings
- Vector storage and retrieval using Qdrant
- AI-powered resume question answering using RAG
- Persistent chat conversations and message history
- Project Knowledge management APIs for storing and retrieving verified project information

## Tech Stack

**Backend:** Python, FastAPI, PostgreSQL, SQLAlchemy

**Frontend:** React, TypeScript, Vite

**AI & RAG:** Llama 3.2, Ollama, BGE-M3, Qdrant

**Tools:** Git, GitHub, Docker

## Project Structure

```text
ai-career-copilot/
├── backend/
│   └── app/
│       ├── auth/
│       ├── models/
│       ├── routes/
│       ├── schemas/
│       ├── services/
│       └── main.py
│
├── frontend/
│
└── README.md
```

## Project Status

Currently under development. New features and improvements are being added incrementally.

## Author

Akanksha Agre