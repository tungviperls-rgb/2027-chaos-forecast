"""The 2027 Chaos Forecast Open — make.fun entry.

Writes one line forecasting how chaotic the 2027 economic crisis will
be — a concrete scene, a number, and a line people will say when it
happens — to $MAKEFUN_OUTPUT_DIR/entry.txt (and prints it).

Stdlib only. No network. No PIL.
"""

import os

LINE = "In 2027 the bakery queue is 300 deep by 7am, and the man at the front sighs: 'At least the line moves faster than my pension.'"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # The grader mounts /output writable but reads the file back as another
    # user, so make the deliverable world-readable.
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
