
import csv
from datetime import datetime, timedelta

# Dataset column names

fields = [
    "transaction_id",
    "customer_id",
    "timestamp",
    "amount",
    "channel",
    "status"
]

# First 10 existing test transactions

transactions = [
    ["T001", "C101", "2026-12-13 10:30:00", "5000", "UPI", "Success"],
    ["T002", "C102", "2026-12-13 10:35:00", "2000", "Card", "Success"],
    ["T003", "C103", "2026-12-13 10:40:00", "75000", "UPI", "Success"],
    ["T004", "C104", "2026-12-13 11:00:00", "2000", "UPI", "Success"],
    ["T005", "C104", "2026-12-13 11:03:00", "3000", "UPI", "Success"],
    ["T006", "C105", "2026-12-13 12:00:00", "1500", "UPI", "Failed"],
    ["T007", "C105", "2026-12-13 12:05:00", "2500", "Card", "Failed"],
    ["T008", "C105", "2026-12-13 12:10:00", "3000", "UPI", "Failed"],
    ["T009", "C106", "2026-12-13 13:00:00", "abc", "UPI", "Success"],
    ["T010", "C107", "2026-12-13 13:05:00", "2000", "UPI", "Success"]
]

# Additional deliberately seeded test cases

transactions.extend([
    ["T011", "C108", "2026-12-13 13:10:00", "90000", "UPI", "Success"],
    ["T012", "C109", "2026-12-13 13:15:00", "1500", "Card", "Success"],
    ["T013", "C109", "2026-12-13 13:17:00", "2500", "Card", "Success"],
    ["T014", "C110", "2026-12-13 13:20:00", "1000", "UPI", "Failed"],
    ["T015", "C110", "2026-12-13 13:22:00", "2000", "UPI", "Failed"],
    ["T016", "C110", "2026-12-13 13:24:00", "3000", "Card", "Failed"]
])

# Generate normal transactions

start_time = datetime(2026, 12, 14, 9, 0, 0)

for i in range(17, 101):

    timestamp = start_time + timedelta(minutes=(i - 17) * 5)

    transaction = [
        f"T{i:03}",
        f"C{i + 200}",
        timestamp.strftime("%Y-%m-%d %H:%M:%S"),
        str(1000 + i * 100),
        "UPI" if i % 2 == 0 else "Card",
        "Success"
    ]

    transactions.append(transaction)

# Write transactions into CSV

with open("transactions.csv", "w", newline="") as file:

    writer = csv.writer(file)

    writer.writerow(fields)
    writer.writerows(transactions)

print("Dataset generated successfully!")
print("Total Transactions:", len(transactions))
