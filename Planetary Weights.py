# Author: Jerry L. Ramos Cintron
# Assignment: Planetary Weights
#REFLECTION
#A. I liked that it got me thinking a lot.
#B. What I struggled with the most was making everything aligned perfectly.
#C. The way I used Python formatting to align the output was by using :20s.
#By using the colon, I was able to introduce formatting.
#The 20s is indicating that the information is a string and to occupy a width of 20 characters.
#Then I was able to use :10.2f.
#Colons introduces formatting and 10 is saying to occupy a width of 10 characters.
#The .2f is indicating that the number is going to be a floating number with exactly two numbers after the decimal point.
#D. Three things that I learned on this assignment:
#-There are different ways on how to write codes.(long or short)
#-By naming the Constants at the beginning it makes writing the code easier.
#-How to use Python formatting 

#1Named Constants
MERCURY = 0.38
VENUS = 0.91
MOON =0.165
MARS = 0.38
JUPITER = 2.34
SATURN = 0.93
URANUS = 0.92
NEPTUNE = 1.12
PLUTO = 0.066

#2. Prompt and convert for name and Earth's weight:
sName = input("What is your name:")
fWeight = float(input(f"What is {sName}'s weight:"))

#3. Calculate on each planet:
fMercuryWtJRC = fWeight * MERCURY
fVenusWtJRC = fWeight * VENUS
fMoonWtJRC = fWeight * MOON
fMarsWtJRC = fWeight * MARS
fJupiterWtJRC = fWeight * JUPITER
fSaturnWtJRC = fWeight * SATURN
fUranusWtJRC = fWeight * URANUS
fNeptuneWtJRC = fWeight * NEPTUNE
fPlutoWtJRC = fWeight * PLUTO

#4. Output
print(f"{sName} here are your weights on our Solar System's Planets:")
print(f"{'Weight on Mercury:':20s}{fMercuryWtJRC:10.2f}LB")
print(f"{'Weight on Venus:':20s}{fVenusWtJRC:10.2f}LB")
print(f"{'Weight on Our Moon:':20s}{fMoonWtJRC:10.2f}LB")
print(f"{'Weight on Mars:':20s}{fMarsWtJRC:10.2f}LB")
print(f"{'Weight on Jupiter:':20s}{fJupiterWtJRC:10.2f}LB")
print(f"{'Weight on Saturn:':20s}{fSaturnWtJRC:10.2f}LB")
print(f"{'Weight on Uranus:':20s}{fUranusWtJRC:10.2f}LB")
print(f"{'Weight on Neptune:':20s}{fNeptuneWtJRC:10.2f}LB")
print(f"{'Weight on Pluto:':20s}{fPlutoWtJRC:10.2f}LB")



