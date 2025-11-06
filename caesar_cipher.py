def encrypt(text, shift):
    result = ""
    for char in text:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            result += chr((ord(char) - base + shift) % 26 + base)
        else:
            result += char
    return result


def decrypt(text, shift):
    return encrypt(text, -shift)


def main():
    print("=== Caesar Cipher ===")
    choice = input("Type 'e' to encrypt or 'd' to decrypt: ").strip().lower()

    text = input("Enter your text: ")
    shift = int(input("Enter shift value (e.g., 3): "))

    if choice == 'e':
        print("\nEncrypted text:", encrypt(text, shift))
    elif choice == 'd':
        print("\nDecrypted text:", decrypt(text, shift))
    else:
        print("Invalid choice! Please use 'e' or 'd'.")


if __name__ == "__main__":
    main()


## How to Run ##

# python3 caesar_cipher.py #
