"""Check simple inline local Markdown file links. Ignore anchors, URLs and code blocks."""
import argparse
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit


def links(text):
    fence = None
    for number, line in enumerate(text.splitlines(), 1):
        marker = re.match(r"^ {0,3}(`{3,}|~{3,})", line)
        if fence:
            if marker and marker[1].startswith(fence) and not line[marker.end():].strip():
                fence = None
            continue
        if marker:
            fence = marker[1]
            continue
        line = re.sub(r"`[^`]*`", "", line)
        for match in re.finditer(r"\]\(\s*(?:<([^>]+)>|([^\s()]+))(?=\s|\))", line):
            yield number, match[1] or match[2]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", nargs="+", type=Path)
    failed = False
    count = 0
    for file in parser.parse_args().files:
        try:
            for number, target in links(file.read_text(encoding="utf-8")):
                url = urlsplit(target)
                if url.scheme or url.netloc or not url.path or url.path.startswith("/"):
                    continue
                count += 1
                if not (file.parent / unquote(url.path)).exists():
                    print(f"{file}:{number} missing {target}", file=sys.stderr)
                    failed = True
        except (OSError, ValueError) as error:
            print(f"{file} {error}", file=sys.stderr)
            failed = True
    print(f"Checked {count} relative paths")
    return int(failed or not count)


if __name__ == "__main__":
    sys.exit(main())
