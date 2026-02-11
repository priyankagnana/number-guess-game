import random

def play_game():
    print("\n🎮 Welcome to Number Guessing Game")
    print("I am thinking of a number between 1 and 100")

    secret = random.randint(1, 100)
    attempts = 0

    while True:
        guess = int(input("Enter your guess: "))
        attempts += 1

        if guess < secret:
            print("📉 Too low!")
        elif guess > secret:
            print("📈 Too high!")
        else:
            print(f"🎉 Correct! You guessed in {attempts} attempts.")
            break


while True:
    play_game()
    again = input("Play again? (y/n): ").lower()
    if again != 'y':
        print("👋 Thanks for playing!")
        break
