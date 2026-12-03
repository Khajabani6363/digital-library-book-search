
# DIGITAL LIBRARY BOOK SEARCH SYSTEM
# Syllabus: Hashing, Chaining, Open Addressing,
# Linear Search and Binary Search

TABLE_SIZE = 7


# ----------------------------------
# BOOK DATABASE
# ----------------------------------

books = [
    {"isbn": "1001", "title": "Python Programming", "author": "John Smith"},
    {"isbn": "1008", "title": "Data Structures", "author": "Mark Allen"},
    {"isbn": "1015", "title": "Digital Electronics", "author": "Thomas Floyd"},
    {"isbn": "1022", "title": "Computer Networks", "author": "Andrew Tanenbaum"},
    {"isbn": "1029", "title": "Database Management", "author": "Raghu Ramakrishnan"},
    {"isbn": "1036", "title": "Operating Systems", "author": "Galvin"},
]


# ----------------------------------
# HASH FUNCTION
# ----------------------------------

def hash_function(isbn):
    # Sum of ISBN digits modulo table size
    return sum(int(digit) for digit in isbn) % TABLE_SIZE


# ----------------------------------
# 1. CHAINING METHOD
# ----------------------------------

class ChainingHashTable:

    def __init__(self):
        self.table = [[] for _ in range(TABLE_SIZE)]
        self.collisions = 0

    def insert(self, book):
        index = hash_function(book["isbn"])

        if self.table[index]:
            self.collisions += 1

        self.table[index].append(book)

    def search(self, isbn):
        index = hash_function(isbn)

        for book in self.table[index]:
            if book["isbn"] == isbn:
                return book

        return None

    def display(self):
        print("\n--- CHAINING HASH TABLE ---")

        for index, bucket in enumerate(self.table):
            print(f"Index {index}: ", end="")

            if bucket:
                print(" -> ".join(
                    book["isbn"] + " (" + book["title"] + ")"
                    for book in bucket
                ))
            else:
                print("Empty")


# ----------------------------------
# 2. OPEN ADDRESSING
# LINEAR PROBING
# ----------------------------------

class OpenAddressingHashTable:

    def __init__(self):
        self.table = [None] * TABLE_SIZE
        self.collisions = 0

    def insert(self, book):
        index = hash_function(book["isbn"])

        for i in range(TABLE_SIZE):
            position = (index + i) % TABLE_SIZE

            if self.table[position] is None:
                self.table[position] = book
                return

            self.collisions += 1

        print("Hash table is full!")

    def search(self, isbn):
        index = hash_function(isbn)

        for i in range(TABLE_SIZE):
            position = (index + i) % TABLE_SIZE
            book = self.table[position]

            if book is None:
                return None

            if book["isbn"] == isbn:
                return book

        return None

    def display(self):
        print("\n--- OPEN ADDRESSING HASH TABLE ---")

        for index, book in enumerate(self.table):
            if book:
                print(
                    f"Index {index}: {book['isbn']} - {book['title']}"
                )
            else:
                print(f"Index {index}: Empty")


# ----------------------------------
# CREATE BOTH HASH TABLES
# ----------------------------------

chaining = ChainingHashTable()
open_addressing = OpenAddressingHashTable()

for book in books:
    chaining.insert(book)
    open_addressing.insert(book)


# ----------------------------------
# 3. LINEAR SEARCH BY TITLE
# ----------------------------------

def linear_search(title):

    for book in books:
        if book["title"].lower() == title.lower():
            return book

    return None


# ----------------------------------
# 4. BINARY SEARCH BY TITLE
# ----------------------------------

def binary_search(title):

    sorted_books = sorted(
        books,
        key=lambda book: book["title"].lower()
    )

    low = 0
    high = len(sorted_books) - 1

    while low <= high:

        mid = (low + high) // 2

        current_title = sorted_books[mid]["title"].lower()

        if current_title == title.lower():
            return sorted_books[mid]

        elif title.lower() < current_title:
            high = mid - 1

        else:
            low = mid + 1

    return None


# ----------------------------------
# DISPLAY BOOK DETAILS
# ----------------------------------

def display_book(book):

    if book:
        print("\nBook Found!")
        print("ISBN   :", book["isbn"])
        print("Title  :", book["title"])
        print("Author :", book["author"])

    else:
        print("\nBook Not Found!")


# ----------------------------------
# 5. COLLISION COMPARISON
# ----------------------------------

def compare_collisions():

    print("\n===== COLLISION COMPARISON =====")

    print("Chaining collisions       :",
          chaining.collisions)

    print("Open Addressing collisions:",
          open_addressing.collisions)

    print("\nChaining stores colliding books")
    print("in the same bucket using lists.")

    print("\nOpen Addressing stores colliding")
    print("books in another empty position")
    print("using linear probing.")


# ----------------------------------
# 6. MAIN MENU
# ----------------------------------

def main():

    while True:

        print("\n================================")
        print("   DIGITAL LIBRARY BOOK SYSTEM")
        print("================================")

        print("1. Display All Books")
        print("2. Search Book by ISBN")
        print("3. Search Book by Title (Linear)")
        print("4. Search Book by Title (Binary)")
        print("5. Display Chaining Hash Table")
        print("6. Display Open Addressing Table")
        print("7. Compare Collision Methods")
        print("8. Add New Book")
        print("9. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":

            print("\n--- ALL LIBRARY BOOKS ---")

            for book in books:
                display_book(book)

        elif choice == "2":

            isbn = input("Enter ISBN: ")

            print("\nSearching using Chaining:")
            display_book(chaining.search(isbn))

            print("\nSearching using Open Addressing:")
            display_book(open_addressing.search(isbn))

        elif choice == "3":

            title = input("Enter book title: ")

            print("\nLinear Search Result:")
            display_book(linear_search(title))

        elif choice == "4":

            title = input("Enter book title: ")

            print("\nBinary Search Result:")
            display_book(binary_search(title))

        elif choice == "5":

            chaining.display()

        elif choice == "6":

            open_addressing.display()

        elif choice == "7":

            compare_collisions()

        elif choice == "8":

            isbn = input("Enter ISBN: ")
            title = input("Enter book title: ")
            author = input("Enter author name: ")

            if any(book["isbn"] == isbn for book in books):
                print("This ISBN already exists!")

            else:
                new_book = {
                    "isbn": isbn,
                    "title": title,
                    "author": author
                }

                books.append(new_book)
                chaining.insert(new_book)
                open_addressing.insert(new_book)

                print("Book added successfully!")

        elif choice == "9":

            print("Thank you for using Digital Library!")
            break

        else:

            print("Invalid choice! Try again.")


# ----------------------------------
# RUN PROJECT
# ----------------------------------

if __name__ == "__main__":
    main()
