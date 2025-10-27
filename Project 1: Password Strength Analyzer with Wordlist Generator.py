

from zxcvbn import zxcvbn

def analyze_password(password):
    result = zxcvbn(password)
    print("\nPassword Strength Report:")
    print(f"Score (0-4): {result['score']}")
    print(f"Crack Time: {result['crack_times_display']['offline_fast_hashing_1e10_per_second']}")
    print(f"Feedback: {result['feedback']['suggestions']}")

def generate_wordlist(name, pet, year):
    words = [name, pet, year, name+year, pet+year, name+pet]
    with open("wordlist.txt", "w") as f:
        for w in words:
            f.write(w + "\n")
    print("\nCustom wordlist saved as wordlist.txt")

if __name__ == "__main__":
    pwd = input("Enter password to analyze: ")
    analyze_password(pwd)
    name = input("Enter your name: ")
    pet = input("Enter your pet name: ")
    year = input("Enter your birth year: ")
    generate_wordlist(name, pet, year)
