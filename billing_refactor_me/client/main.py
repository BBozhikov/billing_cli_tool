from billing_refactor_me.billing.invoice_manager import InvoiceManager
from billing_refactor_me.billing.payment_handler import PaymentHandler
from billing_refactor_me.client.client_info import Client
from billing_refactor_me.client.report_writer import write_invoice_report

DEFAULT_ITEMS = [
    {"description": "item1", "price": 100.0},
    {"description": "item2", "price": 200.0}
]

class BillingClientApp:

    def __init__(self) -> None:
        # self.client_name = "Test Client"
        self.client = Client("Test Client", "DEFAULT")

        self.invoice_items = DEFAULT_ITEMS

    def run(self) -> None:
        """
        Executes everything.
        """
        try:
            invoice = InvoiceManager(self.client, self.invoice_items)
            invoice.apply_discount()

            summary = invoice.generate_invoice_summary()
            print(summary)

            total = invoice.calculate_total()
            print(f"Charging customer '{self.client.name}' a total of: {total:.2f}")

            payment = PaymentHandler(total)
            payment.make_payment(total)

            write_invoice_report(
                self.client.name,
                self.invoice_items,
                0.1,
                total
            )

            print("[INFO] Payment successful.")

        except Exception as error:
            print(f"[ERROR] {error}")


if __name__ == "__main__":
    app = BillingClientApp()
    app.run()

