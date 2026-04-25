from utils import issue_books, books, FINE_PER_DAY, GRACE_PERIOD
from datetime import datetime

def return_book():
    print(f"\n{'='*40}")
    print(f"{'🔄  RETURN BOOK  🔄':^40}")
    print(f"{'='*40}")

    book_name = input("👉 Enter Book Name to Return: ").strip().upper()

    if book_name in issue_books:
        # This line pauses the program for the withdrawal date
        withdraw_date_str = input("👉 Enter Date of Withdrawing (DD-MM-YYYY): ").strip()
        
        try:
            issue_date = issue_books[book_name]
            withdraw_date = datetime.strptime(withdraw_date_str, "%d-%m-%Y")
            
            # Math: Subtracting the two dates you just entered
            days_kept = (withdraw_date - issue_date).days
            
            if days_kept < 0:
                print(f"⚠️ Error: Withdrawal date cannot be before issue date!")
                return

            fine = 0
            if days_kept > GRACE_PERIOD:
                fine = (days_kept - GRACE_PERIOD) * FINE_PER_DAY

            # Update Library storage
            del issue_books[book_name]
            books.append(book_name)

            print(f"\n✅ Return Processed!")
            print(f"📅 Days Kept: {days_kept}")
            
            if fine > 0:
                print(f"💰 LATE FINE: {fine} Rupees")
            else:
                print(f"✨ Returned on time. No fine applied.")
                
        except ValueError:
            print(f"❌ Invalid date! Please type it like: 28-04-2026")
    else:
        print(f"\n⚠️ No issue record found for '{book_name}'.")

    print(f"{'='*40}")