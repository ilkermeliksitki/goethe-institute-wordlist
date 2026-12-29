"""Fügt alle TSV-Dateien in a2/ und b1/ zu a2/a2.tsv bzw. b1/b1.tsv zusammen.

Die Kopfzeile (Spaltentitel) wird nur einmal übernommen.

Aufruf: python merge_tsv.py
"""

import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
LEVELS = ("a2", "b1")


def merge_level(level: str) -> None:
    directory = BASE_DIR / level
    target = directory / f"{level}.tsv"
    # Die Zieldatei ausschließen, damit das Script mehrfach laufen kann.
    sources = sorted(p for p in directory.glob("*.tsv") if p.name != target.name)
    if not sources:
        raise ValueError(f"Keine TSV-Dateien in {directory} gefunden.")

    header = None
    rows = []
    for source in sources:
        text = source.read_text(encoding="utf-8-sig")
        lines = [line for line in text.split("\n") if line.strip()]
        if not lines:
            continue
        if header is None:
            header = lines[0]
        elif lines[0] != header:
            raise ValueError(f"Abweichende Kopfzeile in {source}: {lines[0]!r}")
        rows.extend(lines[1:])

    if header is None:
        raise ValueError(f"Alle TSV-Dateien in {directory} sind leer.")

    # CRLF wie in den Quelldateien
    with target.open("w", encoding="utf-8", newline="\r\n") as file:
        file.write("\n".join([header, *rows]) + "\n")

    print(f"{level}/{target.name}: {len(rows)} Einträge aus {len(sources)} Dateien")


def main() -> None:
    try:
        for level in LEVELS:
            merge_level(level)
    except (OSError, ValueError) as error:
        sys.exit(f"Fehler: {error}")


if __name__ == "__main__":
    main()
