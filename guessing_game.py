import random

def get_difficulty():
    """
    Sets the difficulty level and returns the max range.
    Uses conditionals to determine the range.
    """
    print("\n--- Select Difficulty ---")
    print("1. Easy (1 - 10)")
    print("2. Medium (1 - 50)")
    print("3. Hard (1 - 100)")
    
    while True:
        choice = input("Enter choice (1/2/3): ")
        if choice == '1':
            return 10
        elif choice == '2':
            return 50
        elif choice == '3':
            return 100
        else:
            print("Invalid input. Please enter 1, 2, or 3.")

def play_round(max_range):
    """
    Runs a single round of the game.
    Returns the number of attempts taken.
    """
    # RANDOM MODULE USE: Generate the secret number
    secret_number = random.randint(1, max_range)
    attempts = 0
    guess = None
    
    print(f"\nI have chosen a number between 1 and {max_range}.")
    
    # LOOP USE: Keep asking until the user guesses correctly
    while guess != secret_number:
        try:
            user_input = input("Make a guess: ")
            guess = int(user_input)
            attempts += 1
            
            # CONDITIONALS USE: Check guess against secret number
            if guess < secret_number:
                print("Too low! Try again.")
            elif guess > secret_number:
                print("Too high! Try again.")
            else:
                print(f"🎉 Correct! The number was {secret_number}.")
                
        except ValueError:
            print("Please enter a valid integer.")
            
    return attempts

def main():
    print("Welcome to the Number Guessing Game!")
    best_score = float('inf') # Initialize with infinity
    
    # LOOP USE: Main game loop for replayability
    while True:
        limit = get_difficulty()
        attempts = play_round(limit)
        
        print(f"It took you {attempts} attempts.")
        
        # CONDITIONALS USE: Update high score
        if attempts < best_score:
            best_score = attempts
            print("🌟 New High Score! (Fewest attempts)")
        else:
            print(f"Current Best Score: {best_score} attempts")
            
        replay = input("\nDo you want to play again? (yes/no): ").lower()
        if replay != 'yes' and replay != 'y':
            print("Thanks for playing! Goodbye.")
            break

if __name__ == "__main__":
    main()