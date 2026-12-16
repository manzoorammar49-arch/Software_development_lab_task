#Purpose: This program prints the first letter of my name, to show strings work like lists.
#Spec: Print the first letter of my name, then each letter of my name in capitals, one per line.
#Logic: Index 0 gets the first letter, then a for loop prints each letter in capitals, one per line.


# FIRST LETTER OF MY NAME

firstName = "Ammar"

print(firstName[0])

#Loop for the rest of the letters in my name
for i in range(len(firstName)):
    print(firstName[i].upper()) 
