#Password strength checker

import re


#pawwsord strength check condition:
#min 10 characters, digit, uppercase, lowercase & special characters


def check_password_strength(password):
    if len(password) < 10:
        return "weak password must be atleast 10 characters."
    
    if not any(char.isdigit()for char in password):
        return "weak password must contain a digit."
    
    if not any(char.isupper() for char in password):
        return "weak password must contain upper characters."
    
    if not any(char.islower() for char in password):
        return "weak password must contain lower characters."
    
    if not re.search(r'[!@#$%^&*<>.?]', password):
        return "Medium password must contain a special character."
    
    return "Strong password!"


def password_checker():
    print("Welcome to the password strength checker!")

    while True:
        password = input("Enter your password (or type 'exit' to quit): ")

        if password.lower() == 'exit':
            print("Thank you")
            break
        result = check_password_strength(password)
        print(result)

if __name__== "__main__":
    password_checker()