import string

def assess_password_strength(password: str) -> dict:
    score = 0
    length = len(password)
    
    length_threshold = 8
    
    has_upper = any(c.isupper() for c in password)
    has_lower = any(c.islower() for c in password)
    has_digit = any(c.isdigit() for c in password)
    has_special = any(c in string.punctuation for c in password)
    
    if length >= length_threshold:
        score += 2
    elif length >= 5:
        score += 1
    
    if has_upper:
        score += 1
    if has_lower:
        score += 1
    if has_digit:
        score += 1
    if has_special:
        score += 1
    
    if score >= 6:
        rating = "Very Strong"
    elif score == 5:
        rating = "Strong"
    elif score == 4:
        rating = "Moderate"
    elif score == 3:
        rating = "Weak"
    else:
        rating = "Very Weak"
    
    return {
        "score": score,
        "rating": rating,
        "length": length,
        "has_uppercase": has_upper,
        "has_lowercase": has_lower,
        "has_numbers": has_digit,
        "has_special_chars": has_special
    }

def main():
    password = input("Enter a password to assess its strength: ")
    result = assess_password_strength(password)
    
    print(f"Password Strength Rating: {result['rating']}")
    print(f"Score: {result['score']} out of 7")
    print(f"Length: {result['length']}")
    print(f"Contains uppercase letters: {result['has_uppercase']}")
    print(f"Contains lowercase letters: {result['has_lowercase']}")
    print(f"Contains numbers: {result['has_numbers']}")
    print(f"Contains special characters: {result['has_special_chars']}")

if __name__ == "__main__":
    main()
