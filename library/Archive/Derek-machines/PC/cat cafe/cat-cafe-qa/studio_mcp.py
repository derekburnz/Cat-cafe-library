"""Minimal stdio MCP client for Roblox Studio's StudioMCP.exe proxy.

Usage:
  python studio_mcp.py tools                      list tools with their input schemas
  python studio_mcp.py call <tool> [json-args]    call one tool, print text, save images
  python studio_mcp.py luau <studio_id> <file>    shortcut: execute_luau with the file's code
Images are written next to this script under out/ and their paths printed.
"""

import base64
import glob
import json
import os
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))


def find_exe():
    pattern = os.path.expandvars(r"%LOCALAPPDATA%\Roblox\Versions\*\StudioMCP.exe")
    hits = sorted(glob.glob(pattern), key=os.path.getmtime)
    if not hits:
        sys.exit("StudioMCP.exe not found")
    return hits[-1]


class Client:
    def __init__(self):
        self.proc = subprocess.Popen(
            [find_exe(), "--stdio"],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.DEVNULL,
        )
        self.next_id = 1

    def send(self, msg):
        self.proc.stdin.write((json.dumps(msg) + "\n").encode("utf-8"))
        self.proc.stdin.flush()

    def request(self, method, params=None):
        rid = self.next_id
        self.next_id += 1
        self.send({"jsonrpc": "2.0", "id": rid, "method": method, "params": params or {}})
        while True:
            line = self.proc.stdout.readline()
            if not line:
                raise RuntimeError("StudioMCP closed the pipe")
            msg = json.loads(line)
            if msg.get("id") == rid:
                if "error" in msg:
                    raise RuntimeError(json.dumps(msg["error"]))
                return msg["result"]

    def start(self):
        self.request(
            "initialize",
            {
                "protocolVersion": "2025-06-18",
                "capabilities": {},
                "clientInfo": {"name": "purrpot-qa", "version": "0.1"},
            },
        )
        self.send({"jsonrpc": "2.0", "method": "notifications/initialized"})

    def close(self):
        try:
            self.proc.stdin.close()
            self.proc.wait(timeout=5)
        except Exception:
            self.proc.kill()


def print_result(result, tag):
    out_dir = os.path.join(HERE, "out")
    for i, item in enumerate(result.get("content", [])):
        kind = item.get("type")
        if kind == "text":
            print(item["text"])
        elif kind == "image":
            os.makedirs(out_dir, exist_ok=True)
            ext = item.get("mimeType", "image/png").split("/")[-1]
            path = os.path.join(out_dir, f"{tag}-{int(time.time())}-{i}.{ext}")
            with open(path, "wb") as f:
                f.write(base64.b64decode(item["data"]))
            print(f"[image saved] {path}")
        else:
            print(json.dumps(item)[:2000])
    if result.get("isError"):
        print("[tool reported isError]")


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    c = Client()
    try:
        c.start()
        cmd = sys.argv[1]
        if cmd == "tools":
            for t in c.request("tools/list").get("tools", []):
                print(f"== {t['name']}\n{t.get('description', '')}\n{json.dumps(t.get('inputSchema', {}))}\n")
        elif cmd == "call":
            args = json.loads(sys.argv[3]) if len(sys.argv) > 3 else {}
            print_result(c.request("tools/call", {"name": sys.argv[2], "arguments": args}), sys.argv[2])
        elif cmd == "luau":
            with open(sys.argv[3], encoding="utf-8") as f:
                code = f.read()
            args = {"studio_id": sys.argv[2], "code": code}
            print_result(c.request("tools/call", {"name": "execute_luau", "arguments": args}), "luau")
        else:
            sys.exit(__doc__)
    finally:
        c.close()


if __name__ == "__main__":
    main()
