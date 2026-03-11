#Intern Name: Chinni Yugsndhar
#Task:  Password Strength checker
password=input("enter password: ")
has_upper=False
has_lower=False
has_digit=False
has_special=False
special_char=("!@#$%^&*()[]|_+-=:;<>,./?")
for char in password:
    if char.isupper():
        has_upper=True
    elif char.islower():
        has_lower=True
    elif char.isdigit():
        has_digit=True
    elif char in special_char:
        has_special=True  
if len(password)>=8 and has_upper and has_lower and has_digit and has_special:
    print("Strong password")
else:
    print("weak password")                      
