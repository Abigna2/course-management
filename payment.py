def process_payment(amount):
    if amount <= 0:
        return "Invalid payment amount"

    return f"Payment of Rs. {amount} recorded successfully"

def calculate_balance(total_fee, amount_paid):
    if total_fee <= 0 or amount_paid < 0:
        return "Invalid payment details"

    if amount_paid >= total_fee:
        return "Payment completed"

    return f"Remaining balance: Rs. {total_fee - amount_paid}"