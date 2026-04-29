import argparse
import sys
from expenses import Expense, Expense_Manager 
from utils import validate_input, parse_input

VALID_COMMANDS = ["add", "update", "delete", "list", "summary"]

# Parse user input 
parser = argparse.ArgumentParser(
    description='A CLI app to manage your expenses',
)
parser.add_argument("command", help="The name of the command you want to execute.", choices=VALID_COMMANDS)
parser.add_argument("--description", help="Expense description.")
parser.add_argument("--amount", help="Expense amount.", type=int)
parser.add_argument("--id", help="The ID of the item to update/delete.", type=int)
parser.add_argument("--month", help="The month for which to provide the summary (1-12).", type=int, choices=range(1, 13))

args = parser.parse_args()

# "add" requires amount and description 
if args.command == "add":
    if not args.description or args.amount is None:
        parser.error("The 'add' command requires --description and --amount.")
    if args.amount is not None and args.amount <= 0:
        parser.error("Amount must be positive.")

# "update" requires ID, and amount or description 
elif args.command == "update":
    if args.id is None:
        parser.error("The 'update' command requires --id.")
    if args.id <= 0:
        parser.error("The --id must be a positive integer.")
    if args.description is None and args.amount is None:
        parser.error("The 'update' command requires at least --description or --amount.")
    if args.amount is not None and args.amount <= 0:
        parser.error("Amount must be positive.")

# "delete" requires ID 
elif args.command == "delete":
    if args.id is None:
        parser.error("The 'delete' command requires --id.")
    if args.id <= 0:
        parser.error("The --id must be a positive integer.")



