import json
import sys
import httpx


def stream_chat(messages, cfg):
    api_key = cfg.get("api_key")
    if not api_key:
        print("Error: API key not configured.")
        print("Run: hlp config set api_key <your-deepseek-api-key>")
        print("Or set environment variable: export DEEPSEEK_API_KEY=<key>")
        sys.exit(1)

    base_url = cfg.get("base_url", "https://api.deepseek.com").rstrip("/")
    model = cfg.get("model", "deepseek-chat")
    url = f"{base_url}/chat/completions"

    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
    }

    payload = {
        "model": model,
        "messages": messages,
        "stream": True,
    }

    try:
        with httpx.Client(timeout=120.0) as client:
            with client.stream("POST", url, json=payload, headers=headers) as resp:
                if resp.status_code != 200:
                    body = resp.read().decode()
                    print(f"API error ({resp.status_code}): {body}", file=sys.stderr)
                    sys.exit(1)

                for line in resp.iter_lines():
                    if not line.startswith("data: "):
                        continue
                    data = line[6:]
                    if data.strip() == "[DONE]":
                        break
                    try:
                        chunk = json.loads(data)
                        delta = chunk["choices"][0].get("delta", {})
                        content = delta.get("content", "")
                        if content:
                            yield content
                    except (json.JSONDecodeError, KeyError, IndexError):
                        continue
    except httpx.ConnectError:
        print("Error: Cannot connect to API. Check your network and base_url.", file=sys.stderr)
        sys.exit(1)
    except httpx.ReadTimeout:
        print("\nError: Request timed out.", file=sys.stderr)
        sys.exit(1)
