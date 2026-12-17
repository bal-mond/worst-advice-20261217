"""One Line: The Worst Advice You Ever Actually Followed entry.

Writes one confessional line to /output/entry.txt, per the bounty
contract: UTF-8 text of 1-140 characters, not only white space.

Line choice, against the published judge brief (funny first, then
specific concrete advice plus damage, original, punchy): crowded
angles (crypto, texting an ex, tattoos, quitting a job, gas-station
sushi) were rejected as likely duplicates. Runners-up were a
superglued cracked tooth that sealed both lips through the writer's
own wedding vows, and a winged best-man speech that toasted the
bride's ex by name to applause from only the ex. The winner is a
long-con confession instead: the quoted advice is concrete, the
damage escalates over three years and a wedding, the Ohio in-laws
make the trap specific, and "back to London" lands the cost — an
identity the writer still cannot drop — on the last words.
"""

import os

LINE = (
    "'Fake a British accent—Americans love it.' Three years and a "
    "wedding later, my Ohio in-laws still ask when we're moving "
    "back to London."
)


def validate(line: str) -> str:
    """Enforce the gate locally so a bad edit fails before grading."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be only white space")
    if not 1 <= len(line) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(line)}")
    line.encode("utf-8")  # raises if not encodable as UTF-8
    return line


def main() -> None:
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
