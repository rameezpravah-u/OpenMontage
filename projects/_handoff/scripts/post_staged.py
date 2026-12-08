"""POST a local file to a Shopify staged-upload target. Usage: post_staged.py target.json localfile"""
import json, subprocess, sys
t = json.load(open(sys.argv[1]))
cmd = ["curl", "-sS", "-o", "/dev/null", "-w", "%{http_code}", "-X", "POST", t["url"]]
for p in t["parameters"]:
    cmd += ["--form-string", f'{p["name"]}={p["value"]}']
cmd += ["-F", f"file=@{sys.argv[2]}"]
print(subprocess.run(cmd, capture_output=True, text=True).stdout)
