from config.config import MIN_NUMBER, MAX_NUMBER


def print_menu(guess):
    print(f"\nMen {guess} deb o'ylayman.")
    print("Bu son:")
    print("1. Katta")
    print("2. Kichik")
    print("3. To'g'ri")


def get_user_input():
    user_input = input("Javobingiz (1/2/3): ")
    while user_input not in ["1", "2", "3"]:
        user_input = input("Iltimos, 1, 2 yoki 3 ni tanlang: ")
    return user_input


def main():
    print("Son topish o'yini!")
    print(f"{MIN_NUMBER} dan {MAX_NUMBER} gacha bo'lgan sondan bittasini o'yla. Menga aytma.")

    low = MIN_NUMBER
    high = MAX_NUMBER
    attempts = 0

    while low <= high:
        guess = (low + high) // 2
        attempts += 1

        print_menu(guess)
        user_input = get_user_input()

        if user_input == "1":
            high = guess - 1
        elif user_input == "2":
            low = guess + 1
        else:
            print(f"\nTabriklayman! Men {attempts} urinishda topdim!")
            break

if __name__ == "__main__":
    main()