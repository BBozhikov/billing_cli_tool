from billing_refactor_me.billing.invoice_manager import InvoiceManager
from  billing_refactor_me.billing.payment_handler import PaymentHandler
from billing_refactor_me.client.input_collector import InputCollector
from billing_refactor_me.client.report_writer import write_invoice_report


class BillingClientApp:

    def __init__(self) -> None:
        self.client_info = InputCollector.get_client_info()
        self.invoice_items = InputCollector.get_items()

    def run(self) -> None:
        """
        Executes everything.
        """
        try:
            invoice = InvoiceManager(self.client_info.name, self.invoice_items)
            invoice.apply_discount(0.1)

            summary = invoice.generate_invoice_summary()
            print(summary)

            total_price = invoice.calculate_total()
            print(f"Charging customer '{self.client_info.name}' a total of: {total_price:.2f}")

            payment = PaymentHandler(total_price)
            payment.make_payment(total_price)

            write_invoice_report(
                self.client_info.name,
                self.invoice_items,
                invoice.discount,
                total_price
            )

            print("[INFO] Payment successful.")

        except Exception as error:
            print(f"[ERROR] {error}")


if __name__ == "__main__":
    app = BillingClientApp()
    app.run()
