# AI Photo Studio

Single-page app to upload a photo, pick an Indian fashion trend, and get an AI-edited image.

## Tech Stack
- Frontend: Angular
- Backend: FastAPI (Python)
- Orchestration: LangChain
- Image Generation: Replicate (SDXL or similar)
- Optional LLM: OpenAI via LangChain
- Docker: Dockerfiles + docker-compose

## Repo Layout
```
textai-saree-studio/
├── frontend/
├── backend/
├── docker-compose.yml
└── README.md
```

## Environment
Copy `backend/.env.example` to `backend/.env` and fill in values:
```
REPLICATE_API_TOKEN=your_replicate_token
OPENAI_API_KEY=optional_openai_key
OPENAI_MODEL=gpt-4o-mini
REPLICATE_MODEL_ID=stability-ai/sdxl
FRONTEND_ORIGIN=http://localhost:4200
```

## Backend (local)
```bash
python -m venv .venv
. .venv/Scripts/activate  # Windows PowerShell: .\.venv\Scripts\Activate.ps1
pip install -r backend/requirements.txt
uvicorn backend.main:app --reload --port 8000
```
Verify OpenAPI:
```bash
curl http://localhost:8000/openapi.json
```

## Frontend (local)
```bash
cd frontend
npm install
ng serve -o
```

## Docker
```bash
# Build and run both services
docker compose up --build
```

## Test the API
```bash
curl -X POST "http://localhost:8000/generate" \
  -H "accept: application/json" \
  -H "Content-Type: multipart/form-data" \
  -F "file=@/path/to/your/photo.jpg" \
  -F "trend=Modern Lehenga"
```

## Notes
- CORS is restricted to `FRONTEND_ORIGIN` (default `http://localhost:4200`).
- Temp files are cleaned after processing.
- If `OPENAI_API_KEY` is set, prompts are refined via LangChain. 