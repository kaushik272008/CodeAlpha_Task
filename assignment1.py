import random

def hangman():
    # List of possible words
    word_list = ["python", "hangman", "programming", "developer", "challenge", "function", "variable", "keyboard"]
    word = random.choice(word_list).lower()
    guessed_letters = set()
    correct_letters = set(word)
    attempts = 5  # Number of lives

    print("🎯 Welcome to HANGMAN!")
    print("Guess the word, one letter at a time.")
    print("_ " * len(word))

    while attempts > 0 and correct_letters:
        print(f"\nAttempts left: {attempts}")
        print("Guessed letters:", " ".join(sorted(guessed_letters)) if guessed_letters else "None")

        # Display current progress
        display_word = [letter if letter in guessed_letters else "_" for letter in word]
        print("Word: ", " ".join(display_word))

        guess = input("\nEnter a letter: ").lower().strip()

        # Validate input
        if not guess.isalpha() or len(guess) != 1:
            print("❌ Please enter a single valid alphabet letter.")
            continue

        if guess in guessed_letters:
            print("⚠️ You've already guessed that letter.")
            continue

        guessed_letters.add(guess)

        if guess in correct_letters:
            correct_letters.remove(guess)
            print(f"✅ Good guess! '{guess}' is in the word.")
        else:
            attempts -= 1
            print(f"❌ Wrong guess! '{guess}' is not in the word.")

    # Final result
    if not correct_letters:
        print(f"\n🎉 Congratulations! You guessed the word: '{word.upper()}' 🎉")
    else:
        print(f"\n💀 Game Over! The word was: '{word.upper()}'")

if __name__ == "__main__":
    hangman()
