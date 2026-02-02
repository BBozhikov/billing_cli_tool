Billing CLI Tool
Command-line interface for managing billing operations.

Supports:

Adding clients, discounts, and items
Generating bills
Printing invoice reports
Project Structure

.
├─ db/
│  └─ billing.db           # SQLite database (created automatically if missing)
├─ src/
│  └─ CLI/
│     ├─ __init__.py
│     ├─ CLI.py            # CLI entry point (contains main())
│     ├─ logic.py          # Business logic (DB operations, billing, etc.)
│     └─ validations_CLI.py# Argument validators for CLI
├─ pyproject.toml
└─ README.md
Requirements
Python 3.10+ (adjust if you support another version)
pip (Python package installer)
(Optional but recommended) venv for an isolated environment
Installation
Clone the repository


git clone <your-repo-url>
cd debugging_project
Create and activate a virtual environment (recommended)

On Windows:


python -m venv .venv
.venv\Scripts\activate
On Linux/macOS:


python -m venv .venv
source .venv/bin/activate
Install the package and dependencies

From the project root (where pyproject.toml is):


python -m pip install -e .
This will:

Install the required libraries (e.g. SQLAlchemy and others listed in pyproject.toml)
Install the billing-cli-tool package in editable mode
Create a billing command in your virtual environment
Usage
With the virtual environment active:


billing --help
You should see the available commands.

Add a client

billing add_client --name "Gosho" --type VIP
Add a discount

billing add_discount --name "VIP" --percentage 10
Add an item

billing add_item --name "Laptop" --price 1200
Generate a bill

billing bill --name "Gosho" --items "Laptop:2,Mouse:3"
Generate an invoice report

billing invoice_report --id 3
Database Location
The SQLite database is stored under the db directory in the project root:


db/billing.db
The code should build the path to this file relative to the project structure (for example, using pathlib and __file__), so you can run the billing command from any directory as long as the package is installed.

Example path handling (conceptual):


from pathlib import Path

CURRENT_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = CURRENT_DIR.parent.parent  # adjust to your structure
DB_PATH = PROJECT_ROOT / "db" / "billing.db"
Running Tests
From the project root (with the virtualenv active):


python -m unittest discover
This will run the unit tests (for example, CLI tests that mock out the logic layer).

Development Notes
The CLI module is src/CLI/CLI.py and exposes a main() function.

The console script entry point in pyproject.toml should look like:


[project.scripts]
billing = "CLI.CLI:main"
Business logic lives in src/CLI/logic.py.

Argument validation helpers live in src/CLI/validations_CLI.py.

External libraries (e.g. SQLAlchemy) are listed under dependencies in pyproject.toml. Standard library modules like argparse, csv, and sqlite3 are not listed there.

Cross-verify dependency versions and Python packaging practices with up-to-date documentation.