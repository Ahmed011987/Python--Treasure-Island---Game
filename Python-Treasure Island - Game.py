print(r'''
*******************************************************************************
          |                   |                  |                     |
 _________|________________.=""_;=.______________|_____________________|_______
|                   |  ,-"_,=""     `"=.|                  |
|___________________|__"=._o`"-._        `"=.______________|___________________
          |                `"=._o`"=._      _`"=._                     |
 _________|_____________________:=._o "=._."_.-="'"=.__________________|_______
|                   |    __.--" , ; `"=._o." ,-"""-._ ".   |
|___________________|_._"  ,. .` ` `` ,  `"-._"-._   ". '__|___________________
          |           |o`"=._` , "` `; .". ,  "-._"-._; ;              |
 _________|___________| ;`-.o`"=._; ." ` '`."\ ` . "-._ /_______________|_______
|                   | |o ;    `"-.o`"=._``  '` " ,__.--o;   |
|___________________|_| ;     (#) `-.o `"=.`_.--"_o.-; ;___|___________________
____/______/______/___|o;._    "      `".o|o_.--"    ;o;____/______/______/____
/______/______/______/_"=._o--._        ; | ;        ; ;/______/______/______/_
____/______/______/______/__"=._o--._   ;o|o;     _._;o;____/______/______/____
/______/______/______/______/____"=._o._; | ;_.--"o.--"_/______/______/______/_
____/______/______/______/______/_____"=.o|o_.--""___/______/______/______/____
/______/______/______/______/______/______/______/______/______/______/_____ /
*******************************************************************************
''')
print("Welcome, you have arrived at the Treasure Island, searching for the legendary treasure.\n")

print("The road ahead splits into two paths, each leading into the unknown.")

left_or_right = input("Do you go left or right?\n").lower()

if left_or_right == "left":
    print("You reach the end of the road. Water, water everywhere… except for a distant island.\n")

    wait_or_swim = input("The water stretches before you. Do you 'wait' for a boat or 'swim' across? \n").lower()
    if wait_or_swim == "wait":
        print("You step onto the island. Ahead of you: a dark cave… and a small hut.\n")

        cave_or_hut = input("The 'cave' waits in darkness. The 'hut' stands quietly nearby. Where do you go? \n").lower()
        if cave_or_hut == "hut":
            print("Etched into the stone are the words: 'Fortune favors The Wise.'\n")

            print("The hut reveals three doors, each hiding its own fate.\n")

            final_door = input("Choose wisely: red, blue, or yellow.\n").lower()
            if final_door == "red":
                print("Flames explode from every corner of the room. Game Over.")

            elif final_door == "blue":
                print("Wild creatures spring from the shadows. Game Over.")

            elif final_door == "yellow":
                print("Bravo, the wise prevails, the treasure is Yours. You Win!")
        else:
            print("The cave collapses. Game Over.")

    else:
        print("The water erupts as a giant trout attacks you. Game Over.")

else:
    print("The ground gives way beneath you. You fall into a hidden pit. Game Over.")
