"""
Module: report_writer.py

Handles the creation and writing of invoice reports in CSV format.
This module ensures the report directory exists and appends new invoice
records to the CSV file after successful transactions.
"""

import csv
from pathlib import Path
from typing import List, Dict
from billing_refactor_me.billing.totals import TotalsCalculator

# Constants
REPORT_DIR = Path("report")
CSV_FILE = REPORT_DIR / "invoices.csv"


def write_invoice_report(
    client_name: str,
    items,
    discount: float,
    total_after_discount: float
) -> None:
    """
    Writes invoice data to a CSV report file. If the file does not exist,
    it will be created with headers.

    :param client_name: Name of the client.
    :param items: List of items (dicts with 'description' and 'price').
    :param discount: Discount applied as a float (e.g., 0.1 for 10%).
    :param total_after_discount: Final total after applying the discount.
    """
    try:
        REPORT_DIR.mkdir(exist_ok=True)

        is_new_file = not CSV_FILE.exists()

        with open(CSV_FILE, mode="a", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)

            if is_new_file:
                writer.writerow([
                    "Client",
                    "Items Count",
                    "Total Before Discount",
                    "Discount (%)",
                    "Total After Discount"
                ])

            calc = TotalsCalculator()
            total_before_discount = calc.calculate_gross_total(items)
            writer.writerow([
                client_name,
                len(items),
                f"{total_before_discount:.2f}",
                f"{discount * 100:.0f}",
                f"{total_after_discount:.2f}"
            ])

    except FileNotFoundError as e:
        print(f"[ERROR] Failed to write report: {e}")
