pc_score=0
your_score=0
while True:
    print("Your score:", your_score, "Computer's score:", pc_score)
    print("----New round----")
    import random
    secret=random.randint(1, 16)
    attempts=0
    #print("for testing", secret)
    
    while attempts<4:
        answer = int(input("Guess the number between 1 and 16!  "))
        attempts+=1
        
        if answer>16 or answer<1:
            print("look at my lawyer dawg im going to JAIIILLLL")
            import sys
            sys.exit()
              
        if answer==secret and attempts==1:
            print("★☆BINGO!☆★")
            your_score+=3
            break

        if answer==secret:
            print("Correctly guessed!")
            your_score+=1
            break

        elif attempts < 4:
            tries= 4 - attempts
            print(f"Try again! ({tries} tries left)")

    if answer!=secret:
        print(f"Sorry! The number was {secret} :(")
        pc_score+=1
        continue
        
     

