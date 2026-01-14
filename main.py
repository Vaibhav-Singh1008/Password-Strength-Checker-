import string
password=input("Enter new password:-")
def check_password_strength(password):
    count=0
    if len(password)>=8:
        count+=1
    if any(char.islower() for char in password):
        count+=1
    if any(char.isupper() for char in password):
        count+=1
    if any(char.isdigit() for char in password):
        count+=1    
    if any(char in string.punctuation for char in password):
        count+=1
    if count==5:
        return "Strong Password"
    elif count>=3:
        return "Moderate Password"
    else:
        return "Weak Password"   
result = check_password_strength(password)
print(result)             