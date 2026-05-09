# Author: Jerry L. Ramos Cintron
# Assignment: Temp Converter
# REFLECTION
#A. I liked that I can actually use this code for later classes.
#B. I struggled the most with figuring how to drop the lowest grade.
#C. At first, I wasn't understanding how to drop the lowest grade.
# Then I started looking at the lecture videos and that's when I got the idea.
# I made the score1 be the lowest and then started going from there.
# I did three "if" asking if the next score was less than.
# If the score was less than the previous score it would change the lowest grade to that one
#D.Three things I learned with this assignment:
#- How to find the lowest grade
#- How to use the "exit ()" when an incorrect data is entered
#- How I can't skip any step cause if not the code won't work properly.

sNameJRC = input("What is your name? ")
iScore1JRC = int(input("What is your test score 1? "))
iScore2JRC = int(input("What is your test score 2? "))
iScore3JRC = int(input("What is your test score 3? "))
iScore4JRC = int(input("What is your test score 4? "))
if iScore1JRC < 0 or iScore2JRC < 0 or iScore3JRC < 0 or iScore4JRC < 0:
    print("Test scores must be greater than 0")
    exit()
sDropJRC = input("Do you wish to drop the Lowest Grade, Y or N? ").upper()
if sDropJRC != "Y" and sDropJRC != "N":
    print("Enter Y or N to Drop the Lowest Grade.")
    exit()
fTotalJRC = float(iScore1JRC + iScore2JRC + iScore3JRC + iScore4JRC)
fAverageJRC = fTotalJRC / 4
if sDropJRC == "Y":
    iLowestJRC = iScore1JRC
    if iScore2JRC < iLowestJRC:
        iLowestJRC = iScore2JRC
    if iScore3JRC < iLowestJRC:
        iLowestJRC = iScore3JRC
    if iScore4JRC < iLowestJRC:
        iLowestJRC = iScore4JRC
    fTotalJRC -= iLowestJRC
    fAverageJRC = fTotalJRC / 3

if fAverageJRC >= 97.0:
    sGrade = "A+"
elif fAverageJRC >= 94.0:
    sGrade = "A"
elif fAverageJRC >= 90.0:
    sGrade = "A-"
elif fAverageJRC >= 87.0:
    sGrade = "B+"
elif fAverageJRC >= 84.0:
    sGrade = "B"
elif fAverageJRC >= 80.0:
    sGrade = "B-"
elif fAverageJRC >= 77.0:
    sGrade = "C+"
elif fAverageJRC >= 74.0:
    sGrade = "C"
elif fAverageJRC >= 70.0:
    sGrade = "C-"
elif fAverageJRC >= 67.0:
    sGrade = "D+"
elif fAverageJRC >= 64.0:
    sGrade = "D"
elif fAverageJRC >= 60.0:
    sGrade = "D-"
else:
    sGrade = "F"
print(f"{sNameJRC}'s test average is: {fAverageJRC:.1f}")
print(f"Letter Grade for the test is: {sGrade}")