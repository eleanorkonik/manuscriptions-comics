"""Validate the two-style proof, or export the complete static reader.

    python3 reader.py
    python3 reader.py --check-site ../..
    python3 reader.py --export /path/to/a/new/folder
    python3 reader.py --single /path/to/a/new/book.html

The default check is read-only. The two exports contain the same page images.
The folder supports browser caching and lazy loading. The HTML file works offline.
"""
import argparse
import base64
import csv
import hashlib
import json
from html.parser import HTMLParser
from pathlib import Path
import re
import shutil

HERE = Path(__file__).resolve().parent
COLOR = HERE.parent / "reading-proof"
ASSETS = {"ink": HERE, "color": COLOR}
NAME = re.compile(r"(?:cover|page-[0-9a-zA-Z-]+)\.webp")


def check(ok, message):
    if not ok:
        raise ValueError(message)


def pages(path):
    with path.open(encoding="utf-8", newline="") as file:
        return list(csv.DictReader(file, delimiter="\t"))


def picture(path):
    data = path.read_bytes()
    check(data[:4] == b"RIFF" and data[8:12] == b"WEBP", f"Bad WebP in {path}")
    check(int.from_bytes(data[4:8], "little") + 8 == len(data), f"Truncated {path}")
    check(data[12:16] == b"VP8 " and data[23:26] == b"\x9d\x01\x2a", f"Expected VP8 in {path}")
    size = tuple(int.from_bytes(data[i:i+2], "little") & 16383 for i in (26, 28))
    check(size == (1086, 1448), f"Page size {size} in {path}")
    return hashlib.sha256(data).hexdigest()


class Reader(HTMLParser):
    def __init__(self):
        super().__init__()
        self.sheets = []
        self.words = []
        self.links = []
        self.pairs = []
        self.identifiers = set()

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a:
            check(a["id"] not in self.identifiers, f"Duplicate link target {a['id']}")
            self.identifiers.add(a["id"])
        if tag == "section" and "data-script" in a:
            self.sheets.append((a["id"], a["data-script"]))
        if tag == "section" and a.get("id", "").startswith("text-"):
            self.words.append(a["id"])
        if tag == "img" and "data-color" in a:
            check((a["width"], a["height"]) == ("1086", "1448") and a["alt"], "Missing image details")
            self.pairs.append((a["src"], a["data-color"]))
        if tag == "a" and a["href"].startswith("#"):
            self.links.append(a["href"][1:])


def verify(html):
    reader = Reader()
    reader.feed(html)
    reader.close()
    check(set(reader.links) <= reader.identifiers, "Broken jump link")
    order = [tuple(line.split("\t")) for line in (HERE / "proposed-order.tsv").read_text().splitlines()]
    count = len(order)
    check(count == 52 and not any(s.split(".")[0] == "20" for s, _ in order), "Unexpected reading order")
    expected = [("cover", "cover")] + [(f"page-{i}", s) for i, (s, _) in enumerate(order, 1)]
    check(reader.sheets == expected, "Reader order differs from the proposed order")
    check(reader.words == [f"text-{i}" for i in range(count + 1)], "Transcript order differs")
    check(len(reader.pairs) == count + 1, "Missing image pair")
    check([s for s in reader.links if s.startswith("page-")] ==
          [x for x, _ in expected[1:]] * 2, "Folio labels and page links disagree")
    seen = set()
    images = {}
    for j, (style, folder) in enumerate(ASSETS.items()):
        rows = pages(folder / "page-map.tsv")
        check([(r["script"], r["preview_asset"]) for r in rows] == order, f"Unexpected {style} map")
        for i, row in enumerate([{"draft": "cover.webp"}] + rows):
            name = row["draft"]
            check(NAME.fullmatch(name) and (i == 0) == (name == "cover.webp"), f"Bad name {name}")
            if i == 0 and style == "color":
                name = "cover-color.webp"
                src = HERE / name
            else:
                src = folder / name
            digest = picture(src)
            check(digest not in seen, f"Duplicate content at {src}")
            seen.add(digest)
            if i:
                check(row["reader"] == str(i) and row["sha256"] == digest, f"Check {src} against the map")
            url = ("../reading-proof/" if i and style == "color" else "") + name + "?v=" + digest[:12]
            check(reader.pairs[i][j] == url, f"Check the {style} URL at page {i}")
            images[url] = (style, src)
    # The published reader identifies sheets by script ID, including split pages.
    switch = (HERE / "site-switch.js").read_text(encoding="utf-8")
    source = re.search(r"const ink = new Map\((\[.*?\])\);", switch, re.S)
    check(source, "Cannot find the illustration map for the published reader")
    expected_ink = [[entry[1], [pair[0], pair[1].split("?v=")[1]]]
                    for entry, pair in zip(reader.sheets[1:], reader.pairs[1:])]
    check(json.loads(source[1]) == expected_ink, "Published reader map differs from the proof")
    return images


def check_site(root):
    """Check the optional website change as well as the independent proof."""
    root = root.resolve()
    site = (root / "index.html").read_text(encoding="utf-8")
    check((root / "reading-order.tsv").read_bytes() == (HERE / "proposed-order.tsv").read_bytes(),
          "The website order differs from this edition")
    for name in ("site-switch.css", "site-switch.js"):
        version = hashlib.sha256((HERE / name).read_bytes()).hexdigest()[:12]
        url = f'pages-drafts/ink-and-gold/{name}?v={version}'
        check(site.count(f'"{url}"') == 1, f"Missing or stale website link to {name}")
    sections = re.findall(r'<section class="page" id="page-(\d+)" data-script="([^"]+)">(.*?)</section>',
                          site, re.S)
    rows = pages(COLOR / "page-map.tsv")
    check(len(sections) == len(rows), "Unexpected website page count")
    for (number, script, content), row in zip(sections, rows):
        check((number, script) == (row["reader"], row["script"]), f"Website page {number} differs")
        name = row["preview_asset"]
        check(re.fullmatch(r"[\w.-]+\.webp", name), f"Bad website filename {name}")
        digest = hashlib.sha256((root / "assets" / name).read_bytes()).hexdigest()
        check(digest == row["sha256"], f"Review the changed color image at script {script}")
        url = f'assets/{name}?v={digest[:12]}'
        check(re.findall(r'<img\b[^>]*\bsrc="([^"]+)"', content) == [url],
              f"Stale website image at script {script}")
    print("Verified website links, version stamps and all 52 published color images.")


def replace_once(html, old, new):
    check(html.count(old) == 1, f"Expected exactly one occurrence of {old}")
    return html.replace(old, new)


def export(html, images, folder):
    folder.mkdir(parents=True, exist_ok=False)
    for style in ASSETS:
        (folder / "assets" / style).mkdir(parents=True)
    for url, (style, src) in images.items():
        rel = f"assets/{style}/{src.name}"
        shutil.copyfile(src, folder / rel)
        html = replace_once(html, '"' + url + '"', f'"{rel}?{url.split("?")[1]}"')
    for file in ("reader.js", "reader.css"):
        shutil.copyfile(HERE / file, folder / file)
    (folder / "index.html").write_text(html, encoding="utf-8")


def embed(html, images, output):
    css = (HERE / "reader.css").read_text(encoding="utf-8")
    js = (HERE / "reader.js").read_text(encoding="utf-8")
    html = replace_once(html, '<link rel="stylesheet" href="reader.css">', "<style>\n" + css + "\n</style>")
    html = replace_once(html, '<script src="reader.js"></script>', "<script>\n" + js + "\n</script>")
    refs = list(re.finditer(r'(?<=")(?:\.\./reading-proof/)?[\w.-]+\.webp\?v=[0-9a-f]{12}(?=")', html))
    check(len(refs) == len(images) and {m[0] for m in refs} == set(images), "Missing or duplicate image URL")
    output.parent.mkdir(parents=True, exist_ok=True)
    file = output.open("x", encoding="utf-8")
    try:
        with file:
            start = 0
            for match in refs:
                _, path = images[match[0]]
                file.write(html[start:match.start()])
                file.write("data:image/webp;base64,")
                file.write(base64.b64encode(path.read_bytes()).decode("ascii"))
                start = match.end()
            file.write(html[start:])
    except BaseException:
        output.unlink()
        raise


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    options = parser.add_mutually_exclusive_group()
    options.add_argument("--check-site", type=Path, metavar="WEBSITE_FOLDER")
    options.add_argument("--export", type=Path, metavar="NEW_FOLDER")
    options.add_argument("--single", type=Path, metavar="NEW_HTML")
    args = parser.parse_args()
    page = (HERE / "index.html").read_text(encoding="utf-8")
    files = verify(page)
    print(f"Verified {len(files)} illustrations, two covers and 52 matched story pages per edition.")
    if args.check_site:
        check_site(args.check_site)
    if args.export:
        export(page, files, args.export)
    if args.single:
        embed(page, files, args.single)
