import argparse
from billing_refactor_me.CLI import logic

parser = argparse.ArgumentParser(description="Billing thing.")

FUNCTION_MAP = {'add_discount' : logic.add_discount,
                'add_client' : logic.add_client,
                'bill' : logic.bill,
                'invoice_report' : logic.invoice_report
                }

parser.add_argument('command', choices=FUNCTION_MAP.keys())

args = parser.parse_args()

func = FUNCTION_MAP[args.command]
func()
