# "def" is used to define function   

# def hello(to):
#     print("Hello,", to)
#     

# name = input("whats ur name? ")

# hello(name)

def main():
    name = input("Enter ur name: ")
    hello(name)
    
def hello(to):
    print("Hello,", to )


main()


#Scope refers to variable that only exists in the context in which you defined it 
# def main():
#     name = input("Enter ur name: ") --> name is defined in main so we can't use in hello  
#     hello()
#     
# def hello():
#     print("Hello,", name) --> scope issue(Error )

# main()