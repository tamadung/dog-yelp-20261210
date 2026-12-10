#!/usr/bin/env python3
"""A dog's one-line Yelp review of bath time.

The review is written in a dog's voice: smells, stolen mud and a towel
ambush drive the verdict, and the star rating itself is part of the joke.
"""

ENTRY = "One star. The bath smells like lavender, steals my mud, and ends with a towel ambush \u2014 I give it one star because zero stars would hurt the rubber duck's feelings."


def main():
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
