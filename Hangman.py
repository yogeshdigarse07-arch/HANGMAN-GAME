import random


def play_hangman():
    # Pick a random target word from the tuple
    words = ("python", "coding", "intern", "laptop", "github")
    secret_word = random.choice(words)

    # Track guessed letters, wrong attempts, and the allowed limit
    all_guessed_letters = set()
    wrong_guesses = 0
    max_attempts = 6

    print("=== Welcome to Hangman Game! ===")
    print(f"Guess the word. You have {max_attempts} incorrect attempts allowed.\n")

    # Keep playing until the player reaches the maximum wrong guesses
    while wrong_guesses < max_attempts:
        # Show guessed letters and hide unguessed letters with "_"
        display_word = [
            letter if letter in all_guessed_letters else "_"
            for letter in secret_word
        ]
        print("Word:", " ".join(display_word))

        if all_guessed_letters:
            print("Used letters:", ", ".join(sorted(all_guessed_letters)))

        # Win check: no underscores left means every letter is found
        if "_" not in display_word:
            print("\n🎉 Congratulations! You guessed the word:", secret_word)
            return

        guess = input("Guess a single letter: ").lower().strip()

        # Input validation: allow only a single alphabetical character
        if len(guess) != 1 or not guess.isalpha():
            print("⚠️ Please enter only one valid alphabet.\n")
            continue

        # Prevent re-counting a letter that was already guessed
        if guess in all_guessed_letters:
            print(f"⚠️ You already tried '{guess}'! Try a different letter.\n")
            continue

        all_guessed_letters.add(guess)

        # Update progress on a hit, or increment wrong guesses on a miss
        if guess in secret_word:
            print("✅ Good guess!\n")
        else:
            wrong_guesses += 1
            print(f"❌ Wrong guess! Attempts left: {max_attempts - wrong_guesses}\n")

    # Runs only if the loop ends due to exhausting all attempts
    print(f"💀 Game Over! You ran out of attempts. The word was: '{secret_word}'")


if __name__ == "__main__":
    play_hangman()