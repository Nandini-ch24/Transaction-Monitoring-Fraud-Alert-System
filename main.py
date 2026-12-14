import csv
from datetime import datetime, timedelta
from config import AMOUNT_THRESHOLD, REPEAT_TIME_WINDOW, FAILED_TRANSACTION_LIMIT
print("=======================================")
print("TRANSACTION MONITORING AND FRAUD ALERT")
print("========================================")

print("Welcome to Transaction Monitoring System!")
#Transaction details 
transaction_id = "T001"
customer_id = "c101"
timestamp = "2026-12-13 10:30:00"
amount = 5000.0
channel = "UPI"
status = "Success"
print("\nTransaction Details:")
print(f"Transaction ID: {transaction_id}")
print(f"Customer ID: {customer_id}")
print(f"Timestamp: {timestamp}")
print(f"Amount: {amount}")
print(f"Channel: {channel}")
print(f"Status: {status}")
# Function to read transaction records

def read_transactions():
    transactions = []

    with open("transactions.csv", "r", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            transactions.append(row)

    return transactions
# Read transaction data

transactions = read_transactions()

print("\nTotal Transactions:", len(transactions))
print("Transaction Records:", transactions)

# Function to validate transaction records

from datetime import datetime


# Function to validate transaction records

def validate_transactions(transactions):

    valid_transactions = []
    invalid_records = []

    required_fields = [
        "transaction_id",
        "customer_id",
        "timestamp",
        "amount",
        "channel",
        "status"
    ]

    for row in transactions:

        errors = []

        # Check missing fields
        for field in required_fields:

            value = row.get(field)

            if value is None or not str(value).strip():
                errors.append(f"Missing {field}")

        # Validate transaction amount
        amount = row.get("amount")

        if amount is not None and str(amount).strip():

            try:
                float(amount)

            except ValueError:
                errors.append("Invalid amount")

        # Validate timestamp
        timestamp = row.get("timestamp")

        if timestamp is not None and str(timestamp).strip():

            try:
                datetime.strptime(
                    timestamp,
                    "%Y-%m-%d %H:%M:%S"
                )

            except ValueError:
                errors.append("Invalid timestamp")

        # Separate valid and invalid records
        if errors:

            invalid_records.append({
                "record": row,
                "errors": errors
            })

        else:
            valid_transactions.append(row)

    return valid_transactions, invalid_records
# Validate transaction records

valid_transactions, invalid_records = validate_transactions(transactions)

print("\nData Validation Results")
print("Valid Transactions:", len(valid_transactions))
print("Invalid Transactions:", len(invalid_records))

from config import AMOUNT_THRESHOLD

# Function to detect high-amount transactions

def detect_high_amount(valid_transactions):

    alerts = []

    for transaction in valid_transactions:

        amount = float(transaction["amount"])

        if amount > AMOUNT_THRESHOLD:

            alert = {
                "transaction_id": transaction["transaction_id"],
                "customer_id": transaction["customer_id"],
                "amount": amount,
                "rule": "HIGH_AMOUNT",
                "reason": f"Transaction amount {amount} exceeds the threshold of {AMOUNT_THRESHOLD}",
                "priority": "High"
            }

            alerts.append(alert)

    return alerts
# High amount monitoring

high_amount_alerts = detect_high_amount(valid_transactions)

print("\nHigh Amount Alerts")

for alert in high_amount_alerts:
    print("\n" + str(alert))

# Function to detect repeated transactions

def detect_repeated_transactions(valid_transactions):

    repeated_alerts = []

    customer_transactions = {}

    for transaction in valid_transactions:

        customer_id = transaction["customer_id"]

        timestamp = datetime.strptime(
            transaction["timestamp"],
            "%Y-%m-%d %H:%M:%S"
        )

        if customer_id not in customer_transactions:
            customer_transactions[customer_id] = []

        for previous_time in customer_transactions[customer_id]:

            time_difference = timestamp - previous_time

            if timedelta(0) < time_difference <= timedelta(minutes=REPEAT_TIME_WINDOW):

                alert = {
                    "transaction_id": transaction["transaction_id"],
                    "customer_id": customer_id,
                    "rule": "REPEATED_TRANSACTION",
                    "reason": f"Repeated transaction within {REPEAT_TIME_WINDOW} minutes",
                    "priority": "Medium"
                }

                repeated_alerts.append(alert)
                break

        customer_transactions[customer_id].append(timestamp)

    return repeated_alerts
# Repeated transaction monitoring

repeated_alerts = detect_repeated_transactions(valid_transactions)

print("\nRepeated Transaction Alerts")

for alert in repeated_alerts:
    print("\n" + str(alert))

# Function to detect multiple failed transactions

def detect_failed_transactions(valid_transactions):

    failed_alerts = []

    customer_failures = {}

    # Group failed transactions by customer
    for transaction in valid_transactions:

        customer_id = transaction["customer_id"]

        status = transaction["status"].strip().lower()

        if status == "failed":

            if customer_id not in customer_failures:
                customer_failures[customer_id] = []

            customer_failures[customer_id].append(transaction)

    # Check customers who crossed the failure limit
    for customer_id, failed_records in customer_failures.items():

        if len(failed_records) >= FAILED_TRANSACTION_LIMIT:

            for transaction in failed_records:

                alert = {
                    "transaction_id": transaction["transaction_id"],
                    "customer_id": customer_id,
                    "rule": "MULTIPLE_FAILED_TRANSACTIONS",
                    "reason": f"Customer has {len(failed_records)} failedtransactions",
                    "priority": "High"
                }

                failed_alerts.append(alert)

    return failed_alerts
# Multiple failed transaction monitoring

failed_alerts = detect_failed_transactions(valid_transactions)

print("\nMultiple Failed Transaction Alerts")

for alert in failed_alerts:
    print(alert)

# Function to combine all monitoring alerts

def generate_alerts(high_amount_alerts, repeated_alerts, failed_alerts):

    all_alerts = []

    all_alerts.extend(high_amount_alerts)
    all_alerts.extend(repeated_alerts)
    all_alerts.extend(failed_alerts)

    unique_alerts = []
    seen_alerts = set()

    for alert in all_alerts:

        alert_key = (
            alert["transaction_id"],
            alert["rule"]
        )

        if alert_key not in seen_alerts:

            seen_alerts.add(alert_key)
            unique_alerts.append(alert)

    return unique_alerts
# Generate central alert list

all_alerts = generate_alerts(
    high_amount_alerts,
    repeated_alerts,
    failed_alerts
)

print("\n========== ALL TRANSACTION ALERTS ==========")

for alert in all_alerts:
    print(alert)

print("\nTotal Alerts:", len(all_alerts))

# Function to generate customer-wise alert summary

def customer_alert_summary(all_alerts):

    customer_summary = {}

    for alert in all_alerts:

        customer_id = alert["customer_id"]

        if customer_id not in customer_summary:
            customer_summary[customer_id] = 0

        customer_summary[customer_id] += 1

    return customer_summary

# Generate customer-wise summary

summary = customer_alert_summary(all_alerts)

print("\n========== CUSTOMER-WISE ALERT SUMMARY ==========")

for customer_id, alert_count in summary.items():

    print("Customer ID:", customer_id)
    print("Total Alerts:", alert_count)
    print("--------------------------------")

# Function to generate transaction review queue

def generate_review_queue(all_alerts, valid_transactions):

    review_queue = []

    transaction_details = {}

    for transaction in valid_transactions:
        transaction_id = transaction["transaction_id"]
        transaction_details[transaction_id] = transaction

    for alert in all_alerts:

        transaction_id = alert["transaction_id"]

        transaction = transaction_details[transaction_id]

        review_record = {
            "transaction_id": transaction_id,
            "customer_id": alert["customer_id"],
            "timestamp": transaction["timestamp"],
            "amount": transaction["amount"],
            "channel": transaction["channel"],
            "status": transaction["status"],
            "rule": alert["rule"],
            "reason": alert["reason"],
            "priority": alert["priority"]
        }

        review_queue.append(review_record)

    return review_queue
# Generate transaction review queue

review_queue = generate_review_queue(all_alerts, valid_transactions)

print("\n========== TRANSACTION REVIEW QUEUE ==========")

for record in review_queue:
    print(record)

print("\nTotal Records for Review:", len(review_queue))

# Function to generate triggered rules summary

def triggered_rules_summary(all_alerts):

    rule_summary = {}

    for alert in all_alerts:

        rule = alert["rule"]

        if rule not in rule_summary:
            rule_summary[rule] = 0

        rule_summary[rule] += 1

    return rule_summary

# Generate triggered rules summary

rules_summary = triggered_rules_summary(all_alerts)

print("\n========== TRIGGERED RULES SUMMARY ==========")

for rule, count in rules_summary.items():

    print("Rule:", rule)
    print("Total Alerts:", count)
    print("--------------------------------")

# Function to save reports as CSV files

def write_csv_report(filename, fieldnames, records):

    with open(filename, "w", newline="") as file:

        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()
        writer.writerows(records)

    print(filename, "generated successfully!")

# 1. Save Transaction Review Queue

write_csv_report(
    "reports/review_queue.csv",
    [
        "transaction_id",
        "customer_id",
        "timestamp",
        "amount",
        "channel",
        "status",
        "rule",
        "reason",
        "priority"
    ],
    review_queue
)


# 2. Save Customer-wise Alert Summary

customer_records = []

for customer_id, alert_count in summary.items():

    customer_records.append({
        "customer_id": customer_id,
        "total_alerts": alert_count
    })

write_csv_report(
    "reports/customer_summary.csv",
    ["customer_id", "total_alerts"],
    customer_records
)


# 3. Save Triggered Rules Summary

rule_records = []

for rule, count in rules_summary.items():

    rule_records.append({
        "rule": rule,
        "total_alerts": count
    })

write_csv_report(
    "reports/triggered_rules.csv",
    ["rule", "total_alerts"],
    rule_records
)


# 4. Save Invalid Records Report


# 4. Save Invalid Records Report

invalid_report_records = []

for item in invalid_records:

    record = item["record"].copy()
    record["errors"] = "; ".join(item["errors"])

    invalid_report_records.append(record)

write_csv_report(
    "reports/invalid_records.csv",
    [
        "transaction_id",
        "customer_id",
        "timestamp",
        "amount",
        "channel",
        "status",
        "errors"
    ],
    invalid_report_records
)