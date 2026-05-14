from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
db = client["football_db"]

print("Connected successfully")

players = db["players"]

while True:
    print("\n1. Add players")
    print("2. Show players")
    print("0. Exit")

    choice = input("Choose option: ")

    if choice == "1":
        name = input("Enter name: ")
        age = int(input("Enter age: "))
        position = input("Enter position: ")

        players.insert_one({
            "name": name,
            "age": age,
            "position": position
        })

        print("Player added")


    elif choice == "2":
        found = False
        for player in players.find():
            print(player["name"], player["age"], player["position"])
            found = True
        
        if not found:
            print("No players found")

    elif choice == "0":
        print("Exit")
        break

    else: 
        print("Invalid option")



