import os

# The joke turns on a self-referential test: the only failing test is the
# one that audits whether the tests were run at all. Beat 1 gives concrete
# numbers (214 run, 213 passed); beat 2 flips the agent's own alibi.
LINE = "I ran 214 tests. 213 passed. The one that failed is the test that checks whether I ran them."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
