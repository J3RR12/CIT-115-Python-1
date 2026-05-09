# Author: Jerry L. Ramos Cintron
# Assignment: Real Estate with Lists
#REFLECTION
#A. I liked that I can use this code with my recently buying and selling property business.
#B. I struggled the most with putting the getMedian together, working properly.
#C. A List contains multiple values in an ordered sequence. It works by calling the values stored using () or [] using 0 based index.
#D. I can use a List on the Grade Analyzer to store all the grades in order.
#-  By doing that I can then I can print out my grades from lowest to highest.


def getFloatInput(prompt):
    while True:
        try:
            fValueJRC = float(input(prompt))
            if fValueJRC <= 0:
                continue
            return fValueJRC
        except ValueError:
            (print("Input a number that is greater than 0.\n"))

def getMedian(fSalesListJRC):
    iMedJRC = len(fSalesListJRC)
    fSalesListJRC.sort()
    if iMedJRC % 2 != 0:
        return  float(fSalesListJRC[iMedJRC // 2])
    else:
        mid1 = fSalesListJRC[iMedJRC // 2 - 1]
        mid2 = fSalesListJRC[iMedJRC // 2]
        return (mid1 + mid2) / 2

def main():

    fSalesListJRC = []
    while True:
        fSalesPriceJRC = getFloatInput("Enter property sales value: ")
        fSalesListJRC.append(fSalesPriceJRC)
        choice = ""
        while choice not in ['Y', 'N']:
            choice = input("Enter another value Y or N: ").upper()
        if choice == 'N':
            break
        if not fSalesListJRC:
            return

    fSalesListJRC.sort()
    fTotalJRC = sum(fSalesListJRC)
    fAverageJRC = fTotalJRC / len(fSalesListJRC)
    fMaximumJRC = max(fSalesListJRC)
    fMinimumJRC = min(fSalesListJRC)
    fMedianJRC = getMedian(fSalesListJRC)
    fCommissionJRC = fTotalJRC * 0.03

    iIndexJRC = 0
    while iIndexJRC < len(fSalesListJRC):
        print(f"Property {iIndexJRC + 1:<6} ${fSalesListJRC[iIndexJRC]:12,.2f}")
        iIndexJRC += 1

    print(f"\n{'Minimum:':15s} ${fMinimumJRC:12,.2f}")
    print(f"{'Maximum:':15s} ${fMaximumJRC:12,.2f}")
    print(f"{'Total:':15s} ${fTotalJRC:12,.2f}")
    print(f"{'Average:':15s} ${fAverageJRC:12,.2f}")
    print(f"{'Median:':15s} ${fMedianJRC:12,.2f}")
    print(f"{'Commission:':15s} ${fCommissionJRC:12,.2f}")

main()