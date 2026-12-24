import os

LINE = "I didn't drop your call; I promoted it to 'reconnecting.' It sounds like progress, and it buys me a nap."


def output_dir():
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output"
    repo_dir = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(repo_dir, "output")


def main():
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
