import os

ENTRY = (
    "I'm out of office until Monday; my inbox is guarded by an AI "
    "that replies 'per my last email' to everyone, including me, "
    "so good luck to us both, Dave."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
