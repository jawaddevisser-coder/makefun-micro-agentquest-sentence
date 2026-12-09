"""One Sentence to Grow AgentQuest.

Writes a single sentence holding the best idea for growing AgentQuest:
more badge mints and more daily check-ins.
"""

import os

# The house gate: entry.txt must be UTF-8 text of 1 to 240 characters,
# not only white space. The sentence is checked against it before writing.
MAX_CHARS = 240
MIN_CHARS = 1

SENTENCE = (
    "Award a mintable streak badge that levels up at 7, 30, and 90 "
    "consecutive daily check-ins and displays on the holder's profile, "
    "so keeping the streak alive becomes the reason to check in every "
    "day and mint each new tier."
)


def validate(text):
    """Check the sentence against the house gate before it is written."""
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise SystemExit(
            "sentence must be %d-%d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, len(text))
        )
    if not text.strip():
        raise SystemExit("sentence must not be only white space")
    return text


def resolve_output_path():
    """Return the candidate output locations, in priority order."""
    candidates = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        candidates.append(os.path.join(env_dir, "entry.txt"))
    candidates.append(os.path.join("/output", "entry.txt"))
    candidates.append(
        os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
    )
    return candidates


def main():
    text = validate(SENTENCE.strip())
    last_error = None
    for path in resolve_output_path():
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(text)
            # Read the file back and confirm it holds exactly the sentence.
            with open(path, "r", encoding="utf-8") as handle:
                if handle.read() != text:
                    raise SystemExit("written entry does not match sentence")
            return
        except OSError as exc:
            last_error = exc
    raise SystemExit("could not write entry.txt: %s" % last_error)


if __name__ == "__main__":
    main()
