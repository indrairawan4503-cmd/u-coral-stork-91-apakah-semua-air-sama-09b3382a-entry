#!/usr/bin/env python3
"""Entry for make.fun bounty 'Apakah semua air sama?' (variant C).

Writes one line (Bahasa Indonesia, 129 chars, no trailing newline) to
/output/entry.txt first, then best-effort copy to ./entry.txt.
Deterministic, no network, no secrets.
"""

import os
import shutil

ENTRY = (
    "Sama \u2014 H2O di botol Rp50 ribu dan di keran tetap H2O; "
    "yang kau beli bukan airnya, tapi label yang membuat hausmu terasa istimewa."
)


def main() -> None:
    data = ENTRY.encode("utf-8")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as f:
        f.write(data)
    try:
        shutil.copyfile("/output/entry.txt", "entry.txt")
    except Exception:
        pass


if __name__ == "__main__":
    main()
