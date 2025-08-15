
print("Welcome to my first game!")
name = input("What is your name? ")
age = int(input("What is your age? "))
health = 10



if age >= 18:
    print("You are old enough!")

    wants_to_play = str(input("Do you want to play? ")).lower()
    if wants_to_play == "yes":
        print("Let's play!")
        print("You are starting with", health, "health.")

        left_or_right = input("First choice... Left or Right (left/right)? ").lower()
        if left_or_right == "left":
            ans = input("Nice, you follow the patch annd reach a lake, do you go around or swim (across/around)? ")

            if ans == "around":
                print("You went around and reached the other side of the lake")
            elif ans == "across":
                print("You mannaged to get across, but were bit by a fish and lost 5 health. ")
                health -= 5

            ans = input("You notice a house and a river. Which do you go to (river/house)? ")
            if ans == "house":
                print("You go to the houseannd are greted by the owner... He doesn't like you and you lose 5 health")
                health -= 5
            
                if health <= 0:
                    print("You now have 0 health and lose the game...")
                else:
                    print("You have survived... You win!")
            
            else:
                print("You fell into the river and drowned... :(")
        
        else:
            print("You fell down and lost")
    

    else:
        print("cya...")

else:
    print("Sorry, you are not old enough.")



