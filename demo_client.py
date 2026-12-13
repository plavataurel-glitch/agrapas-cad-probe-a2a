import argparse
import json
import sys
from pathlib import Path
from urllib import error, request
from uuid import uuid4


def inspect_step_file(step_path: Path, endpoint: str = "https://cad.agrapas.com/demo/inspect") -> tuple[int, dict]:
    boundary = f"----AgraPASBoundary{uuid4().hex}"
    filename = step_path.name
    file_bytes = step_path.read_bytes()

    body = (
        f"--{boundary}\r\n"
        f'Content-Disposition: form-data; name="file"; filename="{filename}"\r\n'
        "Content-Type: application/step\r\n\r\n"
    ).encode("utf-8") + file_bytes + f"\r\n--{boundary}--\r\n".encode("utf-8")

    req = request.Request(
        endpoint,
        data=body,
        headers={
            "Content-Type": f"multipart/form-data; boundary={boundary}",
            "Accept": "application/json",
        },
        method="POST",
    )

    try:
        with request.urlopen(req, timeout=60) as resp:
            raw = resp.read().decode("utf-8", errors="replace")
            return resp.status, json.loads(raw)
    except error.HTTPError as exc:
        raw = exc.read().decode("utf-8", errors="replace")
        try:
            parsed = json.loads(raw)
        except json.JSONDecodeError:
            parsed = {"raw_body": raw}
        return exc.code, parsed


def main() -> int:
    parser = argparse.ArgumentParser(description="Test AgraPAS CAD Probe A2A free monthly demo endpoint.")
    parser.add_argument("step_file", type=Path, help="Path to a .step or .stp CAD file")
    parser.add_argument("--endpoint", default="https://cad.agrapas.com/demo/inspect", help="Demo API endpoint URL")
    args = parser.parse_args()

    if not args.step_file.exists():
        print(f"File not found: {args.step_file}", file=sys.stderr)
        return 1

    status, payload = inspect_step_file(args.step_file, args.endpoint)
    print(f"HTTP Status: {status}")
    print(json.dumps(payload, indent=2))
    return 0 if status == 200 else 2


if __name__ == "__main__":
    raise SystemExit(main())