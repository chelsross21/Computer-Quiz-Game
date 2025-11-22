print("Welcome to my Computer Quiz")
playing = input("Do you want to play? (yes/no) ")

if playing != "yes":
    quit()
    
print("Okay, Let's Start Playing! ")
score = 0

answer = input("What does the CPU stand for? ")
if answer == "central processing unit":
    print("You Are Correct!")
    score+=1
else:
    print("That's Incorrect, Try again!")
    
answer = input("What does the GPU stand for? ")
if answer == "graphics processing unit":
    print("You Are Correct!")
    score+=1
else:
    print("That's Incorrect, Try again!")
    
answer = input("What does the RAM stand for? ")
if answer == "random access memory":
    print("You Are Correct!")
    score+=1
else:
    print("That's Incorrect, Try again!")
    
answer = input("What does the PSU stand for? ")
if answer == "power supply unit":
    print("You Are Correct!")
    score+=1
else:
    print("That's Incorrect, Try again!")
    
print("You got " + str(score) + " questions correct!")
print("You got " + str((score/4) * 100) + "%.")
    
