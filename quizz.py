import random
heart3 = "❤❤❤"
print("-------------------------")
print("You have entered the maths quiz machine")
print("Enter ans to move forward ")
print(f"Be carefull you have only 3 lives {heart3}")
print("Total of 5 questions ")
print("-------------------------")

i = 1
turn = 5
correct = 0
life = 3
heart2 = "❤❤"
heart1 = "❤"
while i<=5:
    a = random.randint(1, 15)
    b = random.randint(1, 15)
    ans = a + b
    q=int(input(f"What is sum of {a} + {b} =\t"))
    if life>0 :
        i = i+1
        if q==(ans):
            turn = turn-1
            correct= correct+1
            print(f"correct {turn} questions left")
            
        
        else:
            turn = turn-1
            life = life-1
            print(f"Wrong  {turn} questions left")
            if life == 2:
                print(f"life left {heart2}")
            
            elif life == 1:
                print(f"life left {heart1}")
            
                if life == 0:
                    print("Brrrrr")
                    print("Game over")
                    print(f"you got {correct}/10")
                    break
        
        
else:
    print("Congratulations 🎉 👏 🎉 ")
    print("You reached the end")
    print(f"you got {correct}/5 with {life} life left")
    
    if life == 3:
        print(f"life left {heart3}")
            
    elif life == 2:
        print(f"life left {heart2}")
            
    elif life == 1:
        print(f"life left {heart1}")