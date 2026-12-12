#!/usr/bin/env python3
"""Build the Soft Heist production handbook: parts/*.md -> soft-heist-production-handbook.md -> HTML -> PDF (weasyprint).
Usage: python3 handbook/build.py"""
import os, re, glob, subprocess
H = os.path.dirname(os.path.abspath(__file__))
parts = sorted(glob.glob(os.path.join(H, "parts", "*.md")))
md = "\n\n".join(open(p, encoding="utf-8").read().strip("\n") for p in parts) + "\n"
open(os.path.join(H, "soft-heist-production-handbook.md"), "w", encoding="utf-8").write(md)

# --- pre-process for print (outside code fences only) ---
out, fence = [], False
for ln in md.splitlines():
    if ln.strip().startswith("```"):
        fence = not fence; out.append(ln); continue
    if not fence:
        ln = re.sub(r"^(\s*)- \[ \] ", r'\1- <span class="cb"></span>', ln)
        ln = ln.replace("⚠ UNVERIFIED", '<span class="warn">⚠ UNVERIFIED</span>')
        ln = re.sub(r"⚠(?! UNVERIFIED</span>)", '<span class="warnmark">⚠</span>', ln)
        ln = ln.replace('<span class="warn"><span class="warnmark">⚠</span> UNVERIFIED</span>', '<span class="warn">⚠ UNVERIFIED</span>')
        ln = ln.replace("⛔", '<span class="gate">GATE</span>')
        for s in "⟲◆▲":
            ln = ln.replace(s, f'<span class="sym">{s}</span>')
    out.append(ln)
pre = "\n".join(out)
tmp = os.path.join(H, "build_tmp.md"); open(tmp, "w", encoding="utf-8").write(pre)
html = subprocess.run(["pandoc", tmp, "-f", "markdown-yaml_metadata_block+pipe_tables+raw_html", "-t", "html5", "--no-highlight", "--wrap=none"],
                      capture_output=True, text=True, check=True).stdout
html = re.sub(r"<colgroup>.*?</colgroup>", "", html, flags=re.S)   # let tables size to content
html = re.sub(r"<td>([^<]{1,4}|<strong>[^<]{1,5}</strong>)</td>", r'<td class="nw">\1</td>', html)
html = re.sub(r'<ul>\s*<li><span class="cb">', '<ul class="checklist">\n<li><span class="cb">', html)
doc = f"""<!DOCTYPE html><html lang="en-AU"><head><meta charset="utf-8"><title>The Soft Heist — Production Handbook</title>
<link rel="stylesheet" href="style.css"></head><body>{html}</body></html>"""
open(os.path.join(H, "soft-heist-production-handbook.html"), "w", encoding="utf-8").write(doc)
os.remove(tmp)
from weasyprint import HTML
HTML(os.path.join(H, "soft-heist-production-handbook.html"), base_url=H).write_pdf(os.path.join(H, "soft-heist-production-handbook.pdf"))
print("ok")
