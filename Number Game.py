# Guess the Number Game
secret_number = 7

print("Welcome to Guess the Number Game!")
guess = int(input("Guess a number between 1 and 10: "))

if guess == secret_number:
    print("🎉 Correct! You guessed it!")
else:
    print("❌ Wrong guess! The number was", secret_number)