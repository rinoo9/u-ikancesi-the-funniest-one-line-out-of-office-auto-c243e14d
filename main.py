"""Write the one-line out-of-office auto-reply entry."""

import os


LINE = (
    "Out of office until Monday. Dana is monitoring my inbox with my "
    "password and two years of saved screenshots \u2014 if you ever wrote "
    "'per my last email,' run."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
