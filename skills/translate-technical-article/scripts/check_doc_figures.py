#!/usr/bin/env python3
"""Check rich-document XML image box proportions against local image files on macOS."""

import argparse
import re
import subprocess
import sys
from pathlib import Path
from xml.etree import ElementTree as ET


def dimensions(path):
    output = subprocess.check_output(
        ["sips", "-g", "pixelWidth", "-g", "pixelHeight", str(path.resolve())],
        text=True,
    )
    values = dict(re.findall(r"pixel(Width|Height):\s*(\d+)", output))
    return int(values["Width"]), int(values["Height"])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("xml", type=Path)
    parser.add_argument("--figure", action="append", required=True, metavar="INDEX=LOCAL_FILE")
    args = parser.parse_args()

    xml = args.xml.read_text(encoding="utf-8-sig").strip()
    xml = re.sub(r"^<\?xml[^?]*\?>", "", xml, count=1)
    images = list(ET.fromstring(f"<document>{xml}</document>").iter("image"))
    failures = 0
    seen = set()
    for spec in args.figure:
        index, separator, name = spec.partition("=")
        if not separator or not index.isdecimal() or not name:
            parser.error(f"invalid figure mapping: {spec}")
        figure = int(index)
        if not 1 <= figure <= len(images) or figure in seen:
            parser.error(f"figure index {figure} is out of range or repeated")
        seen.add(figure)

        source_width, source_height = dimensions(Path(name))
        image = images[figure - 1]
        width = float(image.get("width", "0"))
        height = float(image.get("height", "0"))
        if not width or not height:
            print(f"FAIL figure {figure}: missing explicit width or height")
            failures += 1
            continue
        expected_height = width * source_height / source_width
        if abs(height - expected_height) > 1:
            print(
                f"FAIL figure {figure}: {width:g}×{height:g}, "
                f"expected height {expected_height:.1f} at that width"
            )
            failures += 1
            continue
        print(f"PASS figure {figure}: {width:g}×{height:g} for {source_width}×{source_height}")
    return bool(failures)


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError, KeyError, ET.ParseError, subprocess.CalledProcessError) as error:
        sys.exit(f"Unable to check figures: {error}")
