"""Build the hostable site: wraps index.html (the page source) into docs/index.html.

Run `python3 build.py` after editing index.html. GitHub Pages serves the docs/ folder.
"""
from pathlib import Path

root = Path(__file__).parent
src = (root / "index.html").read_text()
head, body = src.split("<!-- end head -->", 1)
out = (
    '<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
    '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
    + head.strip() + "\n</head>\n<body>\n" + body.strip() + "\n</body>\n</html>\n"
)
(root / "docs").mkdir(exist_ok=True)
(root / "docs" / "index.html").write_text(out)
print(f"Wrote docs/index.html ({len(out):,} bytes)")
