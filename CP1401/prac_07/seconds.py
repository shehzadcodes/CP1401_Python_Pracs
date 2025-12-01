def format_minutes_seconds(seconds):
    minutes = seconds // 60
    remaining_seconds = seconds % 60
    return f"{minutes}m {remaining_seconds}s"

def main():
    for seconds in range (0, 3200, 635):
        formatted = format_minutes_seconds(seconds)
        print(f"{seconds} seconds is {formatted} ")

    print()

    favourite = int(input("Favourite duration in seconds: "))
    formatted_favourite = format_minutes_seconds(favourite)
    print(f"You love {formatted_favourite}.")

main()