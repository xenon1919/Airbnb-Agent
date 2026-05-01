from .agent import run_sync_prompt

def main():
    prompt = (
        "I'm planning a 3-night stay in Vancouver starting next Sunday. "
        "Find me a place and let me know if I need a coat!"
    )
    print("Running prompt (this may start MCP servers and require node/python tools)...")
    try:
        out = run_sync_prompt(prompt)
        print("--- Agent output ---")
        print(out)
    except Exception as e:
        print("Error running agent:", e)

if __name__ == '__main__':
    main()
