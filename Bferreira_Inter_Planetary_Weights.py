#Name: Brendan Ferreira

#Assignment: Planetary Weights

#Reflection:

#Share What I liked about this assignment:
"""
I would say overall I liked going through the motions of acutally writing a piece of code. It's
one thing to read and answer questions about it, and another to actutally do it. I have a background
in electronics / electrical, so it's also nice to kind of nice to 'fill in the blanks' in regards to
learning the ins and outs of programming.
"""
#Share What I struggled with:
"""
There were two things I struggled with. The first one is just getting started. Getting started is always
the most difficult part of doing anything. Once I started putting what I've been learing into practice, it
all seemed to come together. The first couple lines were the toughest, but after that it seemed to go well.
The second thing I struggled with is keeping on top of the details. Correct spelling, uppercase, underscores etc.
The devil is into details, and I ran into several errors only to realize I forgot to capitalize something or close
a set of parentheses. 
"""
#Explain specifically how I used the Python formatting options to align the output
"""
I used f-strings to align the outupt. Using f-strings keeps the output code more compact versus using the format function.
Keeping the equations in line is only one part of keepking the output data aligned. Per the instructions, I used the number 10
to have the output data populate 10 positions. In addition, the '.2f' tells python to round and only keep two decimal places.
The 'f' is used because the output data is a float.
"""
#Share exaxly three things I leared from this assignment:
#1 Try to catch mistakes early on. The more I type, the more embedded the problems will become.
#2 Having the basics down is a must. This assignment would have been much harder if I couldn't at least differentiate between data types
#3 Keep my strings short, sweet and to the point. Saves time typing, and will be easier to troubleshoot when problems arise
#4 Python has shown me how weak my spelling has become and how sloppy I type now with no spell check. Goodness gracious!


#Named Constants
nMERCURY_WEIGHT = 0.38
nVENUS_WEIGHT = 0.91
nMOON_WEIGHT = 0.165
nMARS_WEIGHT = 0.38
nJUPITER_WEIGHT = 2.34
nSATURN_WEIGHT = 0.93
nURANUS_WEIGHT = 0.92
nNEPTUNE_WEIGHT = 1.12
nPLUTO_WEIGHT = 0.066

#1. Input
sName_BZF = input("What is your name? ")

#2 Convert:
fWeight_BZF = float( input(f"Hey {sName_BZF}, what is your weight? ") )

#3 Calculate:
fMercury_Weight_BZF = fWeight_BZF * nMERCURY_WEIGHT
fVenus_Weight_BZF = fWeight_BZF * nVENUS_WEIGHT
fMoon_Weight_BZF = fWeight_BZF * nMOON_WEIGHT
fMars_Weight_BZF = fWeight_BZF * nMARS_WEIGHT
fJupitier_Weight_BZF = fWeight_BZF * nJUPITER_WEIGHT
fSaturn_Weight_BZF = fWeight_BZF * nSATURN_WEIGHT
fUranus_Weight_BZF = fWeight_BZF * nURANUS_WEIGHT
fNeptune_Weight_BZF = fWeight_BZF * nNEPTUNE_WEIGHT
fPluto_Weight_BZF = fWeight_BZF * nPLUTO_WEIGHT


#4 Output:
print(f"Okay {sName_BZF}, here are your weights on our Solar System's planets:")
print(f"Weight on Mercury:    {fMercury_Weight_BZF:10,.2f}")
print(f"Weight on Venus:      {fVenus_Weight_BZF:10,.2f}")     
print(f"Weight on the Moon:   {fMoon_Weight_BZF:10,.2f}")
print(f"Weight on Mars:       {fMars_Weight_BZF:10,.2f}")
print(f"Weight on Jpuitier:   {fJupitier_Weight_BZF:10,.2f}")
print(f"Weight on Saturn:     {fSaturn_Weight_BZF:10,.2f}")
print(f"Weight on Uranus:     {fUranus_Weight_BZF:10,.2f}")    
print(f"Weight on Neptune:    {fNeptune_Weight_BZF:10,.2f}")
print(f"Weight on Pluto:      {fPluto_Weight_BZF:10,.2f}")    
