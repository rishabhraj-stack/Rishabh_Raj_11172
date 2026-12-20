# Name: Rishabh Raj
# Enrollment Number: 11172
# Unit: 1
# Question: 1.2 - Text Forensics & Password Policy Auditor

def main():
    text = input("Enter a paragraph: ")
    password = input("Enter a password: ")
    words = text.split()
    sentences = sum(text.count(mark) for mark in ".!?")
    upper = sum(c.isupper() for c in text)
    lower = sum(c.islower() for c in text)
    digits = sum(c.isdigit() for c in text)
    spaces = sum(c.isspace() for c in text)
    special = sum(not c.isalnum() and not c.isspace() for c in text)

    print("\n--- TEXT REPORT ---")
    print("Word Count:", len(words))
    print("Sentence Count:", sentences)
    print("Uppercase:", upper)
    print("Lowercase:", lower)
    print("Digits:", digits)
    print("Special Symbols:", special)
    print("Spaces:", spaces)
    print("\nPalindrome Words:")
    for word in words:
        cleaned = word.strip(".,!?;:").lower()
        if len(cleaned) > 1 and cleaned == cleaned[::-1]:
            print(cleaned)
    print("\nReversed Words:")
    print(" ".join(word[::-1] for word in words))
    print("\nMasked Preview:")
    print(text[:3] + "*" * max(0, len(text) - 3))

    score = 0
    rules = [
        len(password) >= 10,
        any(c.isupper() for c in password) and any(c.islower() for c in password),
        any(c.isdigit() for c in password),
        any(not c.isalnum() and not c.isspace() for c in password),
        " " not in password,
    ]
    score = sum(rules)
    print("\n--- PASSWORD REPORT ---")
    print("Password Strength:", score, "/5")
    for label, passed in zip(["At least 10 characters", "Mixed uppercase/lowercase", "Contains a digit", "Contains a symbol", "Contains no spaces"], rules):
        print(f"{'PASS' if passed else 'FAIL'} - {label}")

if __name__ == "__main__":
    main()
