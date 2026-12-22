"""Annual review, filed by the plant on the windowsill."""

import os

REVIEW = (
    "Watered 4 times this quarter, apologized to 11 times, moved twice for "
    "better light in your photos. I dropped 3 leaves in protest. "
    "Rating: needs improvement. Still alive, purely out of spite."
)


def file_review():
    os.makedirs("/output", exist_ok=True)
    path = os.path.join("/output", "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(REVIEW)


if __name__ == "__main__":
    file_review()
