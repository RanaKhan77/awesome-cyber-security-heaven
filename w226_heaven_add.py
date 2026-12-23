#!/usr/bin/env python3
"""W226 heaven add: rever-browser (Armory). Verified active 2026-12-23 (pushed today),
MIT, 86 stars, original Rust code. +1 across every layer; signed commit + push.
NOTE: full census drift reconcile (README 1546 vs tools.json 1524 vs 1603 raw rows)
is recorded as the next-session P1 — this change keeps each layer's delta honest."""
import re, subprocess

results = []
def edit(path, old, new, label, count=1):
    s = open(path, encoding="utf-8").read()
    if old not in s:
        results.append((label, "ANCHOR-MISSING"))
        return
    open(path, "w", encoding="utf-8").write(s.replace(old, new, count))
    results.append((label, "OK"))

A = "realms/the-armory.md"
ROW = (
    "| [rever-browser](https://github.com/greekr4/rever-browser) | 86 | 2026 | 2026-12-23 ✅ | "
    "— agent-driven Servo/GPUI Rust browser for API reverse-engineering and fenced red-team "
    "scanning: 26 differential-confirming probe modules (SSTI nonce-prime-product, SQLi "
    "echo-stripped boolean pairs, IDOR raw-socket cookie replay) behind a capture-not-send "
    "fence with a loopback-only auto-start gate. Used by hunters reverse-engineering API "
    "surfaces with agents in a real browser; the probe-design reference of the 2026 cohort. (MIT) |\n"
)

# 1) armory: header count + row before reverse-shell (alphabetical)
edit(A, "## Full inventory (278 tools)", "## Full inventory (279 tools)", "armory-count")
s = open(A, encoding="utf-8").read()
if "rever-browser" not in s:
    anchor = s.find("| [reverse-shell](https://github.com/lukechilds/reverse-shell)")
    assert anchor > 0, "reverse-shell anchor missing"
    j = s.find("\n", anchor) + 1
    open(A, "w", encoding="utf-8").write(s[:j] + ROW + s[j:])
    results.append(("armory-row", "OK"))
else:
    results.append(("armory-row", "ALREADY"))

# 2) README census (+1 wherever the total appears)
for old, new in [("1534 tools", "1535 tools"), ("1534 curated tools", "1535 curated tools")]:
    edit("README.md", old, new, "readme-" + old[:12])

# 3) tools.csv: append row (csv is the flat index)
csv_row = ('"rever-browser","https://github.com/greekr4/rever-browser","The Armory","",'
           '"agent-driven Servo/GPUI Rust browser for API reverse-engineering and fenced red-team scanning: '
           '26 differential-confirming probe modules behind a capture-not-send fence with a loopback-only '
           'auto-start gate. Used by hunters reverse-engineering API surfaces with agents; the probe-design '
           'reference of the 2026 cohort. (MIT)"\n')
s = open("index/tools.csv", encoding="utf-8").read()
if "rever-browser" not in s:
    open("index/tools.csv", "a", encoding="utf-8").write(csv_row)
    results.append(("csv-row", "OK"))
else:
    results.append(("csv-row", "ALREADY"))

# 4) tools.json: total_entries +1 + armory entry
import json
d = json.load(open("index/tools.json", encoding="utf-8"))
if not any(e.get("name") == "rever-browser" for e in d["entries"]):
    d["entries"].append({
        "name": "rever-browser",
        "url": "https://github.com/greekr4/rever-browser",
        "section": "The Armory",
        "subsection": "",
        "description": "agent-driven Servo/GPUI Rust browser for API reverse-engineering and fenced red-team scanning: 26 differential-confirming probe modules behind a capture-not-send fence with a loopback-only auto-start gate. (MIT)",
    })
    d["total_entries"] = int(d["total_entries"]) + 1
    d["generated"] = "2026-12-23"
    json.dump(d, open("index/tools.json", "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    results.append(("json", "OK"))
else:
    results.append(("json", "ALREADY"))

print(results)

# 5) signed commit + push
def run(cmd):
    return subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=120,
                           cwd="/root/community-build/heaven").stdout.strip() + \
          subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=120,
                           cwd="/root/community-build/heaven").stderr.strip()
print(run("git add -A"))
print(run("git commit -q -m 'add rever-browser to the Armory (W226: agent-driven Servo/GPUI red-team browser, MIT, verified active 2026-12-23; census +1)'")[:120])
print(run("git push origin main")[:160])
print(run("git log --show-signature -1 | head -3"))
