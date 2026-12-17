#Purpose: A hospital command-line app that keeps patient details safe.
#Spec: Staff log in, enter patient details, then encrypt, decrypt and convert them, with checks on who is allowed to do what.
#Logic: A Caesar cipher (shift 3) encrypts the data, the staff identity and role control access, and a checksum signature spots tampering.


# Staff accounts
staffAccounts = {
    "drSmith": {"password": "Cardiology123", "email": "drSmith@hospital.nhs", "role": "doctor", "department": "cardiology"},
    "nurseJones": {"password": "Radiology123", "email": "nurseJones@hospital.nhs", "role": "nurse", "department": "radiology"},
    "adminLee": {"password": "Reception123", "email": "adminLee@hospital.nhs", "role": "admin", "department": "reception"}
}

# Patient data
patientData = ""
encryptedData = ""
encryptedBy = ""
storedSignature = 0

running = True
while running:

    # Login
    loggedIn = False
    attempts = 3
    while attempts > 0 and not loggedIn:
        username = input("Username: ")
        password = input("Password: ")
        if username in staffAccounts and staffAccounts[username]["password"] == password:
            loggedIn = True
            print("Login successful. Welcome", username)
        else:
            attempts = attempts - 1
            print("Wrong username or password. Attempts left:", attempts)

    if not loggedIn:
        print("Too many failed attempts. Exiting system.")
        break

    email = staffAccounts[username]["email"]
    role = staffAccounts[username]["role"]
    department = staffAccounts[username]["department"]

    # Menu
    inMenu = True
    while inMenu:
        print("\n===== HOSPITAL PATIENT DATA SYSTEM =====")
        print("1: Enter or update patient details")
        print("2: Encrypt patient data")
        print("3: Decrypt patient data")
        print("4: Convert patient data (binary / decimal / octal / hexadecimal)")
        print("5: Show current staff identity and permissions")
        print("6: Exit system")
        print("7: Switch staff member")
        print("8: Tamper with data (admin test only)")
        choice = input("Enter your choice: ")

        # Patient input
        if choice == "1":
            fullName = input("Full name: ")
            dateOfBirth = input("Date of birth (YYYY-MM-DD): ")
            placeOfBirth = input("Place of birth: ")
            countryOfBirth = input("Country of birth: ")
            address = input("Full address: ")
            patientData = fullName + ", " + dateOfBirth + ", " + placeOfBirth + ", " + countryOfBirth + ", " + address
            encryptedData = ""
            print("Patient details saved.")

        # Encryption
        elif choice == "2":
            if role != "doctor" and role != "nurse":
                print("Access denied: only doctors and nurses can encrypt patient data.")
            elif patientData == "":
                print("No patient details entered yet.")
            else:
                encryptedData = ""
                for character in patientData:
                    encryptedData = encryptedData + chr(ord(character) + 3)
                encryptedBy = email
                storedSignature = 0
                for character in encryptedData:
                    storedSignature = storedSignature + ord(character)
                patientData = ""
                print("Encrypted data:", encryptedData)
                print("Encrypted by:", encryptedBy)
                print("Signature:", storedSignature)

        # Decryption
        elif choice == "3":
            if role != "doctor" and role != "nurse":
                print("Access denied: only doctors and nurses can decrypt patient data.")
            elif encryptedData == "":
                print("No encrypted data to decrypt.")
            elif email != encryptedBy:
                print("Access denied: this record was encrypted by", encryptedBy)
            else:
                newSignature = 0
                for character in encryptedData:
                    newSignature = newSignature + ord(character)
                if newSignature == storedSignature:
                    print("Data integrity check passed: patient record appears unchanged.")
                    decryptedData = ""
                    for character in encryptedData:
                        decryptedData = decryptedData + chr(ord(character) - 3)
                    print("Decrypted patient details:", decryptedData)
                else:
                    print("Warning: patient record may have been altered.")

        # Conversions
        elif choice == "4":
            if role != "admin":
                print("Access denied: only admin staff can run conversions.")
            elif encryptedData == "":
                print("No encrypted data to convert.")
            else:
                print("Char | Decimal | Binary | Octal | Hex")
                for character in encryptedData:
                    number = ord(character)
                    print(character, "|", number, "|", bin(number), "|", oct(number), "|", hex(number))

        # Staff identity
        elif choice == "5":
            print("Username:", username)
            print("Email:", email)
            print("Role:", role)
            print("Department:", department)
            if role == "doctor" or role == "nurse":
                print("Permissions: enter, encrypt and decrypt patient data")
            else:
                print("Permissions: enter patient data, run conversions and tamper tests")

        # Exit
        elif choice == "6":
            print("Goodbye.")
            inMenu = False
            running = False

        # Switch staff
        elif choice == "7":
            print("Logged out.")
            inMenu = False

        # Tamper test
        elif choice == "8":
            if role != "admin":
                print("Access denied: only admin staff can run tamper tests.")
            elif encryptedData == "":
                print("No encrypted data to tamper with.")
            else:
                encryptedData = encryptedData + "X"
                print("Encrypted data has been changed for testing.")

        else:
            print("Invalid choice, please enter 1 to 8.")