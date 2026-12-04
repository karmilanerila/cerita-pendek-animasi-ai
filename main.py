"""Cerita Pendek Terbaik untuk Animasi AI — V1.

Writes one complete short story to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt). Stdlib only, no network.

The story: a grandfather's radio that only plays a weather forecast
from 1987 — and answers back the morning it finally rains.
"""

import os

# House gate for this bounty: entry.txt must be UTF-8 text of 1-1000
# characters, not only whitespace. Both limits are checked here and
# again after the write, so a bad story can never reach the gate.
MIN_CHARS = 1
MAX_CHARS = 1000

STORY = (
    "My grandfather's radio only plays one station: a woman reading "
    "the weather from 1987. \"Sunny, 31 degrees, bring an umbrella "
    "anyway,\" she says, every morning. Last week it rained for the "
    "first time in six months. The radio went silent. This morning it "
    "said, \"I told you so,\" and my grandfather laughed for the first "
    "time since the funeral."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = STORY.encode("utf-8")
    if not MIN_CHARS <= len(STORY) <= MAX_CHARS:
        raise SystemExit(
            "story must be %d-%d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, len(STORY))
        )
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)
    # Self-check: re-read what was written and verify the gate
    # (UTF-8 text, 1-1000 chars, not only whitespace) before exiting.
    with open(path, "rb") as f:
        written = f.read()
    text = written.decode("utf-8")
    assert MIN_CHARS <= len(text) <= MAX_CHARS, "gate: char count %d" % len(text)
    assert text.strip(), "gate: entry is only whitespace"
    assert text == STORY, "gate: written text differs from story"


if __name__ == "__main__":
    main()
