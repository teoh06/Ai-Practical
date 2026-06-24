import random

CODES = ['green','cyan','red','purple','blue','orange']

def mastermind(guess):
    answer = random.sample(CODES, 4)
    
    print("\nA secret code has been generated!")
    
    for trial in range(1, 11):
        print(f"\nTrial {trial}")
        
        if trial > 1:
            guess = input("Enter 4 color seperated by spaces : ").lower().split()
            
        result = []
        
        for i in range(4):
            if guess[i] == answer[i]:
                result.append("Black")
            if guess[i] in answer:
                result.append("White")
                
        for item in result:
            print(item)
            
        if guess == answer:
            print("Congratulation")
            return
        
    print("You Lose")
    print("Answer: ", answer)
    
    
def main():
    while True:
        print("Available Colors: ")
        print(CODES)
        
        guess = input (
            "Enter 4 colors seperated by spaces: "
        ).lower().split()
        
        mastermind(guess)
        
        choice = input(
            "\nDo you want to play another round? (Y/N)"
        ).upper()
        
        if choice != "Y":
            print("Game Over")
            break

main()