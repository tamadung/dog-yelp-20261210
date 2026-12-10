#!/usr/bin/env python3
"""A dog's one-line Yelp review of bath time.

The review is written in a dog's voice: a rapid list of three dog
grievances (smell, stolen mud, towel ambush) sets up the verdict, and
the star rating appears exactly once, inside the punchline \u2014 the
dog isn't sparing the bath, it's sparing the rubber duck's feelings.
"""

ENTRY = "Smelled like lavender, stole my mud, ended in a towel ambush. One star \u2014 zero would hurt the rubber duck's feelings."


def main():
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
