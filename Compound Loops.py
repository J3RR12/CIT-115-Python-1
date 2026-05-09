# Author: Jerry L. Ramos Cintron
# Assignment: Compound Loops
# REFLECTION
#A. I liked how difficult it can get but once finished its very satisfying
#B. What I struggled the most was with getting the goal amount correctly.
#C. Common & Difference
# - They both repeat a set of codes until they meet the instructions given.
# - For Loops runs a fixed amount of times using the Range Function. While Loops runs indefinite until the statement becomes False
#D. I used both Loops. While Loop for the input, that way if the code receives a True input, it will continue to run properly.
# But if the input is False, it will ask for the input again until it becomes True.
# For Loop for the Account Balance, that way depending on the months entered in the input,
# the code will run until the number of months is met.
# While Loop for the Goal Amount, since I don't know how many months it will take to reach the Goal Amount.
#D. Three things that I learned on this assignment:
# - How to use the While and For Loops
# - How to use the allow_zero in the code
# - How even 1 space extra or less will make a big difference in the code


def get_value(prompt,allow_zero=False):
    while True:
        try:
            value = float(input(prompt))
            if value < 0:
                print("Input must be a positive numeric value.")
                continue
            if not allow_zero and value == 0:
                print("Input must be a positive numeric value.")
                continue
            return value
        except ValueError:
            print("Input must be a positive numeric value.")

def main():
    fDepositJRC = get_value("What is the Original Deposit? (positive value): ")
    fInterestJRC = get_value("What is the Interest Rate? (positive value): ")/100
    iMonthsJRC = int(get_value("What is the Number of Months? (positive value): "))
    fGoalJRC = get_value("What is the Goal Amount? (can enter 0 but not negative): ",allow_zero=True)

    fNewBalanceJRC = fDepositJRC
    fMonthlyRateJRC = fInterestJRC/iMonthsJRC

    for month in range(1, iMonthsJRC + 1):
        fNewInterestJRC = fNewBalanceJRC * fMonthlyRateJRC
        fNewBalanceJRC += fNewInterestJRC
        print(f"Month: {month} Account Balance is: ${fNewBalanceJRC:,.2f}")

    fNewBalanceJRC = fDepositJRC
    month = 0
    if fGoalJRC > fDepositJRC:
        while fNewBalanceJRC < fGoalJRC:
            month += 1
            fNewInterestJRC = fNewBalanceJRC * fMonthlyRateJRC
            fNewBalanceJRC += fNewInterestJRC
        print(f"It will take: {month} months to reach the goal of ${fGoalJRC:,.2f}")

main()
