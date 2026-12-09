# Flask backend for portfolio chatbot

## Local run
1) Create env:
- Copy `.env.example` to `.env` and set `OPENAI_API_KEY`.

2) Install + run:
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# Mac/Linux: source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

Health check: http://localhost:5000/api/health

## Notes
- Update knowledge in `../data/knowledge/*` (resume.txt, linkedin.txt, profile.json); see the README there for the editing rules
- Frontend calls `http://localhost:5000/api/chat` in local dev; update `CHAT_API_URL` in script.js for prod.
