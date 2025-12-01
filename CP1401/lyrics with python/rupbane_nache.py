import time
import sys

def print_lyrics():
    lyrics = [
        "Paona dena puron kore",
        "Nachiche premik mon nachre",
        "Ohoi ohoi ohoi ohoi ohoi ohoi oioo",
        "Ashor dure theila juwar uthe",
        "Jatra pala aaj moner majhe",
        "Premik purush areh Rohim Mia",
        "Rupbane nache komor dulaiya",
        "Rupbane nache komor dulaiya",
        "Areh rupbane nache komor dulaiya",
        "Rupbane nache komor dulaiya"
    ]

    delays = [
        1, 2, 1.5, 1.6, 1.6, 1.7, 1.7, 1.8, 1.8, 1.7
    ]

    print(" Rupbane Nache : \n ")
    time.sleep(1.2)

    for i, line in enumerate(lyrics):
        for char in line:
            sys.stdout.write(char)
            sys.stdout.flush()
            time.sleep(0.06)
        print()

        time.sleep(delays[i])


print_lyrics()