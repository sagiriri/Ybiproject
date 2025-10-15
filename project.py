import random

def play_game():
    print("=== NUMBER GUESSING GAME ===")
    print("I'm thinking of a number between 1 and 100!")
    print()
    
    number = random.randint(1, 100)
    attempts = 0
    max_attempts = 10
    
    while attempts < max_attempts:
        try:
            guess = int(input(f"Attempt {attempts + 1}/{max_attempts} - Enter your guess: "))
            attempts += 1
            
            if guess < 1 or guess > 100:
                print("Please guess a number between 1 and 100!")
                attempts -= 1
                continue
            
            if guess < number:
                print("📈 Too low! Try a higher number.")
            elif guess > number:
                print("📉 Too high! Try a lower number.")
            else:
                print(f"\n🎉 Congratulations! You guessed it in {attempts} attempts!")
                print(f"The number was {number}!")
                return True
            
            remaining = max_attempts - attempts
            if remaining > 0:
                print(f"You have {remaining} attempts remaining.\n")
        
        except ValueError:
            print("Invalid input! Please enter a number.\n")
            attempts -= 1
    
    print(f"\n💔 Game Over! You've used all {max_attempts} attempts.")
    print(f"The number was {number}. Better luck next time!")
    return False

def main():
    total_wins = 0
    total_games = 0
    
    while True:
        total_games += 1
        if play_game():
            total_wins += 1
        
        print(f"\nScore: {total_wins} wins out of {total_games} games")
        
        play_again = input("\nDo you want to play again? (yes/no): ").lower()
        if play_again not in ['yes', 'y']:
            print(f"\nThanks for playing! Final Score: {total_wins}/{total_games}")
            print("Goodbye!")
            break
        print("\n" + "="*40 + "\n")

if __name__ == "__main__":
    main()