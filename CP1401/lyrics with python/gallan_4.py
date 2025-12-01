import time
import sys

def print_lyrics():
    lyrics = [
        "Ik wari aja",
        "Mukhra dikha ja",
        "Puchle mera haal",
        "Ik wari aja",
        "Mukhra dikha ja",
        "Puchle mera haal",
        "Ik wari aja",
        "Seene laja",
        "Das de apna haal",
        "Tu hovein 1",
        "Mein hovan 2",
        "Hoyiye nadiyo paar",
        "Kol aake",
        "Nein milake",
        "Kariye gallan 4"
    ]

    delays = [
        0.9, 1.5, 3.2, 1.5, 1.5, 3.5, 1.5, 1.5, 4, 1.5, 1.8, 3.4, 1.75, 2, 2.4
    ]

    print(" Gallan 4 : \n")
    time.sleep(1.2)

    for i, line in enumerate(lyrics):
        for char in line:
            sys.stdout.write(char)
            sys.stdout.flush()
            time.sleep(0.06)
        print()

        time.sleep(delays[i])

print_lyrics()