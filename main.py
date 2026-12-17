"""Cat's Out-of-Office entry for make.fun.

Writes one short auto-reply line, in a cat's voice, to the output file
the grader reads. Deterministic and standard-library only: the same
line every run, no network, no randomness, no input files.
"""

import os

LINE = (
    "Out of office: my human is on vacation, so I knocked your email "
    "off the desk. If it was urgent, it will land on its feet."
)


def output_path():
    """Where the grader expects the entry, with a local fallback.

    The sandbox provides /output; on a developer machine that
    directory usually does not exist, so fall back to entry.txt in
    the current directory to keep local runs harmless and checkable.
    """
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir and os.path.isdir(env_dir):
        return os.path.join(env_dir, "entry.txt")
    if os.path.isdir("/output"):
        return os.path.join("/output", "entry.txt")
    return os.path.join(os.getcwd(), "entry.txt")


def main():
    line = LINE.strip()
    # The gate wants 1-200 UTF-8 characters, not only whitespace.
    assert 1 <= len(line) <= 200
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
