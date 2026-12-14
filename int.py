#Integer
a = 2
b = 3

x = int(input("whats x?"))
y = int(input("whats y?"))

print(x+y)


#Float
g = float(input("whats g?"))
h = float(input("whats h?"))

i = round(g+h)
print(i)

# Automatic spliting 
print(f"{i:,}")

# Rounding till 2 digits
print(round(g/h, 2))

# Cryptic rounding
j = (g / h)
print(f"{j:.2f}")