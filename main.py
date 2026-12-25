import os

# Miso keeps the promise, and the shoes stay warm under her.
ENTRY = 'Sorry I\'m late, Ms. Hart. Last night I told Miso, "Your spot is your spot." She sat on my shoes, warming them, wouldn\'t budge, and quoted me with her eyes.'


def main():
    candidates = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        candidates.append(env_dir)
    candidates.append("/output")
    candidates.append("./output")
    for out_dir in candidates:
        try:
            os.makedirs(out_dir, exist_ok=True)
            with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
                f.write(ENTRY)
            return
        except OSError:
            continue
    raise SystemExit("no writable output directory")


if __name__ == "__main__":
    main()
