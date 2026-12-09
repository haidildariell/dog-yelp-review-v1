"""A Dog's One-Line Yelp Review.

Writes one Yelp review, written by a dog, to entry.txt.
"""

import argparse
import os


SETUP = "Gary the mailman smells like 400 envelopes and vanilla"
MIDDLE = "never throws the ball, and flees shrieking daily"
PUNCHLINE = "5 stars, finest cardio client I've ever trained."


def review_text():
    return SETUP + ", " + MIDDLE + "\u2014" + PUNCHLINE


def output_dir():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output-dir", default=None)
    args = parser.parse_args()
    if args.output_dir:
        return args.output_dir
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    return "/output"


def main():
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    text = review_text()
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
