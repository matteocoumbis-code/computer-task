Stamina = 100
count = 0
speed = 1
print("Your in a 400m race and to win you have to manage your stamina and speed, your speed starts at 1 and stamina starts at 100. You can either SPEED UP or SLOW DOWN or MAINTAIN SPEED and need to reach a speed of 5 or above to win")
while count < 8:
    Action = input("What do you do: ")
    print(f"Runner choses to {Action}")
    if Action == ("SPEED UP"):
        Stamina -= 20
        speed += 1
        print(f"Stamina = {Stamina}, Speed = {speed}")
    elif Action == ("SLOW DOWN"):
        Stamina += 10
        speed -= 1
        print(f"Stamina = {Stamina}, Speed = {speed}")
    elif Action == ("MAINTAIN SPEED"):
        Stamina -= 5
        print(f"Stamina = {Stamina}, Speed = {speed}")
    if Stamina < 0:
        print("Player died")
    count += 1
if Stamina < 0:
    print("Player died")
if speed >= 5 and count == 8 and Stamina > 0:
    print("GG's you won")
if speed >= 5 and Stamina <= 0 and count == 8:
    print("You died at the finish line")
if speed < 5:
    print ("ahhhhhhh almost almost (you we're too slow)")