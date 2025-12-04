# 📈 TradeSmart –  Trading Simulation Platform

**TradeSmart** is a procedural Python program that simulates a single-session trading environment.  
Users can deposit funds, withdraw funds, buy or sell a stock, track profit/loss, and a formal session report is generated at the end.

Designed as part of a programming assignment, this project demonstrates core computer science fundamentals including loops, conditionals, modular functions, and file handling while modeling basic financial trading concepts.

---

## 🚀 Features

### ✔ Deposit Funds
Safely add money to the account with validation.

### ✔ Withdraw Funds
Withdraw funds with overdraft protection to prevent negative balances.

### ✔ Buy Stock
- Supports **one active stock position at a time**
- Calculates **1% trading commission**
- Validates affordability and numerical input

### ✔ Sell Stock
- Supports **partial or full stock selling**
- Computes:
  - Proceeds  
  - Cost basis  
  - Realized profit or loss  
  - Remaining invested amount  

### ✔ Account Summary
Displays:
- Current balance  
- Total deposits / withdrawals  
- Stock holdings  
- Realized profit/loss  

### ✔ Save Session Report
Generates a detailed `.txt` file summarizing:
- User activity  
- Trading history  
- Profit or loss  
- Ending balances  

Each session creates a permanent record for tracking and review.

---

## 🧠 Concepts Demonstrated

| Programming Concept | Implementation |
|---------------------|----------------|
| **Functions** | Multiple modular functions handling each task |
| **Loops** | `while` loop for program flow; `for` loop in separator helper |
| **Input Validation** | Ensures correct numeric input and prevents invalid trades |
| **Conditionals** | Menu navigation, trading decisions, validation |
| **File Handling** | Append-mode text report generation |
| **Procedural Design** | No classes, lists, or advanced data structures (assignment requirement) |

---

## 📂 Repository Structure

```text
TradeSmart/
├── tradesmart.py
├── sample_session_report.txt
├── README.md
├── LICENSE
└── .gitignore
```


## 🖥 How to Run

Requires **Python 3.x**

```bash
python3 tradesmart.py
```

The program runs in a terminal window and guides the user through a complete session.
A file named:
tradesmart_session_reports.txt

will be automatically generated (or updated) with that session’s report.


📜 License

This project is open-source under the MIT License.
You are free to use, modify, and distribute this code for educational or personal use.
