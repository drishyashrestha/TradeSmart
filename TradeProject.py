"""
Company: TradeSmart - Trading Platform

Why:
TradeSmart is an investment platform and this was chosen as my interest strongly lies in finance with my background with a 
diploma in Investment banking and Trading and my long-term goal is to work as a quantitative developer building algorithms 
for a fintech or high frequency trading companies(HFTs) like Citadel, Jane Street, Hudson River Trading etc.

Thought Process and Purpose:
This program simulates a single client trading session at TradeSmart. During each session, clients can deposit funds, 
withdraw money, purchase stocks with automatic commission calculation (1%), sell stocks with profit/loss analysis,
and view real-time account summaries. The system tracks one complete session from start to finish and generates a 
permanent report saved to a text file for company records and compliance purposes. This portrays a practical use
of a procedural programming language with basic input validation, file handling and basic finance fundamentals.

Disclaimer
Each program execution represents one independent trading session, and all transaction data is saved to a log file
upon exit. A production system would use a database to maintain persistent user accounts and portfolios across multiple
sessions.

Author: Drishya Shrestha

"""


# Helper function for horizontal seperator -> used multiple times
def print_separator(to_file=False):
    line = "-" * 70 + "\n"
    if to_file:
        return line
    else:
        print(line, end="")


# Function 1: Display main menu and get user choice
def display_menu():
    """
    Displays the main menu options for the TradeSmart platform.
    Shows all available operations the client can perform during their session. 
    """
    print_separator()
    print(" " * 25 + "MAIN MENU")
    print_separator()
    print("1. Deposit Funds")
    print("2. Withdraw Funds")
    print("3. Buy Stock")
    print("4. Sell Stock")
    print("5. View Account Summary")
    print("6. Exit and Save Report")
    choice = input("Enter your choice (1-6): ")
    return choice



# Function 2: Deposit money for trading
def process_deposit(current_balance):
    """
    Handles deposit transactions with input validation.
    Adds the deposit amount to the current balance and returns
    both the new balance(float) and the deposit amount(float) for tracking.
    """
    print("\n--- DEPOSIT FUNDS ---")
    
    while True:
        try:
            deposit = float(input("Enter deposit amount: $"))
            
            # Validate deposit amount
            if deposit <= 0:
                print("Error: Deposit amount must be greater than zero.")
                continue
            
            # Calculate new balance
            new_balance = current_balance + deposit
            
            print("\nDeposit successful!")
            print("Amount deposited: $" + format(deposit, ',.2f'))
            print("New balance: $" + format(new_balance, ',.2f'))
            
            return new_balance, deposit
            
        except ValueError:
            print("Error: Please enter a valid number.")


# Function 3: Process withdrawal transaction
def process_withdrawal(current_balance):
    """
    Handles withdrawal transactions with validation for sufficient funds.
    Subtracts withdrawal amount from balance only if funds are available.
    """
    print("\n--- WITHDRAW FUNDS ---")
    print("Current balance: $" + format(current_balance, ',.2f'))
    
    while True:
        try:
            withdrawal = float(input("Enter withdrawal amount: $"))
            
            # Validate withdrawal amount
            if withdrawal <= 0:
                print("Error: Withdrawal amount must be greater than zero.")
                continue
            
            # Check for sufficient funds
            if withdrawal > current_balance:
                print("Error: Insufficient funds!")
                print("Your current balance is: $" + format(current_balance, ',.2f'))
                continue
            
            # Calculate new balance
            new_balance = current_balance - withdrawal
            
            print("\nWithdrawal successful!")
            print("Amount withdrawn: $" + format(withdrawal, ',.2f'))
            print("New balance: $" + format(new_balance, ',.2f'))
            
            return new_balance, withdrawal
            
        except ValueError:
            print("Error: Please enter a valid number.")


# Function 4: Process stock purchase with commission
def buy_stock(current_balance, current_shares, current_ticker, purchase_price, total_invested):
    """
    Handles stock purchase transactions including commission calculation.
    Validates that client has sufficient funds for purchase plus 1% commission.
    """
    print("\n--- BUY STOCK ---")
    print("Current balance: $" + format(current_balance, ',.2f'))
    
    # Check if client already holds a stock
    if current_shares > 0:
        print("Note: You currently hold " + str(current_shares) + " shares of " + current_ticker)
        print("This system supports one stock position at a time.")
        print("Please sell your existing position before buying a new stock (use menu option 4).")
        return current_balance, current_shares, current_ticker, purchase_price, total_invested
    
    # Get stock information
    ticker = input("\nEnter stock ticker symbol (e.g., AAPL, TSLA): ").upper()
    
    while True:
        try:
            shares = int(input("Enter number of shares to buy: "))
            
            if shares <= 0:
                print("Error: Number of shares must be greater than zero.")
                continue
            
            price_per_share = float(input("Enter current price per share: $"))
            
            if price_per_share <= 0:
                print("Error: Price per share must be greater than zero.")
                continue
            
            # Calculate costs
            stock_cost = shares * price_per_share
            commission = stock_cost * 0.01  # 1% commission
            total_cost = stock_cost + commission
            
            # Check if client has sufficient funds
            if total_cost > current_balance:
                print("\nYou have Insufficient funds for this transaction!")
                print("Stock cost: $" + format(stock_cost, ',.2f'))
                print("Commission (1%): $" + format(commission, ',.2f'))
                print("Total required: $" + format(total_cost, ',.2f'))
                print("Your balance: $" + format(current_balance, ',.2f'))
                print("Short by: $" + format(total_cost - current_balance, ',.2f'))
                return current_balance, current_shares, current_ticker, purchase_price, total_invested
            # Process purchase
            new_balance = current_balance - total_cost
            
            print("\n--- PURCHASE SUMMARY ---")
            print("Stock: " + ticker)
            print("Shares: " + str(shares))
            print("Price per share: $" + format(price_per_share, ',.2f'))
            print("Stock cost: $" + format(stock_cost, ',.2f'))
            print("Commission (1%): $" + format(commission, ',.2f'))
            print("Total cost: $" + format(total_cost, ',.2f'))
            print("New balance: $" + format(new_balance, ',.2f'))
            print("\nPurchase successful!")
            
            return new_balance, shares, ticker, price_per_share, total_cost
            
        except ValueError:
            print("Error: Please enter valid numbers.")


# Function 5: Process stock sale with profit/loss calculation
def sell_stock(current_balance, shares_held, ticker, purchase_price, total_invested):
    """
    Handles stock sale transactions and calculates profit or loss.
    Allows partial selling - user can sell some or all shares.
    """
    print("\n--- SELL STOCK ---")
    
    # Check if client holds any stock
    if shares_held == 0:
        print("You do not currently hold any stock to sell.")
        return current_balance, 0, 0.0, 0.0
    
    print("Current position: " + str(shares_held) + " shares of " + ticker)
    print("Purchase price: $" + format(purchase_price, ',.2f') + " per share")
    print("Total invested: $" + format(total_invested, ',.2f'))
    
    # Get number of shares to sell
    while True:
        try:
            shares_to_sell = int(input("\nHow many shares do you want to sell? "))
            
            if shares_to_sell <= 0:
                print("Error: Number of shares must be greater than zero.")
                continue
            
            if shares_to_sell > shares_held:
                print("Error: You only have " + str(shares_held) + " shares.")
                continue
            
            break
            
        except ValueError:
            print("Error: Please enter a valid whole number.")
    
    # Get selling price
    while True:
        try:
            sell_price = float(input("Enter current selling price per share: $"))
            
            if sell_price <= 0:
                print("Error: Selling price must be greater than zero.")
                continue
            
            # Calculate sale proceeds
            sale_proceeds = shares_to_sell * sell_price
            
            # Calculate cost basis for shares being sold
            cost_per_share = total_invested / shares_held
            cost_of_shares_sold = shares_to_sell * cost_per_share
            
            # Calculate profit/loss on this sale
            profit_loss = sale_proceeds - cost_of_shares_sold
            
            # Calculate remaining position
            remaining_shares = shares_held - shares_to_sell
            remaining_invested = total_invested - cost_of_shares_sold
            
            # Update balance
            new_balance = current_balance + sale_proceeds
            
            print("\n--- SALE SUMMARY ---")
            print("Stock sold: " + ticker)
            print("Shares sold: " + str(shares_to_sell))
            print("Selling price: $" + format(sell_price, ',.2f') + " per share")
            print("Sale proceeds: $" + format(sale_proceeds, ',.2f'))
            print("Cost basis: $" + format(cost_of_shares_sold, ',.2f'))
            
            # Display profit or loss
            if profit_loss > 0:
                print("PROFIT: $" + format(profit_loss, ',.2f') )
            elif profit_loss < 0:
                print("LOSS: $" + format(abs(profit_loss), ',.2f') )
            else:
                print("Break even: $0.00")
            
            print("\nNew balance: $" + format(new_balance, ',.2f'))
            
            # Show remaining position
            if remaining_shares > 0:
                print("Remaining: " + str(remaining_shares) + " shares of " + ticker)
            else:
                print("Position fully closed.")
            
            print("\nSale successful!")
            
            return new_balance, remaining_shares, remaining_invested, profit_loss
            
        except ValueError:
            print("Error: Please enter a valid number.")



# Function 6: Display account summary
def display_summary(name, balance, shares, ticker, purchase_price, total_invested, 
                   total_deposits, total_withdrawals):
    """
    Displays a formatted summary of the client's current account status.
    Shows balance, stock holdings, and transaction totals in a professional format.
    """
    print("\n\n")
    print(" " * 25 + "ACCOUNT SUMMARY")
    print("\nClient Name: " + name)
    print("Account Balance: $" + format(balance, ',.2f'))
    print("\n--- TRANSACTION ACTIVITY ---")
    print("Total Deposits: $" + format(total_deposits, ',.2f'))
    print("Total Withdrawals: $" + format(total_withdrawals, ',.2f'))
    
    print("\n--- STOCK HOLDINGS ---")
    if shares > 0:
        print("Stock Symbol: " + ticker)
        print("Shares Held: " + str(shares))
        print("Purchase Price: $" + format(purchase_price, ',.2f') + " per share")
        print("Total Invested: $" + format(total_invested, ',.2f'))
        current_value = shares * purchase_price
        print("Current Value: $" + format(current_value, ',.2f'))
    else:
        print("No stock positions currently held")


# Function 7: Save session report to file
def save_session_report(name, starting_balance, ending_balance, total_deposits, 
                       total_withdrawals, shares, ticker, purchase_price, 
                       total_invested, profit_loss, transaction_count):
    """
    Writes a complete session report to a text file in append mode.
    Creates a permanent record of all activities during the session.
    File can accumulate reports from multiple sessions over time.
    """
    try:
        # Open file in append mode to keep all session records
        report_file = open("tradesmart_session_reports1.txt", "a")
        
        # Write session header
        report_file.write(print_separator(to_file=True))
        report_file.write("TRADESMART INVESTMENT PLATFORM - SESSION REPORT\n")
        report_file.write(print_separator(to_file=True))
        report_file.write("Client Name: " + name + "\n")
        report_file.write("Total Transactions: " + str(transaction_count) + "\n\n")
        
        # Write account information
        report_file.write("--- ACCOUNT INFORMATION ---\n")
        report_file.write("Starting Balance: $" + format(starting_balance, ',.2f') + "\n")
        report_file.write("Ending Balance: $" + format(ending_balance, ',.2f') + "\n")
        report_file.write("Net Change: $" + format(ending_balance - starting_balance, ',.2f') + "\n\n")
        
        # Write transaction summary
        report_file.write("--- TRANSACTION SUMMARY ---\n")
        report_file.write("Total Deposits: $" + format(total_deposits, ',.2f') + "\n")
        report_file.write("Total Withdrawals: $" + format(total_withdrawals, ',.2f') + "\n\n")
        
        # Write Trading Activity
        report_file.write("--- TRADING ACTIVITY ---\n")

        # Case 0 : No transaction at all
        if transaction_count == 0:
            report_file.write("No Activity this session\n")

        # Case 1 : Open Position (still holding shares)
        elif shares > 0:
            report_file.write("Open Stock Position:\n")
            report_file.write("Stock: " + ticker + "\n")
            report_file.write("Shares Held: " + str(shares) + "\n")
            report_file.write("Purchase Price: $" + format(purchase_price, ',.2f') + " per share\n")
            report_file.write("Total Invested: $" + format(total_invested, ',.2f') + "\n")

            # Realized P/L only occurs after partial sells
            if profit_loss>0:
                report_file.write("Profit Realized: $" + format(profit_loss, ',.2f') + "\n")
            elif profit_loss < 0:
                report_file.write("Loss Realized: $" + format(abs(profit_loss), ',.2f') + "\n")
            else:
                report_file.write("No realized profit or loss yet!\n")

        # Case 2: Fully closed position this session
        elif shares == 0 and ticker != "":
            report_file.write("All stock positions closed this session.\n")
            report_file.write("Traded Stock: " + ticker + "\n")

            if profit_loss > 0:
                report_file.write("Total Realized Profit: $" + format(profit_loss, ',.2f') + "\n")
            elif profit_loss < 0:
                report_file.write("Total Realized Loss: $" + format(abs(profit_loss), ',.2f') + "\n")
            else:
                report_file.write("Position closed with no net profit or loss.\n")

        # Case 3: No trading, only deposits/withdrawals
        else:
            report_file.write("No stock trading activity this session.\n")            
        # Close the file
        report_file.close()
        
        print("\nSession report successfully saved to 'tradesmart_session_reports.txt'")
        
    except IOError:
        print("\nError: Unable to save session report to file.")



def main():
    # Display welcome message and get client name
    print_separator()
    print(" "*30 +"TRADESMART")
    print(" "*10 + "Welcome to TradeSmart: Your Trading Platform")
    print_separator()
    print("\nYour Trusted Partner for investment management.\n")
    
    client_name = input("Please enter your name: ")
    print("\nHello, " + client_name + "! Let's get started with your session. Your Starting balance: $0.00")
    print("Please make a deposit to begin trading.")
    
    # Initialize account with zero balance
    account_balance = 0.0
    starting_balance = 0.0
    
    # Initialize tracking variables for the session
    stock_shares = 0
    stock_ticker = ""
    stock_purchase_price = 0.0
    stock_total_invested = 0.0
    total_deposits = 0.0
    total_withdrawals = 0.0
    profit_loss_realized = 0.0
    transaction_count = 0
    
    # Main program loop
    continue_session = True
    
    while continue_session:
        user_choice = display_menu()
        
        # Process user choice using conditional statements
        if user_choice == "1":
            # Deposit funds
            account_balance, deposit_amount = process_deposit(account_balance)
            total_deposits = total_deposits + deposit_amount
            transaction_count = transaction_count + 1
            
        elif user_choice == "2":
            # Withdraw funds
            account_balance, withdrawal_amount = process_withdrawal(account_balance)
            total_withdrawals = total_withdrawals + withdrawal_amount
            transaction_count = transaction_count + 1
            
        elif user_choice == "3":
            # Buy stock
            account_balance, stock_shares, stock_ticker, stock_purchase_price, stock_total_invested = buy_stock(
                account_balance, stock_shares, stock_ticker, stock_purchase_price, stock_total_invested
            )
            if stock_shares > 0:
                transaction_count = transaction_count + 1
            
        elif user_choice == "4":
            # Sell stock
            if stock_shares > 0:
                account_balance, stock_shares, stock_total_invested, profit_loss = sell_stock(  
                    account_balance, stock_shares, stock_ticker, 
                    stock_purchase_price, stock_total_invested
                )
                # Accumulate total profit/loss
                profit_loss_realized = profit_loss_realized + profit_loss  
                transaction_count = transaction_count + 1
            else:
                print("\nYou do not currently hold any stock to sell.")
        
        elif user_choice == "5":
            # View account summary
            display_summary(client_name, account_balance, stock_shares, stock_ticker,
                          stock_purchase_price, stock_total_invested, 
                          total_deposits, total_withdrawals)
            
        elif user_choice == "6":
            # Exit and save report
            print("\n")
            print_separator()
            print("Preparing to exit and save your session report...")
            print_separator() 
            
            # Display final summary
            display_summary(client_name, account_balance, stock_shares, stock_ticker,
                          stock_purchase_price, stock_total_invested,
                          total_deposits, total_withdrawals)
            
            # Save session report to file
            save_session_report(client_name, starting_balance, account_balance,
                              total_deposits, total_withdrawals, stock_shares,
                              stock_ticker, stock_purchase_price, stock_total_invested,
                              profit_loss_realized, transaction_count)
            
            # Exit message
            print("\n")
            print_separator()
            print("Thank you for using TradeSmart Investment Platform, " + client_name + "!")
            print("Your session report has been saved for your records.")
            print("We look forward to serving you again!")
            print_separator() 
            print("\n\n")
            
            # Exit the loop
            continue_session = False
            
        else:
            # Invalid choice
            print("\nError: Invalid choice. Please enter a number between 1 and 6.")
    
main()

