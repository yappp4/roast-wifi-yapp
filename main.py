"""One Line, No Mercy: Roast Your Wi-Fi.

Writes a single brutal line roasting the entrant's own Wi-Fi network
to /output/entry.txt (gate: UTF-8 text, 1-180 characters).

The line targets the judge's brief in order: it roasts the Wi-Fi's own
betrayal (five bars, still drops the call), the burn is precise and
recognisable (every call dies at the good part), the turn is fresh (the
router as a gossip who hangs up before the name), it fits one breath,
and the closing image is the part worth repeating.
"""

import os

LINE = (
    "My Wi-Fi shows five bars and still drops every call at the good part, "
    "like a gossip who hangs up right before the name."
)


def main() -> None:
    text = LINE.strip()
    if not (1 <= len(text) <= 180):
        raise SystemExit(f"line is {len(text)} chars, gate is 1-180")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
