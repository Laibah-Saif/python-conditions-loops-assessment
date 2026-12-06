"""
Smart Pharmacy Inventory and Sales System
Topic: Loops (for, range(), conditions inside loops, counters, accumulators)

Processes a number of medicines, calculates sales and remaining stock,
warns about low stock and prints the daily revenue report.
"""

LOW_STOCK_LIMIT = 10   # remaining stock below this needs restocking

print("=" * 50)
print("   SMART PHARMACY INVENTORY AND SALES SYSTEM")
print("=" * 50)

# ---- How many medicines? (must be a whole number of at least 1) ----
while True:
    try:
        total_medicines = int(input("How many medicines do you want to process? "))
        if total_medicines < 1:
            print("  Error: enter at least 1 medicine.")
        else:
            break
    except ValueError:
        print("  Error: please enter a whole number.")

# ---- Accumulator and counters ----
total_revenue = 0.0        # accumulator: adds up every sale amount
medicines_processed = 0    # counter: medicines completed
restock_count = 0          # counter: medicines with low remaining stock

# ---- Main loop: one pass per medicine ----
for i in range(1, total_medicines + 1):
    print(f"\n--- Medicine {i} of {total_medicines} ---")

    # Name must not be empty
    while True:
        medicine_name = input("Medicine name: ").strip()
        if medicine_name == "":
            print("  Error: name cannot be empty.")
        else:
            break

    # Stock: whole number, 0 or more
    while True:
        try:
            stock = int(input("Stock available: "))
            if stock < 0:
                print("  Error: stock cannot be negative.")
            else:
                break
        except ValueError:
            print("  Error: please enter a whole number.")

    # Price per unit: number greater than 0
    while True:
        try:
            price = float(input("Price per unit (Rs.): "))
            if price <= 0:
                print("  Error: price must be greater than 0.")
            else:
                break
        except ValueError:
            print("  Error: please enter a valid number.")

    # Quantity sold: whole number, 0 or more, and not more than stock
    while True:
        try:
            quantity_sold = int(input("Quantity sold: "))
            if quantity_sold < 0:
                print("  Error: quantity cannot be negative.")
            elif quantity_sold > stock:
                print(f"  Error: only {stock} units in stock. Enter {stock} or less.")
            else:
                break
        except ValueError:
            print("  Error: please enter a whole number.")

    # Calculations
    sale_amount = quantity_sold * price
    remaining_stock = stock - quantity_sold

    total_revenue += sale_amount   # add to accumulator
    medicines_processed += 1       # update counter

    print(f"Sale amount     : Rs. {sale_amount:,.2f}")
    print(f"Remaining stock : {remaining_stock}")

    # Low-stock check inside the loop
    if remaining_stock < LOW_STOCK_LIMIT:
        restock_count += 1
        print(f"  WARNING: Low stock for {medicine_name}! Needs restocking.")

# ---- Final report ----
print()
print("=" * 50)
print("          DAILY PHARMACY REPORT")
print("=" * 50)
print(f"Medicines processed         : {medicines_processed}")
print(f"Total revenue               : Rs. {total_revenue:,.2f}")
print(f"Medicines needing restock   : {restock_count}")
print("=" * 50)
