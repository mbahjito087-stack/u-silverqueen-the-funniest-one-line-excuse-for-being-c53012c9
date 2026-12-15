#!/usr/bin/env python3
import os
LINE = "Sorry I'm late — I waved at my bus from across the street, and it waved back by leaving."
def render() -> str:
    text = LINE.strip()
    if not text or "\n" in text or "\r" in text:
        raise ValueError("excuse must be exactly one non-empty line")
    return text
def write_output(text: str) -> str:
    for base in ("/output", os.path.join(os.getcwd(), "output")):
        try:
            os.makedirs(base, exist_ok=True)
            path = os.path.join(base, "entry.txt")
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(text + "\n")
            return path
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or ./output")
def main() -> None:
    text = render()
    write_output(text)
    print(text)
if __name__ == "__main__":
    main()
