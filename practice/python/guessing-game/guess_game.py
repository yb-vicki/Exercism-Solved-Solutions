
#Guess Game
import random

print("The Guessing Game, Guess a number")

winners={}


while True:
    high_score = None
    Gamer = (input("Enter your name:"))
   
    
    try:
        attempts = int(input("Set number of attempts:"))
    except:
        print("Please enter a valid number of  attempts:")
        continue
    
    random_no = random.randint(1, 100)
    print("\n", "You have",attempts,"attempts.")
    
    count = 0
    for i in range(attempts ):
        try:
            Guess = int(input("Enter a number btw 1-100:"))
            count+= 1
            if Guess == random_no:
                print("You got it right")
                high_score = count
                break
            elif Guess > random_no and Guess < 100:
                print("Its too high")
            elif Guess < random_no and Guess > 0:
                print("Its too low")
            else:
                print("Wrong value not  in range btw 1 and 100")
                
        except:
            print("You have entered an incorrect value")
            continue
            
    if i == (attempts - 1):
        print("You've used all your attempts and failed. The correct answer was", random_no)
    print("You have made", count ,"guesses")
    print()
#highscore tracker
    if high_score == count:
        print("highest score board with least attempts to get the anwser")
    key = Gamer
    value = high_score
    winners.update({key:value})
    if high_score != None:
        dict(sorted(winners.items(), key=lambda x: x[1]))
        for Gamer, high_score in winners.items():
            print( Gamer," ->", high_score)
        
        
#playagain
    play_again = input("\nDo you want to play again?Yes or No:")
    if play_again == "No":
        print("Thanks for playing the game")
        break
    elif play_again == "Yes":
        print("starting new game\n")
        continue
    else:
        print("You have entered a wrong input")
        break
   


        
        

