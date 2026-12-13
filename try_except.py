def main():
    x = get_input("What's x?")
    print(f"x is {x}")

def get_input(prompt):
    
    while True:
        try:
            x = int(input(prompt))         
        except ValueError:
            print("x is not an integer.")
        else:
           return x
    
main()
    