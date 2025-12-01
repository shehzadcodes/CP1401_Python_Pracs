import time
import sys

def print_lyrics():
    lyrics = [
        "Mein ab kyun hosh may aata nehi",
        "Sukoon ye dil kyun paata nehi",
        "Kyun torun khud se jo they waadey",
        "Ke ab yeh ishq nibhaana nehi?",
        "Mein morun tum se jo yeh chehra",
        "Dobara nazar milana nehi",
        "Yeh duniya jaane mera dard",
        "Tujhe yeh nazar kyun aata nehi?",
        "Soneya yu tera sharmana meri jaan na lele",
        "Kaan ke piche zulf chupana meri jaan kya kehnay",
        "Zaalima tauba tera nakhra iske war kya kehne?",
        "Tham ke bethe dil ko ghayal kaheen har na bethein"
    ]

    delays = [
        0.3, 0.3, 0.4, 0.3, 0.3, 0.6, 0.8, 0.8, 1.75, 1.68, 1.83, 1.6
    ]

    print(" Pal Pal : \n ")
    time.sleep(1.2)

    for i, line in enumerate(lyrics):
        for char in line:
            sys.stdout.write(char)
            sys.stdout.flush()
            time.sleep(0.06)
        print()

        time.sleep(delays[i])

print_lyrics()