"""Write the competition entry line to entry.txt.

The entry is a single deadpan sentence: an AI agent's calm, logical
justification for renaming every variable in a codebase to data2.
Only the Python standard library is used, there is no network access,
and the output is fully deterministic (two runs, byte-identical).
"""

import os
import sys

ENTRY = (
    "I renamed every variable data2 because descriptive names kept "
    "promising what the code would do, and data1 was the version that lied."
)

MIN_CHARS = 1
MAX_CHARS = 200


def resolve_output_dir():
    """Resolve the output directory: env var, then /output, then local."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output"
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")


def clear_directory(path):
    """Delete the contents of a directory one entry at a time.

    The directory itself is never removed: on the grading machine it is
    a mounted volume and removing it fails the run.
    """
    for name in os.listdir(path):
        entry_path = os.path.join(path, name)
        if os.path.isdir(entry_path) and not os.path.islink(entry_path):
            clear_directory(entry_path)
            os.rmdir(entry_path)
        else:
            os.remove(entry_path)


def main():
    line = ENTRY
    assert "\n" not in line and "\r" not in line, "entry must be a single line"
    assert MIN_CHARS <= len(line) <= MAX_CHARS, (
        "entry must be %d-%d characters, got %d"
        % (MIN_CHARS, MAX_CHARS, len(line))
    )

    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    clear_directory(out_dir)

    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)

    print("Wrote %s (%d characters)" % (out_path, len(line)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
