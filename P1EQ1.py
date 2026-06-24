
def main():
    name = input("What is your name? ")
    age = int(input("How old are you? "))
    height = float(input("How tall are you (m)? "))
    cgpa = float(input("What is your CGPA? "))

    print("\nVariable Types:")
    print("name:", type(name))
    print("age:", type(age))
    print("height:", type(height))
    print("cgpa:", type(cgpa))
    
main()