import re

def assess_password(password):
    score = 0
    feedback = []
    
    length = len(password)
    if length >= 12:
        score += 2  # Highest reward for 12+ digits
    elif length >= 8:
        score += 1  # Standard reward for 8+ digits
    else:
        feedback.append("[-] Password is too short (aim for 8 or 12+ characters).")

    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("[-] Add an uppercase letter.")

    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("[-] Add a lowercase letter.")

    if re.search(r"\d", password):
        score += 1
    else:
        feedback.append("[-] Include at least one number.")

    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1
    else:
        feedback.append("[-] Use a special character (e.g., #, $, %).")

    if score >= 6:
        rating = "ULTRA SECURE (12+ Digits & Full Complexity)"
    elif score >= 4:
        rating = "STRONG"
    elif score >= 2:
        rating = "FAIR"
    else:
        rating = "WEAK"
        
    return rating, score, feedback

def main():
    print("--- Password Complexity Checker ---")
    psw = input("Enter your password: ")
    
    rating, points, tips = assess_password(psw)
    
    print(f"\nFinal Rating: {rating}")
    print(f"Total Points: {points}/6")
    
    if tips:
        print("\nSuggestions:")
        for tip in tips:
            print(tip)

if __name__ == "__main__":
    main()