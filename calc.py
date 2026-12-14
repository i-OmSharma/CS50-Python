def main():
    x = int(input("whats x? "))
    print("Square of x is,", square(x))
    
def square(n):
    # return n * n 
    # return n ** 2
    return pow(n, 2)
    

main()