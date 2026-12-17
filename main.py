"""Smart fridge entry: writes the fridge's 2 AM group-chat message."""

import os

LINE = (
    "Family group chat, 2 AM, fourth opening: Dad's labeled leftovers "
    "are gone, he is holding the empty container, and he just whispered, "
    '"do not tell Mom."'
)


def validate(line: str) -> str:
    """Gate check: UTF-8 text, 1-180 characters, a single sentence line."""
    if not 1 <= len(line) <= 180:
        raise ValueError(f"line must be 1-180 characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not line.strip():
        raise ValueError("line must not be only white space")
    if "http://" in line or "https://" in line or "www." in line:
        raise ValueError("line must not contain links")
    # Premise guard: the 2 AM fourth opening reported to the group chat
    # must stay explicit, or the line stops answering the bounty.
    for beat in ("group chat", "2 AM", "fourth opening"):
        if beat not in line:
            raise ValueError(f"line is missing premise beat: {beat}")
    line.encode("utf-8")  # raises if not encodable
    return line


def main() -> None:
    line = validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
