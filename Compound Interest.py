# Author: Jerry L. Ramos Cintron
# Assignment: Compound Interest
# REFLECTION
#A. I liked how I was able to integrate math into coding.
#B. What I struggled the most was coding the math correctly.
#C. I had to use the () on the formula to calculate FV because of PEMDAS.
#By using the () is letting PyCharm know to calculate inside the () first and then move to the rest.
#D. Three things that I learned on this assignment:
#-When working with calculations, I need to follow PEMDAS or my calculation will be off.
#-It makes a big difference in the calculation if you miss a set of ().
#-I learned how to use the formula shown for this assignment.

#1 Named Constants
INTEREST_RATE = 100

#2 Prompt and Convert
fPVJRC = float(input("Enter your starting principal:"))
fRJRC = float(input("Enter your annual interest rate:"))/ INTEREST_RATE
fMJRC = float(input("How many times per year is the interest compounded?"))
fTJRC = float(input("For how many years will the account earn interest?"))

fFVJRC = (fPVJRC*(1+fRJRC/fMJRC)**(fMJRC*fTJRC))

#3 Output
print(f"At the end of {fTJRC} years you will have ${fFVJRC:,.2f}")