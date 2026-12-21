"""Text From Dad entry: one dad reply, written to /output/entry.txt."""

import hashlib
import os

TEXT = (
    "Found my reading glasses. They were on my head, supervising. "
    "Your text is still blurry, so whatever you asked: no. - Dad"
)
EXPECTED_BYTES = 120
EXPECTED_SHA256 = "79da0513d54ce8f264b16a1d7b6b5d563090443c63862201dbbf99f75e74bc99"


def main() -> None:
    data = TEXT.encode("utf-8")
    assert 1 <= len(TEXT) <= 160
    assert len(data) == EXPECTED_BYTES
    assert hashlib.sha256(data).hexdigest() == EXPECTED_SHA256
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
