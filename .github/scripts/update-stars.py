#!/usr/bin/env python3
import json
import os
import pathlib
import re
import sys
import urllib.request

REPOS = {
    "Silica": "lw-xiong/Silica",
    "blood-anything": "lw-xiong/blood-anything",
    "pycalc-pro": "lw-xiong/pycalc-pro",
    "TingDongLe": "lw-xiong/TingDongLe",
    "SPLAT-GS": "lw-xiong/splat-gs",
    "raphael-agent": "lw-xiong/raphael-agent",
}
ROOT = pathlib.Path(__file__).resolve().parents[2]


def stars():
    out = {}
    token = os.environ.get("GITHUB_TOKEN", "")
    for name, repo in REPOS.items():
        req = urllib.request.Request(
            f"https://api.github.com/repos/{repo}",
            headers={"Accept": "application/vnd.github+json", **({"Authorization": f"Bearer {token}"} if token else {})},
        )
        with urllib.request.urlopen(req, timeout=20) as r:
            out[name] = json.load(r)["stargazers_count"]
    return out


def patch_bento(path: pathlib.Path, s: dict):
    text = path.read_text()
    text = re.sub(r"★ \d+(?= · HOL)", f"★ {s['blood-anything']}", text, count=1)
    seq = iter([s["Silica"], s["pycalc-pro"], s["TingDongLe"], s["raphael-agent"], s["SPLAT-GS"]])
    text = re.sub(r"★ (\d+)(?!\d| · HOL)", lambda m: f"★ {next(seq)}", text)
    path.write_text(text)


def patch_neofetch(path: pathlib.Path, s: dict):
    text = path.read_text()
    for name in ("Silica", "pycalc-pro", "TingDongLe"):
        text = re.sub(rf"{re.escape(name)} \(\d+★\)", f"{name} ({s[name]}★)", text)
    path.write_text(text)


def patch_readme(path: pathlib.Path, s: dict):
    text = path.read_text()
    text = re.sub(r"(Silica</strong> \(native Obsidian alternative in Rust, )\d+★\(", rf"\g<1>{s['Silica']}★(", text)
    path.write_text(text)


def main():
    s = stars()
    print(s)
    assets = ROOT / "assets"
    for theme in ("dark", "light"):
        patch_bento(assets / f"projects-bento-v3-{theme}.svg", s)
        patch_neofetch(assets / f"neofetch-{theme}.svg", s)
    patch_readme(ROOT / "README.md", s)


if __name__ == "__main__":
    sys.exit(main())
