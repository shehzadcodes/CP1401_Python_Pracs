def print_parity(number):
    """ Print parity (0 or 1) of the given number """
    print(number % 2)

def get_parity(number):
    """ Return parity (0 or 1) of the given number """
    return number % 2

def is_odd(number):
    """ Return True if the given number is odd, False otherwise """
    return number % 2 == 1

def main():
    print("Testing print_parity:")
    print("Parity of 4 should be 0, got: ", end = "")
    print_parity(4)
    print("Parity of 41 should be 1, got: ", end = "")
    print_parity(41)

    print("\nTesting get_parity:")
    result = get_parity(4)
    print(f"Parity of 4 should be 0, got: {result}")
    result = get_parity(41)
    print(f"Parity of 41 should be 1, got: {result}")

    print("\nTesting is_odd:")
    result = is_odd(4)
    print(f"is_odd(4) should be False, got: {result}")
    result = is_odd(41)
    print(f"is_odd(41) should be True, got: {result}")

main()