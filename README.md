# Wellness RAG Micro-App "Ask Me Anything About Yoga"

## Overview
This is a full-stack AI micro-product designed to answer yoga and wellness-related queries using a **Retrieval-Augmented Generation (RAG)** pipeline. It utilizes **Google Gemini 2.5 Flash** for generation and enforces strict safety protocols for sensitive health topics.

## Features
- **RAG Pipeline**: 
    - Ingests yoga articles.
    - chunks and embeds text using `sentence-transformers`.
    - Retrieves context using **FAISS** (or in-memory fallback).
    - Cites sources by title.
- **Safety First**:
    - **Red Warning Blocks**: Triggers for queries mentioning pregnancy or medical conditions.
    - **Refusal**: Blocks requests for medical prescriptions or emergency help.
- **Feedback**: Users can rate answers (👍 / 👎).
- **Tech Stack**:
    - **Backend**: Python FastAPI
    - **Frontend**: React (Vite)
    - **Database**: MongoDB (Logging & Feedback)
    - **Vector Store**: FAISS
    - **AI Model**: Google Gemini 2.5 Flash

## Project Structure
```
/backend
    /app
        /api        # Routes (Chat, Admin, Feedback)
        /core       # Config
        /models     # Pydantic Schemas
        /services   # RAG, LLM, Safety Logic
    requirements.txt
    .env.example    # Template for environment variables
/frontend
    /src            # React Source Code
    package.json
/scripts
    seed_data.py    # Script to populate knowledge base
    verify_track_b.py # Verification script
```

## Setup Instructions

### 1. Prerequisites
- Python 3.10+
- Node.js & npm
- MongoDB (running locally or cloud connection string)
- Google Gemini API Key

### 2. Backend Setup
1. Navigate to `backend`:
   ```bash
   cd backend
   ```
2. Create virtual environment and install dependencies:
   ```bash
   python -m venv venv
   source venv/bin/activate  # Windows: .\venv\Scripts\activate
   pip install -r requirements.txt
   ```
3. Set up Environment Variables:
   - Copy `.env.example` to `.env`:
     ```bash
     cp .env.example .env
     ```
   - Edit `.env` and add your `GEMINI_API_KEY`.

4. Run the Server:
   ```bash
   uvicorn app.main:app --reload --port 8000
   ```

### 3. Frontend Setup
1. Navigate to `frontend`:
   ```bash
   cd ../frontend
   ```
2. Install dependencies:
   ```bash
   npm install
   ```
3. Run the Development Server:
   ```bash
   npm run dev
   ```
4. Open the app at `http://localhost:5173`.

### 4. Seed Data
Populate the app with knowledge:
```bash
cd ..
python scripts/seed_data.py
```

## Architecture & RAG Choices
- **Chunking**: Fixed size (500 chars) with overlap (50 chars) to maintain context.
- **Embeddings**: `all-MiniLM-L6-v2` for efficient local embedding generation.
- **Retrieval**: Top-3 chunks are retrieved based on cosine similarity and fed to the LLM.
- **Safety**: A two-stage safety check (Pre-retrieval keyword/regex + Post-generation) ensures no harmful content is generated.

## License
MIT
