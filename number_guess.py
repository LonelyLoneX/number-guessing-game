import random 


print ("welcome to the number guessing game!")
print ("I'm thinking of a number between 1 and 100.")

# Generate secret number between 1 and 100 
secret_number = random.randint(1, 100)
print ("(Shhh...the secret number is", secret_number, "but don't tell anyone!)")

# Game Setup 
attempts = 0
max_attempts = 10
game_active = True 

Print ("You have", max_attempts, "attempts to guess the number!")

# Main game loop
while game_active:
    # Get player's guess
    try:
        guess = int(input("\nEnter your guess (1-100): "))
        attempts += 1

        # Check if guess is valid
        if guess < 1 or guess > 100:
            print("Please enter a number between 1 and 100!")
            continue

        # Check if guess is correct
        if guess == secret_number:
            print("🎉 Congratulations! You guessed it in", attempts, "attempts!")
            game_active = False
        
        # Give hints
        elif guess < secret_number:
            print("⬆️ Too low! Try a higher number.")
        else:
            print("⬇️ Too high! Try a lower number.")

        # Check if out of attempts
        if attempts >= max_attempts and game_active:
            print("\n❌ Game over! You ran out of attempts.")
            print("The secret number was:", secret_number)
            game_active = False

    except ValueError:
        print("⚠️ Please enter a valid number!")

print("\nThanks for playing! 🎮")


