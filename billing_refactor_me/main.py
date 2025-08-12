"""
This script serves as the main entry point for the billing system.
It collects client and item information, generates an invoice with
discounts, processes payment, and writes an invoice report.


Entry Point:
    Executed when run as a standalone script.
"""
from billing_refactor_me.billing.invoice_manager import InvoiceManager
from billing_refactor_me.billing.payment_handler import PaymentHandler
from billing_refactor_me.client.input_collector import InputCollector
from billing_refactor_me.client.report_writer import write_invoice_report

#TODO:
# Make CLI with arcparce (prilojenie koeto da raboti kato invois sistema, da dobavim client da mahnem klient, da dobavim poruchka koqto da startira main procesa, moje da izberem paiment, i opcq za generirane na invoic report)

class BillingAppError(Exception):
    "Exception for billing client app"


class BillingClientApp: # pylint: disable=too-few-public-methods
    """
    Main billing application class that coordinates the entire workflow.

    It handles:
    - Collecting client and item input
    - Generating an invoice
    - Applying discounts
    - Processing payment
    - Writing the invoice report
    """
    def __init__(self) -> None:
        self.client_info = InputCollector.get_client_info()
        self.invoice_items = InputCollector.get_items()

    def run(self) -> None:
        """
        Executes the billing process end-to-end.

        Workflow:
        - Initializes an invoice
        - Applies discount
        - Displays invoice summary
        - Calculates and prints total price
        - Processes payment
        - Writes invoice report to file

        Handles any exceptions that may occur during the process.
        """
        try:

            if not self.invoice_items:
                print("[INFO] Exiting the store with empty cart")
                return

            invoice = InvoiceManager(self.client_info, self.invoice_items) # type: ignore
            invoice.apply_discount()

            summary = invoice.generate_invoice_summary()
            print(summary)

            total_price = invoice.calculate_total()

            print("\n***************************************************\n")
            print(f"Charging customer '{self.client_info.name}' a total of: {total_price:.2f}")

            payment = PaymentHandler(total_price)
            # payment.make_payment(total_price)

            pay_amount = InputCollector.collect_payment_amount()
            status = payment.make_payment(pay_amount)

            if status == "Payment completed":

                write_invoice_report(
                    self.client_info.name,
                    self.invoice_items,
                    invoice.discount,
                    total_price
                )

                print("[INFO] Payment successful.")
            else:
                print(f"[INFO] Partial payment successful.\n"
                      f"Amount left {payment.remaining_balance}")

        except BillingAppError as error:
            print(f"[ERROR] {error}")


if __name__ == "__main__":
    app = BillingClientApp()
    app.run()
