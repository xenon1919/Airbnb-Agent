import os
import asyncio
import requests
from datetime import datetime

from pydantic_ai.models.openai import OpenAIChatModel
from pydantic_ai.providers.openai import OpenAIProvider
from pydantic_ai import Agent, Tool
from pydantic_ai.mcp import MCPServerStdio

from .config import BASE_URL, OPENAI_API_KEY


def build_provider():
    return OpenAIProvider(base_url=BASE_URL, api_key=OPENAI_API_KEY)


def build_agent_model(provider):
    return OpenAIChatModel("Qwen3-30B-A3B", provider=provider)


@Tool
def get_weather(city: str) -> str:
    coords = {"vancouver": (49.28, -123.12), "seattle": (47.60, -122.33), "new york": (40.71, -74.00)}
    lat, lon = coords.get(city.lower(), (45.52, -122.67))
    url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true"
    resp = requests.get(url)
    resp.raise_for_status()
    data = resp.json()
    temp = data.get("current_weather", {}).get("temperature")
    return f"The current temperature in {city} is {temp}°C." if temp is not None else "Weather unavailable."


def build_mcp_servers():
    # Time MCP server (uses the mcp-server-time package)
    time_server = MCPServerStdio(
        "python",
        args=["-m", "mcp_server_time", "--local-timezone=America/New_York"],
    )

    # Airbnb MCP server via npx (requires node/npm available on system)
    airbnb_server = MCPServerStdio(
        "npx", args=["-y", "@openbnb/mcp-server-airbnb", "--ignore-robots-txt"],
    )

    return [time_server, airbnb_server]


def build_agent():
    provider = build_provider()
    model = build_agent_model(provider)
    mcp_servers = build_mcp_servers()

    system_prompt = """
You have access to three tools:
1. get_current_time(params: dict)
2. airbnb_search(params: dict)
3. airbnb_listing_details(params: dict)
When the user asks for listings, first call get_current_time, then airbnb_search, etc.
"""

    agent = Agent(
        model=model,
        mcp_servers=mcp_servers,
        tools=[get_weather],
        system_prompt=system_prompt,
    )

    return agent


async def run_prompt(prompt: str) -> str:
    agent = build_agent()
    async with agent.run_mcp_servers():
        result = await agent.run(prompt)
        return result.output


def run_sync_prompt(prompt: str) -> str:
    return asyncio.get_event_loop().run_until_complete(run_prompt(prompt))
