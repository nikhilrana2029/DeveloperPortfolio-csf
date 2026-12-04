#!/usr/bin/env python3
"""Fetch one post from JSONPlaceholder and save its JSON response."""

import json
from pathlib import Path
import sys

import requests

URL = "https://jsonplaceholder.typicode.com/posts/1"
OUTPUT = Path(__file__).with_name("api_response.json")


def main() -> int:
    try:
        response = requests.get(URL, timeout=15)
        response.raise_for_status()
        data = response.json()
    except requests.RequestException as exc:
        print(f"API request failed: {exc}", file=sys.stderr)
        return 1
    except ValueError:
        print("The API returned invalid JSON.", file=sys.stderr)
        return 1

    OUTPUT.write_text(json.dumps(data, indent=4) + "\n", encoding="utf-8")
    print(f"API request successful (HTTP {response.status_code})")
    print(json.dumps(data, indent=4))
    print(f"\nSaved response to {OUTPUT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
