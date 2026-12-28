name = "Safayet"
age = 32

def create_user(first_name, last_name, age=None):
    email= f"{first_name.lower()}_{last_name.lower()}@example.com"
    
    return {
        "first_name": first_name,
        "last_name": last_name,
        "email": email,
        "age": age
    }
    
user1=create_user("Safayet", "Prangon", age = 32)
user2=create_user("Safayet", "Azam")
print(user1)
print(user2)