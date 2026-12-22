"""Make a publish-ready copy of a standalone mockup page for a Claude artifact.

The artifact host wraps the page in its own <!doctype>/<html>/<head>/<body>, so this strips
those wrappers, keeps the <title>, and adds the viewport-fit marker. Everything else is unchanged.

Usage: python3 tools/publish_copy.py <source.html> <output.html> [--title "Page Title"]
"""
import argparse
import re

ap = argparse.ArgumentParser()
ap.add_argument("src")
ap.add_argument("out")
ap.add_argument("--title", help="replace the <title> text")
args = ap.parse_args()

html = open(args.src, encoding="utf-8").read()
title = re.search(r"<title>.*?</title>", html, re.S).group(0)
if args.title:
    title = f"<title>{args.title}</title>"

# Drop everything up to and including the original <title>, then the head/body/html tags.
html = html[html.index("</title>") + len("</title>"):]
for tag in (r"</head>\s*", r"<body[^>]*>\s*", r"</body>\s*", r"</html>\s*"):
    html, n = re.subn(tag, "", html, count=1)
    assert n == 1, f"missing {tag}"

head = title + '\n<meta name="claude:viewport-fit-sides" content="cover">'
open(args.out, "w", encoding="utf-8").write(head + html)
print(f"wrote {args.out}")
