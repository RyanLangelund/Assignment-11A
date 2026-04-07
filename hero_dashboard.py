"""
-----------------------------------------------------------------------
ASSIGNMENT 11A: THE OFFICE HERO DASHBOARD
-----------------------------------------------------------------------
[ ] 1. Header Docstring included.
[ ] 2. Global constants OFFICE_NAME and TAX_RATE defined in ALL_CAPS.
[ ] 3. Function 'process_expenses' returns TWO values (float, string).
[ ] 4. main() function uses try/except for numeric price/qty inputs.
[ ] 5. main() calls function using KEYWORD ARGUMENTS.
[ ] 6. main() correctly unpacks and prints both return values.
-----------------------------------------------------------------------
"""

OFFICE_NAME = "Main Office"
TAX_RATE = 0.05


def process_expenses(item_name, price, quantity):
    subtotal = price * quantity
    tax = subtotal * TAX_RATE
    total = subtotal + tax

    summary = f"{item_name} x{quantity} total is ${total:.2f}"

    return total, summary


def main():
    item = input("Enter item name: ")

    try:
        price = float(input("Enter price: "))
    except ValueError:
        print("Invalid price, using 1.00")
        price = 1.00

    try:
        quantity = int(input("Enter quantity: "))
    except ValueError:
        print("Invalid quantity, using 1")
        quantity = 1

    final_total, summary_text = process_expenses(
        item_name=item, price=price, quantity=quantity
    )

    print("Office:", OFFICE_NAME)
    print(summary_text)
    print(f"Final total: ${final_total:.2f}")


main()
