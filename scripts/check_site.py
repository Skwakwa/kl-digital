#!/usr/bin/env python3
"""KL Digital site checker.

Runs on every push via GitHub Actions (.github/workflows/site-check.yml)
and can also be run by hand from the project folder:

    python3 scripts/check_site.py

It only READS your files and reports problems; it never changes anything.
Exit code 1 = at least one error (the GitHub check turns red).
Warnings are shown but do not fail the check.
"""
import glob
import os
import re
import sys
import xml.etree.ElementTree as ET

ROOT = sys.argv[1] if len(sys.argv) > 1 else "."
os.chdir(ROOT)

# ---- Settings you can edit -------------------------------------------------
# Pages that don't need to be in sitemap.xml (private or verification pages).
NOT_IN_SITEMAP = set()
# Pages that don't need a <title>/meta description (verification files).
NO_SEO_NEEDED_PREFIX = ("google",)
# Known broken links to ignore for now: (page, link). Remove when fixed.
IGNORE_LINKS = set()
# Images bigger than this (in KB) get a warning.
IMAGE_WARN_KB = 250
# -----------------------------------------------------------------------------

errors, warnings = [], []


def err(file, msg):
    errors.append((file, msg))
    print(f"::error file={file}::{msg}")


def warn(file, msg):
    warnings.append((file, msg))
    print(f"::warning file={file}::{msg}")


def read(path):
    with open(path, encoding="utf-8", errors="replace") as f:
        return f.read()


pages = sorted(
    p.replace("\\", "/")
    for p in glob.glob("**/*.html", recursive=True)
    if not p.startswith((".github", "node_modules"))
)
print(f"Checking {len(pages)} pages...\n")

# 1. Local links and images must point at files that exist -------------------
for page in pages:
    src = read(page)
    for url in re.findall(r'(?:href|src)="([^"]+)"', src):
        if re.match(r"(https?:|mailto:|tel:|#|data:|javascript:|//)", url):
            continue
        clean = url.split("#")[0].split("?")[0]
        if not clean or (page, clean) in IGNORE_LINKS:
            continue
        target = (
            clean.lstrip("/")
            if clean.startswith("/")
            else os.path.normpath(os.path.join(os.path.dirname(page), clean))
        )
        if target == "":
            target = "index.html"
        if os.path.isdir(target):
            target = os.path.join(target, "index.html")
        if not os.path.exists(target):
            err(page, f"Broken link: '{url}' points to a file that doesn't exist")

# 2. Every page needs a title and meta description ---------------------------
for page in pages:
    if os.path.basename(page).startswith(NO_SEO_NEEDED_PREFIX):
        continue
    src = read(page)
    m = re.search(r"<title>(.*?)</title>", src, re.S | re.I)
    if not m or not m.group(1).strip():
        err(page, "Missing <title>")
    if not re.search(r'<meta\s+name="description"\s+content="[^"]+"', src, re.I):
        err(page, "Missing meta description")

# 3. Malformed absolute URLs (like www.https://...) --------------------------
for page in pages:
    src = read(page)
    for bad in ("www.https://", "https://https://", "http://http://"):
        if bad in src:
            err(page, f"Malformed URL containing '{bad}'")

# 4. Sitemap matches the real pages ------------------------------------------
if not os.path.exists("sitemap.xml"):
    err("sitemap.xml", "sitemap.xml is missing")
else:
    try:
        tree = ET.parse("sitemap.xml")
        locs = [e.text.strip() for e in tree.iter() if e.tag.endswith("loc") and e.text]
    except ET.ParseError as e:
        err("sitemap.xml", f"sitemap.xml is not valid XML: {e}")
        locs = []
    listed = set()
    for loc in locs:
        path = re.sub(r"^https?://[^/]+/?", "", loc)
        if path == "" or path.endswith("/"):
            path += "index.html"
        listed.add(path)
        if not os.path.exists(path):
            err("sitemap.xml", f"Sitemap lists a page that doesn't exist: {loc}")
    for page in pages:
        if page in NOT_IN_SITEMAP or os.path.basename(page).startswith(NO_SEO_NEEDED_PREFIX):
            continue
        if page not in listed:
            err("sitemap.xml", f"{page} exists but is not listed in sitemap.xml")

# 5. Required site files ------------------------------------------------------
for required in ("CNAME", "robots.txt", "index.html"):
    if not os.path.exists(required) or os.path.getsize(required) == 0:
        err(required, f"{required} is missing or empty")

# 6. Heavy images (warning only) ----------------------------------------------
for img in glob.glob("**/*", recursive=True):
    if img.lower().endswith((".png", ".jpg", ".jpeg", ".gif", ".webp")):
        kb = os.path.getsize(img) / 1024
        if kb > IMAGE_WARN_KB:
            warn(img, f"Image is {kb:.0f} KB; consider compressing it (target under {IMAGE_WARN_KB} KB)")

# ---- Summary ----------------------------------------------------------------
print()
print(f"{len(errors)} error(s), {len(warnings)} warning(s)")
if errors:
    print("\nERRORS:")
    for f, m in errors:
        print(f"  x {f}: {m}")
if warnings:
    print("\nWARNINGS:")
    for f, m in warnings:
        print(f"  ! {f}: {m}")
if not errors:
    print("\nAll checks passed.")
sys.exit(1 if errors else 0)
