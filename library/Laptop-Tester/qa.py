"""Persistent Studio MCP session for QA runs.

Usage:
  python -I qa.py <steps.json>
steps.json is a list of {"tool": name, "args": {...}} or {"sleep": seconds}. "studio_id" is filled in
automatically (the studio whose place name contains QA_PLACE, else the only one).
Text output goes to stdout; images are saved under out/.
"""

import json
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import studio_mcp  # noqa: E402


INJECT = r'''
local isClient = %s
local detach = %s
local body = %s
local holder
if isClient then
	holder = game:GetService("Players").LocalPlayer:WaitForChild("PlayerGui")
else
	holder = game:GetService("ServerScriptService")
end
local s = Instance.new(if isClient then "LocalScript" else "Script")
s.Name = "QARun_" .. tostring(math.random(1, 1e9))
s.Source = "local function __qa()\n" .. body .. "\nend\n"
	.. "local ok, res = xpcall(__qa, function(e) return tostring(e) .. '\\n' .. debug.traceback() end)\n"
	.. "script:SetAttribute('Result', (if ok then 'OK ' else 'ERR ') .. tostring(res))\n"
	.. "script:SetAttribute('Done', true)\n"
s.Parent = holder
if detach then
	return "detached " .. s.Name
end
local t0 = os.clock()
while s:GetAttribute("Done") ~= true and os.clock() - t0 < %d do
	task.wait(0.1)
end
local result = s:GetAttribute("Result")
-- Not destroyed: threads and timers the code started (task.delay in game modules) belong to this script and
-- would die with it.
return result or "TIMEOUT"
'''


def lua_string(text):
    level = 0
    while ("]" + "=" * level + "]") in text:
        level += 1
    eq = "=" * level
    return "[" + eq + "[\n" + text + "]" + eq + "]"


def inject(body, datamodel, timeout, detach=False):
    return INJECT % ("true" if datamodel == "Client" else "false", "true" if detach else "false", lua_string(body), timeout)


def find_studio(c, want, timeout=60):
    deadline = time.time() + timeout
    last = None
    while time.time() < deadline:
        res = c.request("tools/call", {"name": "list_roblox_studios", "arguments": {}})
        text = "".join(i.get("text", "") for i in res.get("content", []) if i.get("type") == "text")
        try:
            studios = json.loads(text).get("studios", [])
        except Exception:
            studios = []
        last = studios
        if studios:
            if want:
                for s in studios:
                    if s.get("name") and want in s["name"]:
                        return s["id"], studios
                if len(studios) == 1 and studios[0].get("name") is None:
                    time.sleep(2)
                    continue
            else:
                return studios[0]["id"], studios
        time.sleep(2)
    raise SystemExit(f"studio not found; last list: {last}")


def main():
    steps = json.load(open(sys.argv[1], encoding="utf-8"))
    want = os.environ.get("QA_PLACE", "")
    c = studio_mcp.Client()
    try:
        c.start()
        sid, studios = find_studio(c, want)
        if os.environ.get("QA_STUDIO_ID"):
            want_id = os.environ["QA_STUDIO_ID"]
            deadline = time.time() + 30
            while want_id not in json.dumps(studios) and time.time() < deadline:
                time.sleep(2)
                _, studios = find_studio(c, want)
            sid = want_id
        print(f"[qa] studios={json.dumps(studios)} using={sid}", flush=True)
        for n, step in enumerate(steps):
            if "sleep" in step:
                time.sleep(step["sleep"])
                continue
            args = dict(step.get("args", {}))
            args.setdefault("studio_id", sid)
            if "code_file" in step:
                path = os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])), step["code_file"])
                with open(path, encoding="utf-8") as f:
                    args["code"] = f.read()
            if "game_file" in step:
                # Runs the file inside the game's own VM (shares the module cache with the game's scripts) by
                # injecting a Script (Server) or LocalScript (Client), then waits for its result attribute.
                path = os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])), step["game_file"])
                with open(path, encoding="utf-8") as f:
                    body = f.read()
                args["code"] = inject(body, args.get("datamodel_type", "Server"), step.get("timeout", 60), step.get("detach", False))
            print(f"\n[qa] --- step {n}: {step['tool']} {step.get('label', '')}", flush=True)
            try:
                res = c.request("tools/call", {"name": step["tool"], "arguments": args})
                studio_mcp.print_result(res, step.get("label") or step["tool"])
            except Exception as e:  # keep going; record the failure
                print(f"[qa] ERROR {e}")
            sys.stdout.flush()
    finally:
        c.close()


if __name__ == "__main__":
    main()
