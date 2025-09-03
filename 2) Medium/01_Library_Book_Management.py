# Step 1: Define book class to store book details
class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
     
    # This will help print book details nicely
    def __str__(self):
        return f"📘 {self.title} by {self.author}"


# Step 2: Define Library class to manage books
class Library:
    def __init__(self):
        self.books = []  # list to store Book objects
    
    # Add a new book
    def add_book(self, title, author):
        book = Book(title, author)  # create a new Book object
        self.books.append(book)     # add to library list
        print(f"✅ Book '{title}' added successfully!\n")
    
    # Search book by title (case-insensitive, supports partial search)
    def search_book(self, title):
        found_books = [book for book in self.books if title.lower() in book.title.lower()]
        if found_books:
            print("\n🔎 Search Results:")
            for book in found_books:
                print(book)
        else:
            print("❌ No book found with that title.\n")
    
    # Show all books in library
    def show_all_books(self):
        if not self.books:
            print("📂 No books available in the library.\n")
        else:
            print("\n📚 All Books in Library:")
            for book in self.books:
                print(book)
        print("\n")


# Step 3: Create a menu-driven CLI program
def main():
    library = Library()  # create Library object
    
    while True:
        # Show menu
        print("==== Library Book Management ====")
        print("1. Add Book")
        print("2. Search Book by Title")
        print("3. Show All Books")
        print("4. Exit")
        
        choice = input("Enter your choice (1-4): ")
        
        # Step 4: Handle user input
        if choice == "1":
            title = input("Enter book title: ")
            author = input("Enter book author: ")
            library.add_book(title, author)   # call add_book()
        
        elif choice == "2":
            title = input("Enter title to search: ")
            library.search_book(title)        # call search_book()
        
        elif choice == "3":
            library.show_all_books()          # call show_all_books()
        
        elif choice == "4":
            print("👋 Exiting... Goodbye!")   # exit loop
            break
        else:
            print("❌ Invalid choice. Please enter 1-4.\n")


# Step 5: Run the program
if __name__ == "__main__":
    main()
