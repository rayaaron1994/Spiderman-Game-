import random

print("\n================================")
print("\nWelcome to Philly, Spider-Man!")
print("\n================================")

name = "Spider-Man"
health = 100
weapon = "web shooters"
attack = 20

fire_health = 50
mugger_health = 30
mugger_weapon = "club"
mugger_attack = 10
fire_attack = 15
fire_weapon = "flames"

game_running = True

print(f"\nName: {name}")
print(f"Health: {health}")
print(f"Weapon: {weapon}")
print(f"Attack: {attack}")

print(f"\nHeads up {name}, there is a mugger and a fire in the city. You have to make a choice.")

while game_running == True:
    print("\nWhat do you want to do?")
    print('Type "fight the mugger"')
    print('Type "swing to the fire"')
    print('Type "keep swinging"')

    choice = input("\nEnter your choice: ")
    choice = choice.lower().strip()

    if choice == "fight the mugger":
        print(f"\nYou chose {choice}!")
        print("You web over to the mugger.")

        damage = random.randint(10, 25)

        if weapon == "club":
            damage = damage + random.randint(5, 10)

        if weapon == "gun":
            damage = damage + random.randint(15, 30)

        mugger_health = mugger_health - damage
        print(f"You hit the mugger with your {weapon} for {damage} damage.")
        print(f"Mugger health is now {mugger_health}.")

        if mugger_health > 0:
            mugger_damage = random.randint(5, 15)
            health = health - mugger_damage
            print(f"The mugger hits {name} with a {mugger_weapon} for {mugger_damage} damage.")
            print(f"{name}'s health is now {health}.")

        fire_health = fire_health + random.randint(5, 15)
        print(f"The fire gets stronger while you fight. Fire health is now {fire_health}.")

    if choice == "swing to the fire":
        print(f"\nYou chose {choice}!")
        print("You swing over to the fire.")

        fire_damage = random.randint(10, 25)
        fire_health = fire_health - fire_damage

        print(f"You use your web shooters to fight the fire for {fire_damage} damage.")
        print(f"Fire health is now {fire_health}.")

        if fire_health > 0:
            burn_damage = random.randint(5, 15)
            health = health - burn_damage
            print(f"The fire burns {name} with {fire_weapon} for {burn_damage} damage.")
            print(f"{name}'s health is now {health}.")

    if choice == "pick up club":
        weapon = "club"
        print("\nSpider-Man picks up a club. His attacks are stronger now.")

    if choice == "pick up gun":
        weapon = "gun"
        print("\nSpider-Man picks up a gun.")
        print("This feels weird because Spider-Man usually does not use guns.")

    if choice == "keep swinging":
        print("\nSpider-Man keeps swinging through the city.")
        fire_health = fire_health + random.randint(10, 20)
        print(f"But the fire gets stronger. Fire health is now {fire_health}.")

    if choice != "fight the mugger" and choice != "swing to the fire" and choice != "pick up club" and choice != "pick up gun" and choice != "keep swinging":
        print("\nInvalid choice. Try again.")

    if mugger_health <= 0:
        print("\nYou defeated the mugger!")
        game_running = False

    if fire_health <= 0:
        print("\nYou stopped the fire!")
        game_running = False

    if health <= 0:
        print("\nSpider-Man has no health left.")
        game_running = False

    if fire_health >= 100:
        print("\nThe fire got too strong and took over the city.")
        game_running = False

print("\nGame Over")
                    
