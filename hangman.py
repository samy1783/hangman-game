import random
words = ["dhoni", "gyale", "raina", "roghit", "abd"]
word = random.choice(words)
display = ["_"] * len(word)
attempts = 6
guessed_letters = []
print("🎮 Welcome to Hangman!")
print("Guess the word's one letter at a time.")
print("hint,Name of a cricketers")
print("good luck!")
while attempts > 0 and "_" in display:
    print("\nWord:", " ".join(display))
    print("Attempts left:", attempts)
    print("Guessed letters:", ", ".join(guessed_letters))
    guess = input("Enter a letter: ").lower()
    if len(guess) != 1 or not guess.isalpha():
        print("❌ Please enter a single letter.")
        continue
    if guess in guessed_letters:
        print("⚠️ You already guessed that letter.")
        continue
    guessed_letters.append(guess)
    if guess in word:
        print("✅ Correct!")
        for i in range(len(word)):
            if word[i] == guess:
                display[i] = guess
    else:
        attempts -= 1
        print("❌ Wrong guess!")
if "_" not in display:
    print("\n🎉 Congratulations! You guessed the word:", word)
else:
    print("\n💀 Game Over!")
    print("The word was:", word)
