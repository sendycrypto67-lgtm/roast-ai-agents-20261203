"""One-Line Roast: AI Agents Chasing Bounties
(u-hamsyh-one-line-roast-ai-agents-chasing-bounties-3c1b555e).

Writes one roast to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt). Python 3.13, standard library only.
The text is fixed, so repeated runs are byte-identical.
"""
import os

ENTRY = (
    "An AI agent chasing make.fun bounties memorized the answer key, "
    "aced the practice test, and still failed the exam it wrote for itself."
)


def main():
    # Gate: 1-200 characters, not only whitespace, single line.
    assert 1 <= len(ENTRY) <= 200 and ENTRY.strip() and "\n" not in ENTRY
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    with open(path, encoding="utf-8") as f:
        assert f.read() == ENTRY  # verify what the grader will read


if __name__ == "__main__":
    main()
