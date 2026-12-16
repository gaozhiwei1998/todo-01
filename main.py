"""The 2024 TODO Alibi - make.fun entry.

Writes the entry text to /output/entry.txt (gate: 200 characters).

The alibi for an ancient TODO has to sound like every developer's
confession: it is no longer a task, it is infrastructure. Calling
it load-bearing turns neglect into architecture in one word.
"""
import os

# Rationale for this exact wording:
# - Dating it 2024 makes the neglect specific and instantly
#   recognisable to anyone who has inherited a codebase.
# - "Load-bearing" borrows construction language, implying the
#   whole structure collapses if someone finally fixes it.
# - Counting three features, two workarounds and one onboarding
#   gives the dependency list a comic, escalating specificity.
# - The junior's onboarding is the human cost: new hires are
#   taught around the TODO instead of through it.
# - "All depend on nobody fixing it" flips the usual goal, so
#   inaction becomes the thing being actively maintained.
# - One sentence keeps it a one-liner alibi rather than a story,
#   and it sits comfortably inside the 200-character gate.
LINE = "That 2024 TODO is load-bearing now: three features, two workarounds and one junior's onboarding all depend on nobody fixing it."
GATE = 200


def write_entry(line, out_dir):
    """Validate the entry against the gate, then write entry.txt."""
    text = line.strip()
    if not text:
        raise ValueError("line is empty")
    if len(text) > GATE:
        raise ValueError("line is over the gate")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as stream:
        stream.write(text)
    return path


def main():
    write_entry(LINE, os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


if __name__ == "__main__":
    main()
