def process_payment(amount):
    if amount <= 0:
        return "Invalid payment amount"

    return f"Payment of Rs. {amount} recorded successfully"