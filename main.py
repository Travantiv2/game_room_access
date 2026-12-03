name = input("Enter your name: ")
age = int(input("Enter your age: "))

if age < 18:
    print(f"Sorry {name}, you aren't allowed to enter the game room.")
else:
    print(f"Welcome to the game room, {name}!")