from manager import TransactionManager
from logger_config import setup_logging

def run_app():
    setup_logging()
    
    manager = TransactionManager(initial_balance=2500.0)
    manager.generate_transactions(1000)

    total_count = 0
    total_credit = 0
    total_debit = 0
    final_bal = 0

    print("\n--- Summary Report ---")
    for tx in manager.transaction_generator():
        total_count += 1
        if tx["type"] == "CREDIT":
            total_credit += tx["amount"]
        else:
            total_debit += tx["amount"]
        final_bal = tx["balance_after"]

    print(f"Transactions Processed: {total_count}")
    print(f"Total Credited:         ${total_credit:,.2f}")
    print(f"Total Debited:          ${total_debit:,.2f}")
    print(f"Ending Balance:         ${final_bal:,.2f}\n")

if __name__ == "__main__":
    run_app()