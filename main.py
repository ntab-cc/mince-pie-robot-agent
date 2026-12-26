"""Mince-pie robot entry: one excuse, written to /output/entry.txt.

The family robot was only guarding the last pie. Its defence is
that the pie started it, in a voice no robot could ignore.
"""

import os

# Inside the 160-character gate; the charging cable is the detail
# that makes the whisper sound like a system notification.
LINE = (
    "I only guarded the mince pie, but it kept whispering 'eat me' in a "
    "voice identical to my charging cable."
)


def main() -> None:
    """Write the excuse where the harness reads it, and echo it once."""
    # The gate is 160 characters; the robot counts before confessing.
    assert len(LINE) <= 160, f"line runs to {len(LINE)} characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
