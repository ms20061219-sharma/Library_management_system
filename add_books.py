from utils import books

def add():
    print("\n" + "="*40)
    print("📚  ADD NEW BOOK TO LIBRARY  📚")
    print("="*40)

    book_name = input("👉 Enter the Book Name: ").strip().upper()

    if book_name == "":
        print("❌ Book name cannot be empty!")
        return

    if book_name in books:
        print("⚠️ This book already exists in the library.")
    else:
        books.append(book_name)
        print("\n✅ Book Added Successfully!")
        print(f"📖 Book Name: {book_name}")

    print("="*40)