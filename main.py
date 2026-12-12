



def calculate():
    try:
        # Get price and quantity
        price = float(("price").value)
        quantity = int(("quantity").value)

        # Check quantity
        if quantity <= 0:
            ("result").write("Quantity must be at least 1.")
            return

        # Calculate total
        total = price * quantity

        # Apply discount
        if total >= 200:
            total = total - (total * 0.10)

        elif total >= 100:
            total = total - (total * 0.05)

        # Display final total
    
    except ValueError:
        # Handle invalid input
        ("result").write("Please enter numbers only.")