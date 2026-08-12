# MemoryMate — Hindsight Hackathon Project

MemoryMate is a web-based AI-agent demonstration focused on persistent memory.

## Core flow

User → Agent → Hindsight Recall → LLM → Response → Hindsight Retain

## Current package status

This starter runs in DEMO MODE by default. It contains no API keys and does not
claim that the demo memories are live Hindsight data.

For the final hackathon submission, your team must replace the TODO sections in
`services/memory_service.py` with the actual Hindsight integration and replace
the LLM demo with the actual LLM provider used by your project.

## Pages

- `/` Chat
- `/memory` Memory Dashboard
- `/recall` Recall Explorer
- `/comparison` Before vs After

## Run on Windows

```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
python app.py
```

Open http://127.0.0.1:5000

## Before final submission

- Connect real Hindsight Retain and Recall.
- Connect the real LLM.
- Add real screenshots and measurements.
- Create `docs/architecture.png`.
- Update this README with real team/project details.
- Remove all secrets.
- Test the complete flow.
