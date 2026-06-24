import random
def play_go():
    
    secret_number=random.randint(1,100)
    
    attempt=0
    
    max_attempt=10
    
    print("Welcome to Number Guessing Game!")
    
    print("Guess a number between 1 and 100")
    
    won=False
    
    while attempt <max_attempt:   
         
        try:
            guess=int(input("Enter your guess: "))
            attempt+=1
            
        except ValueError:
            print("Enter only numbers.")
            continue
        
        if guess<secret_number:
            print("The guess is too low")
            print(f"Attempts left: {max_attempt - attempt}")
            
        elif guess>secret_number:
            print("The guess is too high")
            print(f"Attempts left: {max_attempt - attempt}")
            
        else:
            print(f"Congratulation! 🎉 You guessed it in {attempt} attempts!")
            won=True
            break
        
    if not won:
        print("Game Over!")
        print(f"The secret number was {secret_number}")
    
play_go()