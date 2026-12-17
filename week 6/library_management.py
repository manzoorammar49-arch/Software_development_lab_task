#Purpose: Create a simple library management system
#Spec: Implement functions for managing a list of books in a library
#Logic: Use list operations and functions to add, remove, search, sort, and manage books in the library.

# TASK 1 - CREATING THE LIBRARY LIST

libraryBooks = [
    "Python Basics",
    "Data Science",
    "Web Development"
]


# TASK 1 - DISPLAYING ALL BOOKS

def displayBooks(libraryBooks):
    if len(libraryBooks) == 0:
        print("No books available")
    else:
        for bookIndex in range(len(libraryBooks)):
            print(bookIndex, ":", libraryBooks[bookIndex])


# TASK 1 - ADDING ONE BOOK USING APPEND()

def addBook(libraryBooks, bookTitle):
    if bookTitle.strip() == "":
        print("Book title cannot be empty")
    else:
        libraryBooks.append(bookTitle)
        print("Book added successfully")


# TASK 1 - ADDING MULTIPLE BOOKS USING EXTEND()

def addMultipleBooks(libraryBooks, newBooks):
    libraryBooks.extend(newBooks)
    print("Books added successfully")


# TASK 1 - INSERTING A BOOK USING INSERT()

def insertBook(libraryBooks, bookIndex, bookTitle):
    if 0 <= bookIndex <= len(libraryBooks):
        libraryBooks.insert(bookIndex, bookTitle)
        print("Book inserted successfully")
    else:
        print("Invalid index")


# TASK 2 - SEARCHING FOR A BOOK USING INDEX()

def searchBook(libraryBooks, bookTitle):
    lowerBooks = [book.lower() for book in libraryBooks]

    if bookTitle.lower() in lowerBooks:
        return lowerBooks.index(bookTitle.lower())
    else:
        return -1


# TASK 2 - COUNTING BOOKS USING COUNT()

def countBooks(libraryBooks, bookTitle):
    lowerBooks = [book.lower() for book in libraryBooks]
    return lowerBooks.count(bookTitle.lower())


# TASK 2 - LINEAR SEARCH WITH PARTIAL MATCHING

def linearSearchBook(libraryBooks, bookTitle):
    foundBooks = []

    for bookIndex in range(len(libraryBooks)):
        if bookTitle.lower() in libraryBooks[bookIndex].lower():
            foundBooks.append(bookIndex)

    return foundBooks


# TASK 3 - REMOVING A BOOK USING REMOVE()

def removeBook(libraryBooks, bookTitle):
    bookIndex = searchBook(libraryBooks, bookTitle)

    if bookIndex != -1:
        libraryBooks.remove(libraryBooks[bookIndex])
        print("Book removed successfully")
    else:
        print("Book not found")


# TASK 3 - REMOVING A BOOK USING POP()

def removeBookAt(libraryBooks, bookIndex):
    if 0 <= bookIndex < len(libraryBooks):
        removedBook = libraryBooks.pop(bookIndex)
        print("Removed:", removedBook)
        return removedBook
    else:
        print("Invalid index")
        return None


# TASK 3 - CLEARING THE LIST USING CLEAR()

def clearBooks(libraryBooks):
    libraryBooks.clear()
    print("All books removed")


# TASK 4 - SORTING BOOKS ALPHABETICALLY

def sortBooks(libraryBooks):
    libraryBooks.sort()
    print("Books sorted alphabetically")


# TASK 4 - SORTING BOOKS IN DESCENDING ORDER

def sortBooksDescending(libraryBooks):
    libraryBooks.sort(reverse=True)
    print("Books sorted in descending order")


# TASK 4 - REVERSING THE BOOK LIST

def reverseBooks(libraryBooks):
    libraryBooks.reverse()
    print("Book order reversed")


# TASK 5 - CREATING A BACKUP USING COPY()

def backupBooks(libraryBooks):
    backupBooksList = libraryBooks.copy()
    print("Backup created successfully")
    return backupBooksList


# TASK 5 - RESTORING THE LIBRARY

def restoreBooks(libraryBooks, backupBooksList):
    libraryBooks.clear()
    libraryBooks.extend(backupBooksList)
    print("Library restored successfully")


# ADVANCED CHALLENGE - FINDING DUPLICATE BOOKS

def findDuplicates(libraryBooks):
    foundDuplicates = []

    for book in libraryBooks:
        if countBooks(libraryBooks, book) > 1:
            if book.lower() not in [x.lower() for x in foundDuplicates]:
                foundDuplicates.append(book)

    if len(foundDuplicates) == 0:
        print("No duplicate books found")
    else:
        for book in foundDuplicates:
            print(book, "- Copies:", countBooks(libraryBooks, book))


# ADVANCED CHALLENGE - REMOVING DUPLICATE BOOKS

def removeDuplicates(libraryBooks):
    uniqueBooks = []

    for book in libraryBooks:
        if book.lower() not in [x.lower() for x in uniqueBooks]:
            uniqueBooks.append(book)

    libraryBooks.clear()
    libraryBooks.extend(uniqueBooks)

    print("Duplicate books removed successfully")


# TASK 5 - DISPLAYING THE MENU

def showMenu():
    print("\n===== LIBRARY BOOK MANAGEMENT SYSTEM =====")
    print("1. Display books")
    print("2. Add a book")
    print("3. Add multiple books")
    print("4. Insert a book")
    print("5. Search for a book")
    print("6. Count book occurrences")
    print("7. Remove a book")
    print("8. Remove book by position")
    print("9. Sort books alphabetically")
    print("10. Sort books descending")
    print("11. Reverse books")
    print("12. Backup library")
    print("13. Restore library")
    print("14. Clear book list")
    print("15. Find duplicate books")
    print("16. Remove duplicate books")
    print("0. Exit")


# TASK 5 - MAIN PROGRAM

def main():
    backupBooksList = None

    while True:

        showMenu()

        menuChoice = input("Enter your choice: ")

        # OPTION 1 - DISPLAY BOOKS

        if menuChoice == "1":
            displayBooks(libraryBooks)

        # OPTION 2 - ADD ONE BOOK

        elif menuChoice == "2":
            bookTitle = input("Enter book title: ")
            addBook(libraryBooks, bookTitle)

        # OPTION 3 - ADD MULTIPLE BOOKS

        elif menuChoice == "3":
            newBooks = [
                "Artificial Intelligence",
                "Cybersecurity",
                "Cloud Computing"
            ]

            addMultipleBooks(libraryBooks, newBooks)
            displayBooks(libraryBooks)

        # OPTION 4 - INSERT A BOOK

        elif menuChoice == "4":
            bookTitle = input("Enter book title: ")

            try:
                bookIndex = int(input("Enter position: "))
                insertBook(libraryBooks, bookIndex, bookTitle)
            except ValueError:
                print("Please enter a valid number")

        # OPTION 5 - SEARCH FOR A BOOK

        elif menuChoice == "5":
            bookTitle = input("Enter title to search: ")

            bookIndexes = linearSearchBook(libraryBooks, bookTitle)

            if len(bookIndexes) > 0:
                for bookIndex in bookIndexes:
                    print("Book found:", libraryBooks[bookIndex],
                          "at index:", bookIndex)
            else:
                print("Book not found")

        # OPTION 6 - COUNT BOOK OCCURRENCES

        elif menuChoice == "6":
            bookTitle = input("Enter book title: ")

            totalBooks = countBooks(libraryBooks, bookTitle)

            print("Number of copies:", totalBooks)

        # OPTION 7 - REMOVE A BOOK

        elif menuChoice == "7":
            bookTitle = input("Enter title to remove: ")
            removeBook(libraryBooks, bookTitle)

        # OPTION 8 - REMOVE BOOK BY POSITION

        elif menuChoice == "8":
            try:
                bookIndex = int(input("Enter book index: "))
                removeBookAt(libraryBooks, bookIndex)
            except ValueError:
                print("Please enter a valid number")

        # OPTION 9 - SORT BOOKS ALPHABETICALLY

        elif menuChoice == "9":
            sortBooks(libraryBooks)
            displayBooks(libraryBooks)

        # OPTION 10 - SORT BOOKS DESCENDING

        elif menuChoice == "10":
            sortBooksDescending(libraryBooks)
            displayBooks(libraryBooks)

        # OPTION 11 - REVERSE BOOK ORDER

        elif menuChoice == "11":
            reverseBooks(libraryBooks)
            displayBooks(libraryBooks)

        # OPTION 12 - CREATE A BACKUP

        elif menuChoice == "12":
            backupBooksList = backupBooks(libraryBooks)

        # OPTION 13 - RESTORE THE LIBRARY

        elif menuChoice == "13":
            if backupBooksList is not None:
                restoreBooks(libraryBooks, backupBooksList)
                displayBooks(libraryBooks)
            else:
                print("No backup available")

        # OPTION 14 - CLEAR THE LIBRARY

        elif menuChoice == "14":
            confirmation = input(
                "Are you sure you want to clear all books? (yes/no): "
            )

            if confirmation.lower() == "yes":
                clearBooks(libraryBooks)
            else:
                print("Library was not cleared")

        # OPTION 15 - FIND DUPLICATE BOOKS

        elif menuChoice == "15":
            findDuplicates(libraryBooks)

        # OPTION 16 - REMOVE DUPLICATE BOOKS

        elif menuChoice == "16":
            removeDuplicates(libraryBooks)

        # OPTION 0 - EXIT PROGRAM

        elif menuChoice == "0":
            print("Goodbye!")
            break

        # INVALID MENU CHOICE

        else:
            print("Invalid choice. Please try again.")


# START THE PROGRAM

if __name__ == "__main__":
    main()

# Reflection questions
# 1. append() adds one item to the end of a list, extend() adds every item from another list.
# 2. index() gives a ValueError if the value is not in the list, so I check with "in" first.
# 3. Linear search checks each item one by one from the start until it finds a match.
# 4. remove() deletes by value, pop() deletes by position and gives back the removed item.
# 5. count() shows how many copies of a book there are, which helps find duplicates.
# 6. sort(reverse=True) sorts Z to A, reverse() just flips the current order without sorting.
# 7. copy() makes a separate list, but assigning just gives the same list a second name, so changes affect both.
# 8. Functions split a big program into small parts that are easier to test and reuse.
# 9. The menu just calls the functions I already made, so I did not have to write the code again.
# 10. Saving the books to a file, so the library is not lost when the program closes.