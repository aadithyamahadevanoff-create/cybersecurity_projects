from zxcvbn import zxcvbn
print("Program started")

def analyze_password(password):
    result = zxcvbn(password)

    score = result['score']
    feedback = result['feedback']

    strength = ["Very Weak", "Weak", "Medium", "Strong", "Very Strong"]

    print("\n--- Password Analysis ---")
    print(f"Strength: {strength[score]}")
    print(f"Score: {score}/4")

    if feedback['warning']:
        print("Warning:", feedback['warning'])

    if feedback['suggestions']:
        print("Suggestions:")
        for s in feedback['suggestions']:
            print("-", s)


def generate_wordlist(name, dob, pet):
    words = []

    base_words = [name, dob, pet]

    for word in base_words:
        words.append(word)
        words.append(word + "123")
        words.append(word + "@")
        words.append(word + "2024")
        words.append(word.capitalize())
        words.append(word + "!")

    # combinations
    words.append(name + dob)
    words.append(pet + "123")
    words.append(name + pet)
    words.append(name + "@" + dob)

    # remove duplicates
    words = list(set(words))

    # save to file
    with open("wordlist.txt", "w") as f:
        for w in words:
            f.write(w + "\n")

    print("\n✅ Wordlist generated successfully (wordlist.txt)")


def main():
    print("1. Analyze Password")
    print("2. Generate Wordlist")

    choice = input("Enter choice: ")

    if choice == "1":
        password = input("Enter password: ")
        analyze_password(password)

    elif choice == "2":
        name = input("Enter name: ")
        dob = input("Enter DOB (e.g. 2003): ")
        pet = input("Enter pet name: ")
        generate_wordlist(name, dob, pet)

    else:
        print("Invalid choice")


if __name__ == "__main__":
    main()