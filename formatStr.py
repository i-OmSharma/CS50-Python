# name = "Guy"

# print("hello",name,end="\n")
# print("hello",name, sep=" ")
# print(f"hello, {name}")


# print("hello, \"firend\"")


name = input("enter ")

# name = input("enter ").strip().title()

# Remove WhiteSpace from Str
# name = name.strip()

# Capital first letter
# name = name.capitalize()

# title based capitalisation
# name = name.title()

# Chain functions 
name = name.strip().title()

# print(f"hello, {name}")


# Split user's name into two names first name and last name
first, last = name.split(" ")

print(f"hello, {first}")
