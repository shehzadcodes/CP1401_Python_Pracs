import time
import sys

def print_lyrics():
    lyrics = [
        "Char charaag tere.. baran hameshaaa",
        "Char charaag tere.. baran hameshaa",
        "Char charaag tere.. baran hameshaa",
        "Panjwa mein baaran aayi bala jhoole laalan",
        "O panjwa mein bhaaraaan..",
        "O panjwa mein baaran aayi bala jhoole laalan",
        "Sindri daaa",
        "Sehvan da sakhi Shahbaaz Qalandar!",
        "Dama dam mast qalandar",
        "Ali dam dam de andar",
        "Dama dam mast qalandar",
        "Ali da pehla number",
        "O laal meriii",
        "Oooooo laal merii"
    ]

    delays = [
        7, 2.5, 2.5, 3, 4.8, 2.8, 2.2, 1.8, 1, 1, 1, 1, 1, 1
    ]

    print(" Now Playing - Mast Qalandar : \n ")
    time.sleep(1.2)

    for i, line in enumerate(lyrics):
        for char in line:
            sys.stdout.write(char)
            sys.stdout.flush()
            time.sleep(0.06)
        print()

        time.sleep(delays[i])


print_lyrics()