from database import create_table
from expenses import add, view_all, view_by_category, summary


def main():
    create_table()
    
    while True:
        print("\n" + "=" * 40)
        print("         EXPENSE TRACKER")
        print("=" * 40)
        print("1. Add expense")
        print("2. View all expenses")
        print("3. View by category")
        print("4. Summary")
        print("5. Exit")
        print("=" * 40)
        
        choice = input("Enter choice (1-5): ").strip()
        
        if choice == "1":
            amount = float(input("Amount (₹): "))
            category = input("Category (Food/Transport/Shopping/Bills/Other): ").strip()
            description = input("Description: ").strip()

            payment = input("Payment (Cash/UPI/Card): ").strip()
            add(amount, category, description, payment)
            
        elif choice == "2":
            view_all()
        
        elif choice == "3":
            category = input("Enter category: ").strip()
            view_by_category(category)
            
        elif choice == "4":
            summary()
            
        elif choice == "5":
            print("\nGoodbye!")
            break
            
        else:
            print("\nInvalid choice. Enter 1-5.")

if __name__ == "__main__":
    main()
            
            
        