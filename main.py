import random

def guess_game():
    number = random.randint(1, 10)
    print("Maine 1 se 10 ke beech ek number socha hai. Guess karo!")

    while True:
        guess = int(input("Aapka guess: "))
        if guess == number:
            print("Wah! Aapne sahi guess kiya.")
            break
        else:
            print("Galat! Phir se try karein.")

if __name__ == "__main__":
    guess_game()