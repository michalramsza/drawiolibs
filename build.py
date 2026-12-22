#!/usr/bin/env python3
"""Build draw.io libraries: src/<library>/*.xml -> dist/<library>.xml

Each source file is a plain <mxGraphModel> holding one element. Files are
added in name order; "10-labelled-transition.xml" gets the title
"Labelled transition".
"""
import json
import re
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def build_entry(path):
    model = ET.parse(path).getroot()
    if model.tag != "mxGraphModel":
        raise SystemExit(f"{path}: root element must be <mxGraphModel>")
    # The element's size is that of its main shape: the first vertex on the layer.
    shape = model.find("root/mxCell[@parent='1'][@vertex='1']/mxGeometry")
    if shape is None:
        raise SystemExit(f"{path}: no vertex with parent='1'")
    for node in model.iter():  # drop indentation used for readability
        node.text = node.tail = None
    title = re.sub(r"^\d+-", "", path.stem).replace("-", " ").capitalize()
    return {
        "xml": ET.tostring(model, encoding="unicode"),
        "w": float(shape.get("width")),
        "h": float(shape.get("height")),
        "aspect": "fixed",
        "title": title,
    }


def main():
    (ROOT / "dist").mkdir(exist_ok=True)
    for folder in sorted(p for p in (ROOT / "src").iterdir() if p.is_dir()):
        entries = [build_entry(p) for p in sorted(folder.glob("*.xml"))]
        text = json.dumps(entries, indent=1, ensure_ascii=False)
        # The JSON is the text content of an XML element, so escape it.
        text = text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
        out = ROOT / "dist" / f"{folder.name}.xml"
        out.write_text(f"<mxlibrary>{text}</mxlibrary>\n", encoding="utf-8")
        print(f"{out.relative_to(ROOT)}: {len(entries)} elements")


if __name__ == "__main__":
    main()
