
def main():
    with open("pg2554.txt", "r", encoding="utf-8") as file:
        text = file.read(1000)

    while True:
        keyword = input("Enter Keyword or Keyphrase: ")

        if keyword.lower() == "quit":
            print("program terminated")
            break

        if keyword in text:
            print(f"{keyword} found at index {text.find(keyword)}")
            print(f"{keyword} appears {text.count(keyword)} time(s)")
        else:
            print(f"{keyword} not found")
            
main()