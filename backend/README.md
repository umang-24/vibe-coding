# AIDLC Backend

## Setup

1. **Create Virtual Environment**:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

2. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   # Or manually:
   pip install fastapi uvicorn langgraph langchain langchain-openai pydantic python-dotenv
   ```

3. **Environment Setup**:
   - Rename `.env.example` to `.env` (if applicable) or create `.env` with:
     ```
     OPENAI_API_KEY=your_key
     ```

## Running

```bash
python run.py
```

The API will be available at `http://localhost:8000`.
Docs at `http://localhost:8000/docs`.
