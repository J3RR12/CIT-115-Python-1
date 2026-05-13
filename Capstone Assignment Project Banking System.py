# Author: Jerry L. Ramos Cintron
# Assignment: Final Project
# Reflection:
#A. I liked that I was able to use everything that I've learned and put it in this assignment.
#B. I struggled the most with putting the Statement together.
#C. Starting with the Planetary assignment as well as the Compound Interest, it helped me with the simple steps like constants, string, float, int.
# With the Temp assignment as well as the Grade Analyzer, it helped me with the if, elif and else.
# With the Compound Loops, it helped me with the while and for loops.
# With the Paint Estimator, it helped me with calling the def functions and the main().
# With the Real Estate, it helped me put almost everything that I learned so far into use. Also learning how to create a file.
# Although it was at times very hard, at the same time very interesting to learn something completely new.
# Looking forward to what's next.



INTEREST = 12
LAYOUT = "+" + "-"*32 + "+"

def PromptForInput(sMessageJRC):
    while True:
        try:
            fInputJRC = float(input(sMessageJRC))
            if fInputJRC > 0:
                return fInputJRC
            else:
                print("Enter a number that is greater than 0")
        except ValueError:
            print("Enter a number that is greater than 0")

def DepositJRC(fBalanceJRC, lHistoryJRC):
    fDepositAmountJRC = PromptForInput("Enter Deposit Amount: ")
    fBalanceJRC += fDepositAmountJRC
    sRecordJRC = f"Deposit: $ {fDepositAmountJRC:,.2f}"
    lHistoryJRC.append(sRecordJRC)
    print(f"Deposit Successful! New Balance: $ {fBalanceJRC:,.2f}")
    return fBalanceJRC

def WithdrawJRC(fBalanceJRC, lHistoryJRC):
    fWithdrawAmountJRC = PromptForInput("Enter Withdraw Amount: ")
    if fWithdrawAmountJRC > fBalanceJRC:
        print("Insufficient funds.")
    else:
        fBalanceJRC -= fWithdrawAmountJRC
        sRecordJRC = f"Withdrawal: $ {fWithdrawAmountJRC:,.2f}"
        lHistoryJRC.append(sRecordJRC)
        print(f"Withdrawal Successful! New Balance: $ {fBalanceJRC:,.2f}")
    return fBalanceJRC

def HistoryJRC(lHistoryJRC):
    print("Transaction History: ")
    print(LAYOUT)
    for item in lHistoryJRC:
        if '$' in item:
            name, amount = item.split('$')
            amount = float(amount)
            print(f"| {name:<14} $ {amount:>11,.2f}   |")
    print(LAYOUT)


def InterestApplied(fBalanceJRC, lHistoryJRC):
    if fBalanceJRC <= 0:
        print("Balance is 0 and no interest will be calculated")
        return fBalanceJRC
    fRateJRC = PromptForInput("Enter Interest Rate: ")/100
    fInterestJRC = fBalanceJRC * (fRateJRC / INTEREST)
    fBalanceJRC += fInterestJRC
    sRecordJRC = f"Interest: $ {fInterestJRC:,.2f}"
    lHistoryJRC.append(sRecordJRC)
    print(f"Interest Applied: $ {fInterestJRC:,.2f}! New Balance: $ {fBalanceJRC:,.2f}")
    return fBalanceJRC


def StatementJRC(fBalanceJRC, lHistoryJRC):

    if len(lHistoryJRC) == 0:
        print("\nJerry's Python Mini Banking System")
        print(f"Number of Transactions: 0")
        print(f"Ending Balance: {fBalanceJRC:>10,.2f}")
        return

    fDepositTotalJRC = 0
    fWithdrawTotalJRC = 0
    fInterestTotalJRC = 0

    for item in lHistoryJRC:
        if '$' in item:
            try:
                name, amount = item.split('$')
                amount = float(amount)

                if "Deposit" in name:
                    fDepositTotalJRC += amount
                elif "Withdraw" in name:
                    fWithdrawTotalJRC += amount
                elif "Interest" in name:
                    fInterestTotalJRC += amount
            except ValueError:
                continue
    sReportJRC =("Thank you for using the banking system and Statement Generated.Goodbye! \n" +
                "\nJerry's Python Mini Banking System\n") + \
                "Transaction History: \n" + \
                "{}\n".format(LAYOUT) + \
                "| {:<14}${:>11,.2f}     |\n".format('Deposited:', fDepositTotalJRC) + \
                "| {:<14}${:>11,.2f}     |\n".format('Withdrew', fWithdrawTotalJRC) + \
                "| {:<14}${:>11,.2f}     |\n".format('Interest:', fInterestTotalJRC) + \
                "{}\n".format(LAYOUT) + \
                "Number of Transactions: {}.\n".format(len(lHistoryJRC)) + \
                "Ending Balance:  {:>11,.2f}\n".format(fBalanceJRC)

    jrcBankStatement = "jrcBankStatement.txt"
    with open(jrcBankStatement, "w") as f:
        f.write(sReportJRC)

    print("", sReportJRC)
    print(f"\nFile: {jrcBankStatement} was created")

def main():
    fBalanceJRC = 0
    lHistoryJRC = []


    print("\nWelcome to Jerry's Python Mini Banking System")

    sOptionJRC = 0
    while sOptionJRC != 6:
        print("\n1. Deposit Money")
        print("2. Withdraw Money")
        print("3. Check Balance")
        print("4. View Transaction History")
        print("5. Calculate and Apply Interest")
        print("6. Exit\n")
        try:
            iOptionJRC = int(input("Choose an option (1-6): "))
            if iOptionJRC == 1:
                fBalanceJRC = DepositJRC(fBalanceJRC, lHistoryJRC)
            elif iOptionJRC == 2:
                fBalanceJRC = WithdrawJRC(fBalanceJRC, lHistoryJRC)
            elif iOptionJRC == 3:
                print(f"Your current balance is: $ {fBalanceJRC:,.2f}")
            elif iOptionJRC == 4:
                HistoryJRC(lHistoryJRC)
            elif iOptionJRC == 5:
                InterestApplied(fBalanceJRC, lHistoryJRC)
            elif iOptionJRC == 6:
                StatementJRC(fBalanceJRC, lHistoryJRC)
                break
            else:
                print("Please choose an option (1-6): ")
        except ValueError:
            print("Please choose an option (1-6): ")

main()

