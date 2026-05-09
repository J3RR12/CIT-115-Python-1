# Author: Jerry L. Ramos Cintron
# Assignment: Paint Estimator
# REFLECTION
#A. I liked that I learned a few more things like, import math, math.ceil and about creating files
#B. What I struggled the most was on creating the file.
#C. A Function is a reusable code, design to perform a specific task.
#   I code it by giving it a name and specifying what input it needs, using ()
#   I use it by calling the function by whatever name I've given it and also providing specific data it requires to work
#D. Two Reasons why to code Functions:
#1. It keeps everything very organized. It makes the code easier to read and fix any errors.
#2. I don't have to repeat lines of coding. because I can use 1 function multiple times


import math

def getFloatInput(prompt):
    while True:
        try:
            value = float(input(prompt))
            if value > 0:
                return value
            print("Input must be a positive non-zero value.")
        except ValueError:
            print("Please enter a positive numeric value.")

def getSalesTax(state):
    if state == "CT" or state == "VT":
        fTaxRateJRC = 0.06
    elif state == "MA":
        fTaxRateJRC = 0.0625
    elif state == "ME":
        fTaxRateJRC = 0.055
    elif state == "RI":
        fTaxRateJRC = 0.07
    else:
        fTaxRateJRC = 0.0
    return fTaxRateJRC

def getGallonsOfPaint(fWallSpaceJRC, fFeetPerGallonJRC):
   return math.ceil(fWallSpaceJRC / fFeetPerGallonJRC)

def getLaborHours(iGallonsJRC, fLaborHoursPerGalJRC):
    return iGallonsJRC * fLaborHoursPerGalJRC

def getPaintCost(iGallonJRC, fPaintPricePerGalJRC):
    return iGallonJRC * fPaintPricePerGalJRC

def getLaborCost(fTotalLaborHoursJRC, fLaborChargePerHourJRC):
    return fTotalLaborHoursJRC * fLaborChargePerHourJRC

def getTaxAmount (fPaintCostJRC, fLaborCostJRC, fTaxRateJRC):
    return (fPaintCostJRC + fLaborCostJRC) * fTaxRateJRC

def getTotalCost(fPaintCostJRC, fLaborCost, fTaxRateJRC):
    subtotal = fPaintCostJRC + fLaborCost
    total = subtotal + (subtotal * fTaxRateJRC)
    return total

def main():

    fWallSpaceJRC = getFloatInput("Enter wall space in square feet: ")
    fPaintPriceJRC = getFloatInput("Enter paint price per gallon: ")
    fFeetPerGallonJRC = getFloatInput("Enter feet per gallon: ")
    fLaborHoursPerGalJRC = getFloatInput("How many labor hours per gallon: ")
    fLaborChargePerHourJRC = getFloatInput("Labor charge per hour: ")
    sStateJRC = input("State job is in: ").upper()
    sLastNameJRC = input("Customer Last Name: ")

    fTaxRateJRC = getSalesTax(sStateJRC)
    iGallonsJRC = getGallonsOfPaint(fWallSpaceJRC, fFeetPerGallonJRC)
    fLaborHoursTotalJRC = getLaborHours(iGallonsJRC, fLaborHoursPerGalJRC)
    fLaborCostJRC = getLaborCost(fLaborHoursTotalJRC, fLaborChargePerHourJRC)
    fPaintCostJRC = getPaintCost(iGallonsJRC, fPaintPriceJRC)
    fTaxJRC = getTaxAmount(fPaintCostJRC, fLaborCostJRC, fTaxRateJRC)
    fTotalCostJRC = getTotalCost(fPaintCostJRC, fLaborCostJRC, fTaxRateJRC)

    print(f"\n{'Customer Last Name:':20s} {sLastNameJRC:}")
    print(f"{'Gallons of paint:':20s} {iGallonsJRC:8}")
    print(f"{'Hours of labor:':20s} {fLaborHoursTotalJRC:10.1f}")
    print(f"{'Paint charges:':20s} ${fPaintCostJRC:10,.2f}")
    print(f"{'Labor charges:':20s} ${fLaborCostJRC:10,.2f}")
    print(f"{'Tax:':20s} ${fTaxJRC:10,.2f}")
    print(f"{'Total cost:':20s} ${fTotalCostJRC:10,.2f}")

    sFilenameJRC = f"{sLastNameJRC}_PaintJobOutput.txt"
    with open(sFilenameJRC, "w") as f:
        f.write(f"{'Gallons of paint:':20} {iGallonsJRC:8}\n")
        f.write(f"{'Hours of labor:':20} {fLaborHoursTotalJRC:10.1f}\n")
        f.write(f"{'Paint charges:':20} ${fPaintCostJRC:10,.2f}\n")
        f.write(f"{'Labor charges:':20} ${fLaborCostJRC:10,.2f}\n")
        f.write(f"{'Tax:':20} ${fTaxJRC:10,.2f}\n")
        f.write(f"{'Total cost:':20} ${fTotalCostJRC:10,.2f}\n")
    print(f"\nFile: {sFilenameJRC} was created.")

main()