from utils import books, issue_books
from datetime import datetime

def issue():
    print(f"\n{'='*40}")
    print(f"{'📖  ISSUE BOOK  📖':^40}")
    print(f"{'='*40}")

    book_name = input("👉 Enter Book Name to Issue: ").strip().upper()
    date_str = input("👉 Enter Date of Issuing (DD-MM-YYYY): ").strip()

    if book_name in books:
        
        
        try:
            
            issue_date = datetime.strptime(date_str, "%d-%m-%Y")
            
            books.remove(book_name)
            issue_books[book_name] = issue_date 
            
            print(f"\n✅ {book_name} recorded as issued on {date_str}!")
        except ValueError:
            print(f"❌ Invalid date! Use the format: 24-04-2026")
    else:
        print(f"\n❌ '{book_name}' is not in the library list.")

    print(f"{'='*40}")