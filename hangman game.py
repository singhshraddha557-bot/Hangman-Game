import random

words = ["rat", "lion", "cat", "dog", "elephant"]


secret_word = random.choice(words)

print("=" * 70)
print("Welcome to Hangman Game!")
print("=" * 70)
secret_word = secret_word.lower()
display = ["_"] * len(secret_word)
attempts = 6
guessed_letters = []
print("\nGuess the word letter by letter")
print(" ".join(display))
print(f"You have {attempts} attempts left")
print("-" * 50)
while attempts > 0 and "_" in display:
    guess = input("Guess a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only one letter (a-z)")
        continue

    if guess in guessed_letters:
        print("You already guessed that letter!")
        continue

    guessed_letters.append(guess)

    if guess in secret_word:
        print("Good guess!")
        for i in range(len(secret_word)):
            if secret_word[i] == guess:
                display[i] = guess
    else:
        attempts -= 1
        print("Wrong guess!")
        print(f"Attempts left: {attempts}")

    print(" ".join(display))
    print("-" * 50)



# Game end - result
print("\n" + "=" * 50)
if "_" not in display:
    print("Congratulations! You WON! 🎉")
    print(f"The word was: {secret_word}")
else:
    print("Game Over! You lost 😢")
    print(f"The word was: {secret_word}")
print("=" * 50)

 




