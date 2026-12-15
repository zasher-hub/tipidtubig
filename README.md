# TipidTubig

A water-saving chatbot for Filipino households and student boarders.
**SDG 6: Clean Water and Sanitation.** Built on the DS314 starter.

**Use case:** wasted water and hidden leaks raise bills. TipidTubig gives short water-saving advice and estimates in English, Filipino or Taglish.

## Features
Keyword retrieval from `knowledge/`, tools for daily use, monthly bill and leak loss, and conversation memory.

## Setup (Windows, Python 3.13)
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
Set `GEMINI_API_KEY` and `PYTHON_VERSION` (a full 3.13 version number, for example 3.13.15).

## Data sources
Short notes in `knowledge/`, no synthetic datasets: DENR tips reported by Manila Bulletin (2024), Maynilad tips reported by Inquirer (2014), and WHO and CDC water treatment guidance. Links are inside each file.

## Known limitations
- Keyword search misses synonyms and depends on English keywords.
- Estimates use assumed flow rates and a flat water rate.
- Memory keeps 10 recent messages and resets on restart.
- Cannot test water or say it is safe to drink.
- The knowledge base is small and partly based on news reports of agency advice.

## Links
GitHub: https://github.com/zasher-hub/tipidtubig  |  App: https://tipidtubig.onrender.com
