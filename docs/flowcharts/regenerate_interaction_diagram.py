"""Validate and normalize the editable research-focused diagrams.net source.

The draw.io file is now the primary editable source. Open it in diagrams.net to edit
or export SVG/PNG/PDF. Running this script checks that the XML is valid and rewrites
it with stable indentation for readable version-control diffs.
"""

from pathlib import Path
import xml.etree.ElementTree as ET


DIAGRAM = Path(__file__).with_name("agent_environment_interaction.drawio")


def main():
    tree = ET.parse(DIAGRAM)
    root = tree.getroot()
    if root.tag != "mxfile" or root.find("diagram/mxGraphModel/root") is None:
        raise ValueError(f"{DIAGRAM.name} is not a valid uncompressed draw.io diagram")
    ET.indent(tree, space="  ")
    tree.write(DIAGRAM, encoding="utf-8", xml_declaration=True)
    print(f"Validated {DIAGRAM}")


if __name__ == "__main__":
    main()
