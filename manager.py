import csv
import random
import logging
import os
from file_handler import TransactionFileHandler

class TransactionManager:
    def __init__(self, filename="transactions.csv", initial_balance=1000.0):
        self.filename = filename
        self.balance = initial_balance

    def generate_transactions(self, count):
        """Generates and persists transactions to file."""
        current_bal = self.balance
        with TransactionFileHandler(self.filename, "w") as f:
            writer = csv.writer(f)
            writer.writerow(["tx_id", "type", "amount", "balance_after"])
            
            for i in range(1, count + 1):
                tx_type = random.choice(["CREDIT", "DEBIT"])
                if tx_type == "CREDIT":
                    amount = round(random.uniform(10, 500), 2)
                    current_bal += amount
                else:
                    amount = round(random.uniform(10, current_bal), 2)
                    current_bal -= amount
                
                writer.writerow([f"TXN{i:05}", tx_type, amount, round(current_bal, 2)])

    def transaction_generator(self):
        """Requirement: Lazy processor (Generator)."""
        with TransactionFileHandler(self.filename, "r") as f:
            reader = csv.DictReader(f)
            for row in reader:
                try:
                    yield {
                        "tx_id": row["tx_id"],
                        "type": row["type"],
                        "amount": float(row["amount"]),
                        "balance_after": float(row["balance_after"])
                    }
                except (ValueError, KeyError) as e:
                    logging.error(f"Malformed record skipped: {e}")
                    continue