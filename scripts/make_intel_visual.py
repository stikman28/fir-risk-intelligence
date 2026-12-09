#!/usr/bin/env python3
"""
Make the key-fact graphic for an INTEL.

Every INTEL carries one objective, verifiable fact as a small graphic: a big number,
a bar chart or a short numbered list. The same fact is used in two places:

  - firrisk.ai: the `visual:` block in the page's front matter (the site draws it itself)
  - LinkedIn and X: a PNG in intel/images/, attached by the posters

The fact lives in the draft, in a fenced yaml block under "## KEY FACT VISUAL":

    ## KEY FACT VISUAL

    ```yaml
    kind: "bars"            # "stat" | "bars" | "steps"
    bars:
      - {label: "A year earlier", value: 65, display: "65%"}
      - {label: "Latest", value: 69, display: "69%"}
    caption: "Ransomware victims who didn't pay"
    source: "Verizon DBIR 2026"
    ```

    stat  -> value, caption, source
    bars  -> bars [{label, value, display}], caption, source
    steps -> steps [..], caption, source

Usage:
    python scripts/make_intel_visual.py intel/2026-12-07-victims-stopped-paying.md
    python scripts/make_intel_visual.py intel/... --front-matter   # print the block for the website page

Writes intel/images/intel-N-<slug>.png (1200x675, rendered at 2x) and adds the image line to the
draft header if it is missing, so the posters attach it. Needs Microsoft Edge or Google Chrome.
"""

import argparse
import html
import os
import re
import subprocess
import sys
import tempfile

import yaml

BROWSERS = [
    "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/usr/bin/google-chrome",
    "/usr/bin/chromium",
    "/usr/bin/chromium-browser",
]

CSS = """
* { box-sizing: border-box; margin: 0; padding: 0; }
html, body { width: 1200px; height: 675px; }
body { background: #16393F; color: #fff; font-family: Inter, "Helvetica Neue", Helvetica, Arial, sans-serif;
       display: flex; flex-direction: column; padding: 56px 72px 44px; }
.kicker { font-size: 22px; font-weight: 700; letter-spacing: 0.1em; text-transform: uppercase; color: #00e5a9; }
.title { margin-top: 10px; font-size: 34px; font-weight: 700; line-height: 1.2; color: #fff; }
.fact { flex: 1; display: flex; flex-direction: column; justify-content: center; padding: 18px 0; }
.value { font-size: 150px; font-weight: 800; line-height: 1; letter-spacing: -0.02em; color: #00e5a9; }
.value.long { font-size: 104px; }
.bars { display: grid; grid-template-columns: auto 1fr auto; gap: 16px 22px; align-items: center; font-size: 26px; }
.bars .label { color: rgba(255,255,255,0.86); max-width: 330px; line-height: 1.2; }
.bars .track { height: 30px; background: rgba(255,255,255,0.1); border-radius: 6px; overflow: hidden; }
.bars .fill { display: block; height: 100%; background: #00e5a9; border-radius: 6px; }
.bars .num { font-weight: 800; color: #00e5a9; text-align: right; white-space: nowrap; font-size: 30px; }
.steps { list-style: none; counter-reset: step; display: grid; gap: 16px; }
.steps li { counter-increment: step; display: flex; gap: 20px; align-items: center; font-size: 32px; font-weight: 600; line-height: 1.2; }
.steps li::before { content: counter(step); flex: none; width: 50px; height: 50px; border-radius: 50%;
                    background: #00e5a9; color: #16393F; font-size: 26px; font-weight: 800; display: grid; place-items: center; }
.caption { margin-top: 22px; font-size: 30px; line-height: 1.3; color: #fff; }
.foot { display: flex; justify-content: space-between; align-items: baseline; gap: 24px;
        border-top: 1px solid rgba(255,255,255,0.22); padding-top: 16px; font-size: 20px; color: rgba(255,255,255,0.72); }
.foot .brand { font-weight: 700; color: #fff; white-space: nowrap; }
"""


def read_draft(path):
    with open(path) as f:
        text = f.read()
    m = re.search(r"^# FIR Risk INTEL-(\d+)\s+[—-]\s+(.+)$", text, re.M)
    if not m:
        sys.exit(f"No '# FIR Risk INTEL-N — Title' heading in {path}")
    number, title = m.group(1), m.group(2).strip()
    v = re.search(r"^## KEY FACT VISUAL\s*\n+```ya?ml\n(.*?)\n```", text, re.M | re.S)
    if not v:
        sys.exit(f"No '## KEY FACT VISUAL' yaml block in {path}")
    spec = yaml.safe_load(v.group(1))
    slug = re.sub(r"^\d{4}-\d{2}-\d{2}-", "", os.path.splitext(os.path.basename(path))[0])
    return text, number, title, spec, v.group(1), slug


def check(spec):
    kind = spec.get("kind")
    if kind not in ("stat", "bars", "steps"):
        sys.exit('kind must be "stat", "bars" or "steps"')
    for key in ("caption", "source"):
        if not spec.get(key):
            sys.exit(f"'{key}' is required: every graphic names what it shows and where it comes from")
    if kind == "stat" and not spec.get("value"):
        sys.exit("stat needs 'value'")
    if kind == "bars":
        bars = spec.get("bars") or []
        if not 2 <= len(bars) <= 6:
            sys.exit("bars needs 2 to 6 rows")
        for b in bars:
            if not {"label", "value", "display"} <= set(b):
                sys.exit("each bar needs label, value and display")
    if kind == "steps" and not 2 <= len(spec.get("steps") or []) <= 5:
        sys.exit("steps needs 2 to 5 items")


def fact_html(spec):
    e = html.escape
    if spec["kind"] == "stat":
        value = str(spec["value"])
        return f'<p class="value{" long" if len(value) > 7 else ""}">{e(value)}</p>'
    if spec["kind"] == "bars":
        top = max(float(b["value"]) for b in spec["bars"])
        rows = "".join(
            f'<span class="label">{e(str(b["label"]))}</span>'
            f'<span class="track"><span class="fill" style="width:{round(float(b["value"]) / top * 100)}%"></span></span>'
            f'<span class="num">{e(str(b["display"]))}</span>'
            for b in spec["bars"]
        )
        return f'<div class="bars">{rows}</div>'
    return '<ol class="steps">' + "".join(f"<li>{e(str(s))}</li>" for s in spec["steps"]) + "</ol>"


def page_html(number, title, spec):
    e = html.escape
    return (
        f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
        f'<p class="kicker">FIR Risk INTEL-{e(number)}</p>'
        f'<p class="title">{e(title)}</p>'
        f'<div class="fact">{fact_html(spec)}<p class="caption">{e(spec["caption"])}</p></div>'
        f'<p class="foot"><span>Source: {e(spec["source"])}</span><span class="brand">firrisk.ai</span></p>'
        "</body></html>"
    )


def render(page, out_path):
    browser = os.environ.get("FIR_BROWSER") or next((b for b in BROWSERS if os.path.exists(b)), None)
    if not browser:
        sys.exit("Microsoft Edge or Google Chrome is needed to draw the graphic (or set FIR_BROWSER)")
    with tempfile.TemporaryDirectory() as tmp:
        src = os.path.join(tmp, "visual.html")
        with open(src, "w") as f:
            f.write(page)
        cmd = [browser, "--headless=new", "--disable-gpu", "--hide-scrollbars", f"--user-data-dir={os.path.join(tmp, 'profile')}",
               "--window-size=1200,675", "--force-device-scale-factor=2", f"--screenshot={out_path}", "file://" + src]
        # A headless browser sometimes hangs on its first start with a new profile: try twice.
        for attempt in (1, 2, 3):
            try:
                subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=60)
                break
            except (subprocess.TimeoutExpired, subprocess.CalledProcessError):
                if attempt == 3:
                    sys.exit("The browser did not finish drawing the image; run the command again")
    if not os.path.exists(out_path):
        sys.exit("The browser did not write the image")


def main():
    parser = argparse.ArgumentParser(description="Make the key-fact graphic for an INTEL")
    parser.add_argument("file", help="INTEL draft, e.g. intel/2026-12-07-victims-stopped-paying.md")
    parser.add_argument("--front-matter", action="store_true", help="Print the visual: block for the website page and stop")
    args = parser.parse_args()

    text, number, title, spec, raw, slug = read_draft(args.file)
    check(spec)

    if args.front_matter:
        print("visual:\n" + "\n".join("  " + line for line in raw.splitlines()))
        return

    name = f"intel-{number}-{slug}.png"
    images = os.path.join(os.path.dirname(args.file), "images")
    os.makedirs(images, exist_ok=True)
    render(page_html(number, title, spec), os.path.join(images, name))
    print(f"Wrote {os.path.join(images, name)}")

    # The posters attach the first images/*.png the draft references.
    if not re.search(r"!\[.*?\]\(images/.+?\.(?:png|jpe?g)\)", text):
        line = f"![FIR Risk INTEL-{number} key fact](images/{name})"
        m = re.search(r"^\*\*Platform Source:\*\*.*$", text, re.M)
        if not m:
            sys.exit("No '**Platform Source:**' line to put the image under; add this line to the header yourself:\n" + line)
        text = text[: m.end()] + "\n\n" + line + text[m.end():]
        with open(args.file, "w") as f:
            f.write(text)
        print("Added the image line to the draft header")


if __name__ == "__main__":
    main()
