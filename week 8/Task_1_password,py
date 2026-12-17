#Purpose: Creates a personalized password based on user input
#Spec: Takes the user's name, a secret number, and a kingdom name to generate a password in the format "Kingdom-Name-SecretNumber". if somthings not provided it takes the default values.
#logic: Uses f-string formatting to combine the inputs into a single string, with the name converted to uppercase for consistency. default values are used when somthing is not provided.
#Creating the password 
def create_password(name, secret_number = 100,kingdom = "Python"):
        return f"{kingdom}-{name.upper()}-{secret_number}"

print(create_password("Alice", 123))
print(create_password("Bob"))
print(create_password("Charlie",42,"Dragon"))
