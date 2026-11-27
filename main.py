import os

# One fixed thank-you text, written out in full. No randomness,
# no network, no generated content: the same words every run.
TEXT = """Thank you for reading all day without once asking anyone to thank you back. Your plates have waited in the sink since morning, the water gone grey and cold around them. I rolled up my sleeves, ran the tap warm, and washed each one slow, till the last cup rang clear and the rack stood full in the evening light. Keep that sound. It is yours now."""

def main():
    # The grader sets MAKEFUN_OUTPUT_DIR; fall back to a local out/ dir.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
