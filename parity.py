# x = int(input("Whats x?"))

# if x % 2 == 0:
#     print("x is even!")
# else:
#     print("x is false")
#     


def main():
    
    x = int(input("Whats x?"))
    
    if is_Even(x):
        print("x is Even")
    else:
        print("x is Odd")

def is_Even(n):
    return n % 2 == 0 

# def is_Even(n):
#     return True if n % 2 == 0 else False
    
main()