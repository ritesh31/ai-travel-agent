# AI Travel Agent — Frontend

This is a minimal Vite + React frontend that posts trip requests to the backend `/plan-trip` endpoint.

Quick start:

1. Install dependencies

```bash
cd ai-travel-agent-FE
npm install
```

2. Run the app (dev server)

```bash
npm run dev
```

By default Vite runs on port `3000`. The vite config proxies `/plan-trip` to `http://localhost:8000`.

If your backend runs on a different host/port, create a `.env` file with:

```
VITE_API_BASE=http://localhost:8000
```

Then restart the dev server.

Frontend files:

- `src/App.jsx` — main UI and POST to `/plan-trip`.
- `vite.config.mjs` — dev server proxy config.
