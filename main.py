# Bathroom mirror note entry.
# One line, left where the right person finds it first thing:
# the last clean towel goes to them, the swampy one stays with me.
import os
import stat

NOTE = "Last clean towel's yours; mine smells like a swimming pool closed in 2019, and I'd do it again."


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(NOTE + "\n")
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(NOTE)


if __name__ == "__main__":
    main()
