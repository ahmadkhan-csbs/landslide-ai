# Landslide AI

A research dashboard for exploring rainfall and terrain across 53 locations in Northeast India. Switch between weather observations and a seasonal simulation to see how the screening results change.

[Open the dashboard](https://landslide-ai-tau.vercel.app/) · [Dashboard source](dashboard/src) · [FastAPI backend](backend/app.py) · [Pipeline tests](tests/test_pipeline.py)

> **Prototype for demonstration and research.** The map does not issue official warnings. Missing or delayed data does not mean an area is safe. Follow local authorities for evacuation and travel guidance.

## Explore

1. Open the map and choose a region in **Risk Screening**.
2. Select **Monsoon Sim** to explore a seasonal example or **Live Data** to request weather data. Both modes need a running API.
3. Compare map markers with the alerts and analytics views. The report form is for demonstrations. Avoid entering personal details.

## Run locally

### 1. Setup Backend (Python)
```bash
# Clone the repository
git clone https://github.com/ahmadkhan-csbs/landslide-ai.git
cd landslide-ai

# Create and activate a virtual environment
python -m venv .venv
# Windows: .\.venv\Scripts\Activate.ps1
# Mac/Linux: source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Start the FastAPI backend
python -m uvicorn backend.app:app --reload --host 127.0.0.1 --port 8000
```

### 2. Start the dashboard

From the repository root in a second terminal, use Node.js 20.9 or newer.

```sh
cd dashboard
npm ci
npm run dev
```

Open <http://localhost:3000/>. To point the dashboard directly at the local backend, set `NEXT_PUBLIC_API_URL=http://127.0.0.1:8000` in `dashboard/.env.local` before starting Next.js.

## Check the data connection

Open [FastAPI docs](http://127.0.0.1:8000/docs) or request [simulation data](http://127.0.0.1:8000/alerts?use_live=false). The backend serves `/alerts` directly. The dashboard can also proxy requests through `/api/alerts`.

Live weather requests can take longer than a simulated run. If map tiles are unavailable, try another base layer. The tile provider and the screening API are separate services.
