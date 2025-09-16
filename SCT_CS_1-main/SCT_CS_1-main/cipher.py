def caesar_cipher(text, shift, mode="encrypt"):
    """Encrypt or decrypt text using Caesar Cipher algorithm."""
    result = ""

    # For decryption, invert the shift
    if mode == "decrypt":
        shift = -shift

    for char in text:
        if char.isalpha():  # process only letters
            base = 65 if char.isupper() else 97
            result += chr((ord(char) - base + shift) % 26 + base)
        else:
            result += char  # keep spaces & symbols unchanged

    return result


def get_shift_value():
    """Prompt user for valid integer shift value with error handling."""
    while True:
        try:
            shift = int(input("Enter shift value (integer): "))
            return shift
        except ValueError:
            print("⚠️ Invalid input! Please enter a numeric (integer) value.")


# Main program
if __name__ == "__main__":
    while True:
        print("\n--- Caesar Cipher Menu ---")
        print("1. Encrypt a message")
        print("2. Decrypt a message")
        print("3. Exit")
        
        choice = input("Enter your choice (1/2/3): ")

        if choice == "1":
            message = input("Enter the message to encrypt: ")
            shift = get_shift_value()
            encrypted = caesar_cipher(message, shift, "encrypt")
            print("✅ Encrypted message:", encrypted)

        elif choice == "2":
            message = input("Enter the message to decrypt: ")
            shift = get_shift_value()
            decrypted = caesar_cipher(message, shift, "decrypt")
            print("✅ Decrypted message:", decrypted)

        elif choice == "3":
            print("👋 Exiting program. Goodbye!")
            break
        
        else:
            print("⚠️ Invalid choice! Please enter 1, 2, or 3.")
