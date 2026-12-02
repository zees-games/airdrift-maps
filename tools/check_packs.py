#!/usr/bin/env python3
"""Publish gate: a staged pack may carry no texture that was decoded from a source map's pakfile (check_packs.py PACKS_DIR [id...]); the check is gs-map-convert's tools/check_packs.py.

gs-map-convert is a sibling checkout (`../gs-map-convert`, where gs-bootstrap clones it) or `$GS_MAP_CONVERT_PATH`.
"""

import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

for _p in (os.environ.get("GS_MAP_CONVERT_PATH", ""), os.path.join(ROOT, "..", "gs-map-convert")):
    if _p and os.path.isfile(os.path.join(_p, "tools", "check_packs.py")):
        sys.path.insert(0, os.path.join(_p, "tools"))
        break
else:
    sys.exit("check_packs: gs-map-convert (with tools/check_packs.py) was not found. Clone it beside this repository or set GS_MAP_CONVERT_PATH.")
import check_packs  # noqa: E402

sys.exit(check_packs.main(sys.argv[1:]))
