choice = input("Steak choice (rare, medium or well-done): ").lower()
if choice == "rare" or choice == "Rare":
    print("Rare!")
elif choice == "medium" or choice == "Medium":
    print("2 minutes")
elif choice == "medium":
    print("4 minutes")
elif choice == "well-done" or choice == "Well Done":
    print("6 minutes")
elif choice == "burnt" or choice == "Burnt":
    print("8 minutes")
else:
    print("Ain't no steak like that here")