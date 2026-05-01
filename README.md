# Airbnb Agent

This repository contains a Python package that constructs the agent, tools, and a runnable entrypoint.

Quick start

1. Create and activate a virtualenv:

```bash
python -m venv .venv
source .venv/Scripts/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

2. Set required environment variables (example):

```bash
set BASE_URL=http://localhost:8000/v1
set OPENAI_API_KEY=abc-123
```

3. Run the example prompt:

```bash
python -m airbnb_agent
```

Pushing to GitHub

If you want to publish this project, create a repository on GitHub (via the website or CLI) and push your local repo. Avoid committing secrets like API keys.
