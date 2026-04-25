from utils import books

def show():
    print("\n" + "="*40)
    print("📚  AVAILABLE BOOKS IN LIBRARY  📚")
    print("="*40)

    if len(books) == 0:
        print("❌ No books available in the library!")
    else:
        print("\n📖 Book List:\n")
        for i, book in enumerate(books, start=1):
            print(f"{i}. {book}")

    print("="*40)