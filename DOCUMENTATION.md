# Airbnb Agent — Documentation

Overview
--------

This repository contains a Python project that demonstrates how to wire an agent using `pydantic-ai`, attach Model Context Protocol (MCP) servers, and expose a minimal web UI backed by a FastAPI server.

Project layout
--------------

- `src/airbnb_agent/` — Python package with core code:
  - `agent.py` — builds the `pydantic-ai` agent, MCP servers, and helper tools.
  - `api.py` — FastAPI app exposing the UI and `/api/run` endpoint.
  - `ui/static/` — static frontend files (`index.html`, `main.js`, `styles.css`).
  - `__main__.py` — runs an example prompt via `python -m airbnb_agent`.
- `requirements.txt` — Python dependencies.
- `run_server.py` — convenience script to run the FastAPI app via Uvicorn.
- `README.md` — quick start and push instructions.
- `DOCUMENTATION.md` — this file.

Quick setup (Windows)
----------------------

1. Create and activate a virtual environment:

```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

2. Set environment variables (example values):

```powershell
setx BASE_URL "http://localhost:8000/v1"
setx OPENAI_API_KEY "abc-123"
# Then open a new terminal or `set` in current session for immediate use
```

Notes on external requirements
------------------------------
- The project can use a vLLM server or any OpenAI-compatible endpoint. Ensure a running endpoint and matching `BASE_URL`/`OPENAI_API_KEY`.
- The Airbnb MCP uses `npx @openbnb/mcp-server-airbnb` and requires Node.js/npm available on the system if the agent launches the MCP via `npx`.

Running the web UI locally
-------------------------

Start the FastAPI server with Uvicorn (from project root):

```powershell
python run_server.py
# or
uvicorn airbnb_agent.api:app --reload
```

Then open `http://127.0.0.1:8000/` in your browser. The frontend posts to `/api/run` to run prompts through the agent.

Running the example from CLI
----------------------------

You can run the sample prompt packaged in `__main__`:

```powershell
python -m airbnb_agent
```

This may start MCP servers (time server and the Airbnb server via `npx`) and will contact your configured model endpoint.

API
---

- `GET /` — serves the static UI page (HTML).
- `POST /api/run` — body: `{ "prompt": "..." }`. Returns `{ "output": "..." }`.

Development notes
-----------------
- The project is intentionally modular: core agent logic in `agent.py`, API in `api.py`, and static UI under `ui/static`.
- If you do not want the agent to spawn the `npx` Airbnb MCP, remove or comment out the `airbnb_server` entry in `build_mcp_servers()` in `src/airbnb_agent/agent.py`.
- The `pydantic-ai` components rely on the exact package versions installed. If you see runtime issues, try pinning versions in `requirements.txt`.

Testing & CI (suggested)
------------------------
- Add a small pytest suite that mocks network calls (MCP, Open-Meteo) and validates `build_agent()` builds without starting external processes.
- Add a GitHub Actions workflow to run linting and tests on pushes.

Pushing to GitHub
-----------------
To publish this project, create a repository on GitHub (via the website or CLI) and push your local repository. Do not commit secrets.

Security & privacy
------------------
- Do not commit secrets. Use environment variables or a secrets manager for `OPENAI_API_KEY`.
- When using third-party MCP servers or scraping tools, follow their robots.txt / terms. The example includes an `--ignore-robots-txt` flag for the Airbnb MCP; remove it if you prefer to comply strictly.

Next steps you might want me to take
-----------------------------------
- Add automated tests and a `pytest` config.
- Create a GitHub Actions CI workflow.
- Initialize git and push to a new GitHub repo for you.
