import os
import sys
import requests

FUSEKI_DATA_URL = "http://localhost:3030/recipes/data"
TTL_FILE = "recipes_partial.ttl"
FUSEKI_USER = os.getenv("FUSEKI_USER", "admin")
FUSEKI_PASSWORD = os.getenv("FUSEKI_PASSWORD", "admin")

def main():
    with open(TTL_FILE, "rb") as f:
        data = f.read()
    response = requests.post(
        FUSEKI_DATA_URL,
        data=data,
        headers={"Content-Type": "text/turtle"},
        auth=(FUSEKI_USER, FUSEKI_PASSWORD),
    )
    response.raise_for_status()
    print(f"Loaded {TTL_FILE}. Status: {response.status_code}")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"load_dataset failed: {exc}", file=sys.stderr)
        sys.exit(1)