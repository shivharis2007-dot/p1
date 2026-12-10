# Expense Tracker

A simple command-line expense tracker written in Python. It loads transactions from a CSV file, lets you add, view, summarize and delete them, and exports the updated data back to CSV.

## Features

- **Add a transaction** with an id, name, amount and category
- **View all transactions**
- **View a summary** showing the total amount spent
- **Delete a transaction** by its id
- **Export transactions to CSV** (`data.csv`)
- **Load saved data on startup** from `data.csv` using pandas

## Requirements

- Python 3.8 or higher
- pandas

Install the dependency:

```bash
pip install pandas
```

## Getting Started

1. Clone the repository:

   ```bash
   git clone https://github.com/YOUR-USERNAME/YOUR-REPO-NAME.git
   cd YOUR-REPO-NAME
   ```

2. Make sure `data.csv` is in the same folder as the Python file (it is included in this repository).

3. Run the program:

   ```bash
   python expense_tracker.py
   ```

   Replace `expense_tracker.py` with the name of your Python file.

## Usage

When the program starts, it shows this menu:

```
Expense tracker
1.add transaction
2.view all the transactions
3.view summary of the transactions
4.delete transaction
5. export transactions to csv
6.exit
```

Type the number of the option you want and press Enter.

| Option | Action |
|--------|--------|
| 1 | Add a new transaction (asks for id, name, amount and category) |
| 2 | Display all transactions |
| 3 | Show the total amount spent |
| 4 | Delete a transaction by entering its id |
| 5 | Save all transactions to `data.csv` and print the saved file path |
| 6 | Exit the program |

> **Important:** Changes are kept in memory while the program runs. Choose option **5** before exiting to save them, otherwise they will be lost.

## Data Format

Transactions are stored in `data.csv` with these columns:

| Column | Description | Example |
|--------|-------------|---------|
| `id` | Unique number for the transaction | `1` |
| `name` | What the expense was for | `Breakfast` |
| `amount` | Amount spent (whole number) | `50` |
| `category` | Type of expense | `Food` |

Sample rows:

```csv
id,name,amount,category
1,Breakfast,50,Food
2,Bus Ticket,30,Transport
3,College Notebook,80,Education
```

## Project Structure

```
.
├── expense_tracker.py   # Main program
├── data.csv             # Saved transactions
└── README.md            # Project documentation
```

## How It Works

- On startup, `pandas.read_csv("data.csv").to_dict(orient="records")` loads the file into a list of dictionaries.
- Each transaction is a dictionary such as `{"id": 1, "name": "Breakfast", "amount": 50, "category": "Food"}`.
- Export uses `csv.DictWriter` to write the list back to `data.csv`.

## Known Limitations

- `data.csv` must exist before the program starts, otherwise a `FileNotFoundError` occurs.
- The id is entered manually, so duplicate ids are possible.
- Entering text where a number is expected (for example, in the amount field) causes an error.
- The summary shows only the overall total, not a per-category breakdown.

## Future Improvements

- Generate transaction ids automatically
- Validate user input
- Show spending per category in the summary
- Add dates to transactions
- Create `data.csv` automatically if it is missing

## License

This project is open source and free to use for learning purposes.
