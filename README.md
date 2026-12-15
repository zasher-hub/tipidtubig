# TipidTubig

A water-saving chatbot for Filipino households and student boarders.
**SDG 6: Clean Water and Sanitation.** Built on the DS314 starter.

## Features
Keyword retrieval from `knowledge/`, tools for daily use, monthly bill and leak loss, and conversation memory.

## Setup (Windows, Python 3.11 or 3.12)
```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
copy .env.example .env
.\.venv\Scripts\python.exe main.py
```
Skip the copy line if you already have `.env`. Put your `GEMINI_API_KEY` in it, then open http://127.0.0.1:8000/.

## Environment variables
`GEMINI_API_KEY` (required), `GEMINI_MODEL` (optional).

## Deploy on Render
Build: `pip install -r requirements.txt`
Start: `python -m uvicorn main:app --host 0.0.0.0 --port $PORT`
Set `GEMINI_API_KEY` and `PYTHON_VERSION` (a full 3.12 version number).

## Known limitations
- Keyword search misses synonyms and depends on English keywords.
- Estimates use assumed flow rates and a flat water rate.
- Memory keeps 10 recent messages and resets on restart.
- Cannot test water or say it is safe to drink.
- The knowledge base is small and partly based on news reports of agency advice.

## Links
GitHub: _add_  |  App: _add_
