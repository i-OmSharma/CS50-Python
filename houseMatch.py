name = input("whats your name? ")

if name == "harry":
    print("Gryffindor")
if name == "Hermione":
    print("Gryffindor")
if name == "Ron":
    print("Gryffindor")
if name == "Draco":
    print("Slytherin")
else:
    print(f"Who {name}")
    


if name == "harry" or name == "Hermione" or name == "Ron":
    print("Gryffindor")
if name == "Draco":
    print("Slytherin")
else:
    print(f"Who {name}")
    

match name:
    case "harry":
        print("Griffindor")
    case "Hermione":
        print("Griffindor")
    case "Ron":
        print("Griffindor")
    case "Draco":
        print("Slytherin")
    case _:
        print(f"Who {name}")
        
match name:
    case "harry" | "Hermione" | "Ron":
        print("Griffindor")
    case "Draco":
        print("Slytherin")
    case _:
        print(f"Who {name}")