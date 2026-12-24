#!/usr/bin/env python3
"""Compile every <ac>-<board>.yaml and write the web flasher's files to firmware/.

  tools/build.py                 all targets
  tools/build.py eolia-c6        just one (the manifest then lists only that one)
  VERSION=1.0.0 tools/build.py   stamp a version
"""
import hashlib, json, os, pathlib, shutil, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
DIST = ROOT / "firmware"
CHIPS = {"c3": "ESP32-C3", "c5": "ESP32-C5", "c6": "ESP32-C6", "s3": "ESP32-S3"}
VERSION = os.environ.get("VERSION", "dev").removeprefix("v")
SUBS = ["-s", "version", VERSION]
# On GitHub, take the addresses from the repo itself, whatever it is called.
if repo := os.environ.get("GITHUB_REPOSITORY"):
    owner, name = repo.split("/")
    SUBS += ["-s", "repo", repo, "-s", "pages_url", f"https://{owner.lower()}.github.io/{name}"]

targets = sys.argv[1:] or sorted(
    p.stem for p in ROOT.glob("*-*.yaml") if p.stem.rsplit("-", 1)[1] in CHIPS
)
shutil.rmtree(DIST, ignore_errors=True)
DIST.mkdir()

manifests = {}
for target in targets:
    ac, board = target.rsplit("-", 1)
    subprocess.run(
        ["esphome", *SUBS, "compile", f"{target}.yaml"],
        cwd=ROOT, check=True,
    )
    out = DIST / ac
    out.mkdir(exist_ok=True)
    found = {}
    for kind in ("factory", "ota"):
        src = max((ROOT / ".esphome/build" / target).rglob(f"firmware.{kind}.bin"),
                  key=lambda p: p.stat().st_mtime)
        found[kind] = f"{target}.{kind}.bin"
        shutil.copy(src, out / found[kind])
    manifests.setdefault(ac, []).append({
        "chipFamily": CHIPS[board],
        "parts": [{"path": found["factory"], "offset": 0}],
        "ota": {
            "path": found["ota"],
            "md5": hashlib.md5((out / found["ota"]).read_bytes()).hexdigest(),
            "summary": f"AC Remote {VERSION}",
        },
    })

for ac, builds in manifests.items():
    (DIST / ac / "manifest.json").write_text(json.dumps({
        "name": "AC Remote",
        "version": VERSION,
        "home_assistant_domain": "esphome",
        "new_install_prompt_erase": True,
        "builds": builds,
    }, indent=2))
print("Firmware ready in", DIST)
