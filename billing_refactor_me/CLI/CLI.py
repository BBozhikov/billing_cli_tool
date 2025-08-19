"""
Command-line interface for managing billing operations.

Supports adding clients, discounts, and items, generating bills,
and printing invoice reports.
"""
import argparse
from billing_refactor_me.CLI import logic
from billing_refactor_me.CLI import validations_CLI as valid

def main():
    """
    Entry point for the billing CLI tool.

    Parses command-line arguments and routes to the corresponding logic.
    """
    parser = argparse.ArgumentParser(description="Billing CLI Tool")
    subparsers = parser.add_subparsers(dest="command", required=True, help="Available commands")

    add_client_parser = subparsers.add_parser("add_client", help="Add a new client")
    add_client_parser.add_argument("--name", required=True, type=str, help="Name of the client")
    add_client_parser.add_argument("--type", required=True, type=valid.valid_discount_check, help="Type of the client(e.g.,VIP, DEFAULT)")

    add_discount_parser = subparsers.add_parser("add_discount", help="Add a discount")
    add_discount_parser.add_argument("--name", required=True, type=valid.uppercase_type, help="Category name")
    add_discount_parser.add_argument("--percentage", required=True, type=valid.valid_percentage_range, help="Discount percentage")

    bill_parser = subparsers.add_parser("bill", help="Generate a bill")
    bill_parser.add_argument("--name", required=True, type=valid.valid_name_check, help="Client name")
    bill_parser.add_argument("--items", required=True, type=valid.validate_item, help="Items list comma-separated in format item:quantity")

    invoice_report_parser = subparsers.add_parser("invoice_report", help="Generate an invoice report")
    invoice_report_parser.add_argument("--id", required=True, help="invoice id")

    add_item_parser = subparsers.add_parser("add_item", help="Adds a new item to the database")
    add_item_parser.add_argument("--name", required=True, type=str, help="Product name")
    add_item_parser.add_argument("--price", required=True, type=valid.valid_price, help="Price for a single item")

    args = parser.parse_args()

    if args.command == "add_client":
        logic.add_client(args.name, args.type)
    elif args.command == "add_discount":
        logic.add_discount(args.name, args.percentage / 100)
    elif args.command == "invoice_report":
        logic.invoice_report(args.id)
    elif args.command == "bill":
        item_str = args.items
        logic.billing_start(args.name, item_str)
    elif args.command == "add_item":
        logic.add_item(args.name, args.price)

if __name__ == "__main__":
    main()
