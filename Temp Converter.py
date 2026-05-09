# Author: Jerry L. Ramos Cintron
# Assignment: Temp Converter
# REFLECTION
#A. I liked that I learned new techniques of coding
#B. I struggled with putting everything in order so that the code works properly
#C. When using "if/else" Python looks at "if" and sees if it's true or false.
# If the "if" is true then it runs that "if" and then it ends the code.
# If it's false then it goes to the "else" and then ends code.
# When using if/elif/else it works similar to if/else.
# The only difference is that it doesn't go directly to "else" if the "if" is false.
# It goes to "elif" and sees if that is true or false.
# I used both, if/elif/else for the main code and if/else to help out.
#D. Three things I learned with this assignment:
# -How to use if/elif/else and if/else
# -A new way to let the code know that's ok if upper or lower case is enter, .upper()
# -That it's ok to use an "if" after another "if" to help out with the code

print("Jerry's Temp Converter:")
fTempJRC = float(input("Enter a temperature:"))
sTempEnteredJRC = input("Is the temp F for Fahrenheit or C for Celsius?").upper()
if sTempEnteredJRC == "F":
    if fTempJRC > 212:
        print("Temp can not be > 212")
    else:
        CelsiusJRC = (5.0/9)*(fTempJRC-32)
        print(f"The Celsius equivalent is: {CelsiusJRC:.1f}")
elif sTempEnteredJRC == "C":
    if fTempJRC > 100:
        print("Temp can not be > 100")
    else:
        FahrenheitJRC = ((9.0/5.0)*fTempJRC+32)
        print(f"The Fahrenheit equivalent is: {FahrenheitJRC:.1f}")
else:
    print("You must enter a F or C")