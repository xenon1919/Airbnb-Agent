from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from .agent import run_prompt

app = FastAPI(title="Airbnb Agent API")

# Serve the simple static UI
app.mount("/static", StaticFiles(directory="src/airbnb_agent/ui/static"), name="static")


@app.get("/", response_class=HTMLResponse)
async def index():
    with open("src/airbnb_agent/ui/static/index.html", "r", encoding="utf-8") as f:
        return f.read()


class PromptBody(BaseModel):
    prompt: str


@app.post("/api/run")
async def run_prompt_endpoint(body: PromptBody):
    output = await run_prompt(body.prompt)
    return {"output": output}
