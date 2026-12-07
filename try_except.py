def main():
    x = get_input()

def get_input():
    
    while True:
        try:
            x = int(input("What's x?"))
            print(f"x is {x}")
        except ValueError:
            print("x is not an integer.")
        else:
           return x
    
main()
    