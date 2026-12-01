import argparse
import json
import os
import time
from pathlib import Path
from urllib.parse import urlsplit
from urllib.request import Request, urlopen


def evaluate(answer, expected):
    try:
        parsed = json.loads(answer)
    except (ValueError, TypeError):
        return False, False
    if not isinstance(parsed, dict):
        return False, False
    correct = set(parsed) == set(expected) and all(
        type(parsed[k]) is type(v) and parsed[k] == v for k, v in expected.items()
    )
    return True, correct


def complete(base, model, key, prompt, timeout):
    url = urlsplit(base)
    if url.username or url.password or url.query or url.fragment:
        raise ValueError("Invalid endpoint")
    if url.scheme != "https" and not (
        url.scheme == "http" and url.hostname in ("localhost", "127.0.0.1", "::1")
    ):
        raise ValueError("Use HTTPS or loopback HTTP")
    body = json.dumps({
        "model": model,
        "messages": [{"role": "system", "content": "Responde únicamente con un objeto JSON, sin Markdown."},
                     {"role": "user", "content": prompt}],
        "temperature": 0,
        "max_tokens": 1024,
        "stream": False,
    }).encode()
    headers = {"Content-Type": "application/json"}
    if key:
        headers["Authorization"] = "Bearer " + key
    request = Request(base.rstrip("/") + "/chat/completions", data=body, headers=headers)
    with urlopen(request, timeout=timeout) as response:
        return json.load(response)["choices"][0]["message"]["content"]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--model", default="qwen3.5:9b")
    parser.add_argument("--base-url", default=os.environ.get("QWEN_BASE_URL", "http://127.0.0.1:11434/v1"))
    parser.add_argument("--timeout", type=float, default=120)
    parser.add_argument("--case", help="Run only the named case")
    args = parser.parse_args()
    cases = json.loads(Path(__file__).with_name("cases.json").read_text())
    if args.case:
        cases = [case for case in cases if case["id"] == args.case]
    if not cases:
        parser.error("No matching cases")
    records = []
    for case in cases:
        start = time.monotonic()
        row = {"id": case["id"], "valid_json": False, "correct": False}
        try:
            answer = complete(args.base_url, args.model, os.environ.get("QWEN_API_KEY"), case["prompt"], args.timeout)
            row["valid_json"], row["correct"] = evaluate(answer, case["expected"])
        except Exception as exc:
            row["error"] = type(exc).__name__
        row["seconds"] = round(time.monotonic() - start, 3)
        records.append(row)
    print(json.dumps({"model": args.model, "cases": records, "correct": sum(r["correct"] for r in records), "total": len(records)}, indent=2))
    return 0 if all(r["correct"] for r in records) else 1


if __name__ == "__main__":
    raise SystemExit(main())
