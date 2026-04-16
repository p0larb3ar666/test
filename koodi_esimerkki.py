import random, time

print("Hello world!")
username = input("Give username: ")

running = True

while running:
    roll = random.randint(1, 100)

    if roll >= 50:
        print(f"{username}, you won the gamble!")
    else:
        print(f"{username}, you lost :(")

    time.sleep(1)