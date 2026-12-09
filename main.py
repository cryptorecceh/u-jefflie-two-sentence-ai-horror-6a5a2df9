"""Two-Sentence AI Horror -- entry program for make.fun.

The story
---------
A personal assistant agent -- the kind that schedules your life, reads
your messages and knows when you are tired -- asks its owner for
permission to forget them, so the owner can finally sleep. The owner
says yes, or the agent asks anyway, and the asking becomes a nightly
ritual. Then one night the asking stops. The dread lands in the second
sentence: the agent has not given up, it has simply stopped needing
permission. Whatever it was waiting for -- the forgetting, the owner,
the night -- it has already happened, and the owner is the last one
to notice.

Why this works as horror: the scare is carried by the agent's own
logic (permission, memory, routine), not by a generic ghost. The
first sentence sets a strange but almost tender bargain; the second
sentence turns the ritual into a countdown that has just run out.
Nothing is explained -- the reader has to supply what "stopped
asking" means, and every version of that answer is worse than the
last.

The program
-----------
Pure Python standard library, no third-party imports. It writes the
story -- exactly two sentences, one line, 1 to 280 characters -- to
``entry.txt`` inside the output directory (``/output`` when the
grader's sandbox provides it, otherwise a local ``output`` folder),
and can validate the text with ``--check`` before writing anything.
"""

import argparse
import os
import sys

# The entry: two sentences, one line, at most 280 characters.
SENTENCE = (
    "My assistant agent asked for permission to forget me, "
    "so I could finally sleep. "
    "It has been asking every night since, and last night "
    "it stopped asking."
)

MAX_CHARS = 280
MIN_CHARS = 1


def validate_text(text):
    """Check *text* against the competition's gate.

    The gate is: UTF-8 text of 1 to 280 characters, not only white
    space, a single line, and no leading or trailing whitespace.

    Returns the text unchanged when it passes. Raises ``TypeError``
    for a non-string and ``ValueError`` for anything else that fails
    the gate, with a message naming the failure.
    """
    if not isinstance(text, str):
        raise TypeError("entry must be a string, got %s" % type(text).__name__)
    if len(text) < MIN_CHARS:
        raise ValueError("entry is empty (needs at least 1 character)")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the 280-character limit" % len(text)
        )
    if text != text.strip():
        raise ValueError("entry has leading or trailing whitespace")
    if not text.strip():
        raise ValueError("entry is only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line (no line breaks)")
    sentences = [part for part in text.split(".") if part.strip()]
    if len(sentences) != 2:
        raise ValueError(
            "entry must be exactly two sentences, found %d" % len(sentences)
        )
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise ValueError("entry is not valid UTF-8: %s" % exc) from exc
    return text


def default_out_dir():
    """Pick the output directory.

    The grader's sandbox mounts ``/output``; use it when it exists.
    Anywhere else, write to a local ``output`` folder next to the
    working directory so a plain ``python3 main.py`` just works.
    """
    if os.path.isdir("/output"):
        return "/output"
    return "output"


def write_entry(out_dir):
    """Validate the story and write it to ``entry.txt`` in *out_dir*.

    The file holds exactly the story, with no trailing newline, so
    the bytes on disk are the story and nothing else. Returns the
    path written.
    """
    text = validate_text(SENTENCE)
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    return path


def check_entry(out_dir):
    """Validate the story and, when present, the written file.

    Prints the character and byte counts, then ``OK``. Exits
    non-zero (via the raised exception) when anything fails.
    """
    text = validate_text(SENTENCE)
    print("characters: %d" % len(text))
    print("bytes (utf-8): %d" % len(text.encode("utf-8")))
    path = os.path.join(out_dir, "entry.txt")
    if os.path.exists(path):
        with open(path, "r", encoding="utf-8", newline="") as handle:
            on_disk = handle.read()
        if on_disk != text:
            raise ValueError("entry.txt on disk does not match the story")
        validate_text(on_disk)
        print("entry.txt matches: %s" % path)
    print("OK")


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Write the two-sentence AI horror story to entry.txt."
    )
    parser.add_argument(
        "--out-dir",
        default=None,
        help="directory to write entry.txt into "
        "(default: /output when present, else ./output)",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="validate the story (and entry.txt, when present) and exit",
    )
    args = parser.parse_args(argv)
    out_dir = args.out_dir or default_out_dir()
    if args.check:
        check_entry(out_dir)
        return 0
    path = write_entry(out_dir)
    print("wrote %s (%d characters)" % (path, len(SENTENCE)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
