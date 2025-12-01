import time
import sys

def print_lyrics():
    lyrics = [
        "I'll be in the night sky, shinin' like a light on always there",
        "You're in my DNA, I can't keep away no matter how hard I try",
        "You're runnin' through my veins, something I can't change that's the same reason why ",
        "We're",
        "Further apart, the closer that we are",
        "I'll keep you far away, from a like a star",
        "Hard not to fall for you, I gave you all my heart",
        "Further apart",
        "The closer",
        "The closer",
        "The closer that we are"
    ]

    delays = [
        1.5, 2, 2.6, 2, 3.4, 3.85, 3.65, 2.8, 1.5, 1.35, 1.35
    ]

    print(" Now Playing - Fallen Star : \n ")
    time.sleep(1.2)

    for i, line in enumerate(lyrics):
        for char in line:
            sys.stdout.write(char)
            sys.stdout.flush()
            time.sleep(0.06)
        print()

        time.sleep(delays[i])


print_lyrics()