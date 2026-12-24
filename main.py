"""Write a one line Wi Fi excuse to entry.txt.

The joke is the router reframing a dropped call as a promotion to
reconnecting, which sounds like progress while it quietly buys itself
a nap. Running this module writes that single line, followed by one
newline, to entry.txt in the chosen output directory. Nothing else is
printed or written, and the output is deterministic.
"""

import os

LINE = "I didn't drop your call; I promoted it to 'reconnecting.' It sounds like progress, and it buys me a nap."
ENTRY_FILENAME = "entry.txt"


def output_dir():
    """Return the first usable output directory, in preference order."""
    # Fallback order: explicit env dir, then /output, then repo output.
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if env_dir:
        return env_dir
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output"
    repo_dir = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(repo_dir, "output")


def main():
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, ENTRY_FILENAME)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
