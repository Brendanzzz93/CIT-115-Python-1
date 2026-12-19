#Name: Brendan Ferreira

#Assignment: Paint Job with functions

#Reflection:

#Share What I liked about this assignment:

"""
Overall I felt this assignment was more pleasant to do over the last one. I liked how I was able to consolidate all the user input/prompts into
a  single function. It makes the program quicker, more streamlined, easier to troubleshoot and to edit/add/remove prompts. I also liked creating/writing
to a file. I can't tell you exactly why, but it was enjoyable for me to do.
"""
#Share What I struggled with:

"""
I struggled a lot less with this assignment versus the last one. I swear I struggled enough last time to count for two assignments. I did have some issues
figuring out how to handle the different states' sales tax, but I came up with a solution that works well. I'm sure there's a more elegant way to do it, but with what I have
learned so far I am content with the outcome. I also struggled a bit with getting the format just right on the created file. This was some simple trial and error to get
the spacing and format how I wanted it. Finally, I spent some time trying to find the right place to insert the "import math" module. I found the right place after realizing
both the gallons of paint and hours of labor needed to use the rounded number. Joseph pointed out on my sales tax part to use (.upper()) to force any user input to uppercase,
which cleaned up that bit even more. He mentioned it's good practice to call out imports at the top of the program. I moved that accordingly. He also noticed I had the
output and file writing section in "main" instead of in "showcostestimate". I spent some time correcting that and it looks much better.
"""

#What is a function? How do I code and use one?

"""
A function is a group of statements that exist within a program for the purpose of performing a specific task. To code a function, the programmer must write its respective definition.
The definition contains a function header, which begins with the key word def, followed by the name of the function, followed by a set of parathenses, followed by a colon. The next line is a
set of statements referrred to as a block. These statements are performed any time the function is executed. The function must be called for the program to execute the statemetns contained
within it. To call the function, the programmer can use the name of the function to execute it, or call the main function. Calling the main function will call all the functions in a program
as they are needed.
"""

#Two reasons why I should code functions:

#1: Using functions creates simpler code that is easier to read, understand, troubleshoot and modify.

#2: Code reuse is another good reason. A function can be written one time and reused several times in a piece of code. 

#Prompt user for necessary input data & check for improper data entry:

import math

def getfloatInput(sPrompt_BZF):
    while True:
        try:
            fInputNumber_BZF = float(input(sPrompt_BZF))
            if fInputNumber_BZF <= 0:
                print("***Input must be a positive value***")
            else:
                break
        except ValueError:
                print("***Input must be a numeric value***")
    return fInputNumber_BZF

#Perform Calculations with collected Data:

def totalGallons(fWallSpace_BZF, fFeetGal_BZF):
    iGallons_BZF = math.ceil(fWallSpace_BZF/fFeetGal_BZF)
    return iGallons_BZF

def getLaborHours(iGallonsNeeded_BZF, fLaborHours_BZF):
    fTotalLabor_BZF = iGallonsNeeded_BZF * fLaborHours_BZF
    return fTotalLabor_BZF

def getPaintCost(iGallonsNeeded_BZF, fPaintPrice_BZF):
    fPaintCharges_BZF = iGallonsNeeded_BZF * fPaintPrice_BZF
    return fPaintCharges_BZF

def getLaborCost(fLabors_BZF, fLaborCharge_BZF):
    fLaborTotal_BZF = fLabors_BZF * fLaborCharge_BZF
    return fLaborTotal_BZF

def getSalesTax(fTotalPaintCharges_BZF, fLaborTotal_BZF,sStateLoc_BZF):
    
    state_BZF = sStateLoc_BZF.upper()
    
    if state_BZF =="MA":
        fStateTax_BZF = .0625
        
    elif state_BZF == "CT":
        fStateTax_BZF = .06
        
    elif state_BZF == "ME":
        fStateTax_BZF = .085
        
    elif state_BZF =="RI":
        fStateTax_BZF = .07
        
    else:
        fStateTax_BZF = 0.0

    fTotalTax_BZF = (fTotalPaintCharges_BZF + fLaborTotal_BZF)*fStateTax_BZF
    
    return fTotalTax_BZF

def showCostEstimate (fWallSpace_BZF, fPaintPrice_BZF, fFeetGal_BZF,
                      fLaborHours_BZF, fLaborCharge_BZF, sStateLoc_BZF, sCustName_BZF):

    #Output the data calculated according to user input:

    iGallonsNeeded_BZF = totalGallons(fWallSpace_BZF, fFeetGal_BZF)
    

    fLabors_BZF = getLaborHours(iGallonsNeeded_BZF, fLaborHours_BZF)
    

    fTotalPaintCharges_BZF = getPaintCost(iGallonsNeeded_BZF, fPaintPrice_BZF)
    

    fLaborTotal_BZF = getLaborCost(fLabors_BZF,fLaborCharge_BZF)
    

    fTaxRate_BZF = getSalesTax(fTotalPaintCharges_BZF, fLaborTotal_BZF,sStateLoc_BZF)
    

    fEstimateTotal_BZF = fTotalPaintCharges_BZF + fLaborTotal_BZF + fTaxRate_BZF
    

    #Created variables for the output file. Keeps it easier to read & troubleshoot:

    sGal_BZF = (f"Gallons of paint needed: {iGallonsNeeded_BZF}")
    sLab_BZF = (f"Hours of labor: {fLabors_BZF}")
    sPtchg_BZF = (f"Paint Charges: ${fTotalPaintCharges_BZF:,.2f}")
    sLbtt_BZF = (f"Labor Charges: ${fLaborTotal_BZF:,.2f}")
    sTt_BZF = (f"Tax: ${fTaxRate_BZF:,.2f}")
    sEst_BZF = (f"Total cost: ${fEstimateTotal_BZF:,.2f}")

    #Print to screen with said variables: ( I only created variables because I thought it would be better for the output file.
                                            #not sure if it would be considered redundant in this case or not)

    print(sGal_BZF)
    print(sLab_BZF)
    print(sPtchg_BZF)
    print(sLbtt_BZF)
    print(sTt_BZF)
    print(sEst_BZF)

    #Open, write data, & close file:

    filePaintFunctions_BZF = open(f"{sCustName_BZF}_PaintJobOutput.txt", "w")

    filePaintFunctions_BZF.write(f"{sGal_BZF}\n{sLab_BZF}\n{sPtchg_BZF}\n{sLbtt_BZF}\n{sTt_BZF}\n{sEst_BZF}\n")

    filePaintFunctions_BZF.close()
    

def main():

    fWallSpace_BZF = getfloatInput ("Enter the wall space in square feet: ")
    fPaintPrice_BZF = getfloatInput ("Enter paint price per gallon: ")
    fFeetGal_BZF = getfloatInput ("Enter feet per gallon: ")
    fLaborHours_BZF = getfloatInput ("How many labor hours per gallon: ")
    fLaborCharge_BZF = getfloatInput ("Labor charge per hour: ")
    sStateLoc_BZF = input("State the job is located in: ")
    sCustName_BZF = input("Customer last name: ")

    showCostEstimate (fWallSpace_BZF, fPaintPrice_BZF, fFeetGal_BZF,
                      fLaborHours_BZF, fLaborCharge_BZF, sStateLoc_BZF, sCustName_BZF)

    
    print(f"File: {sCustName_BZF}_PaintJobOutput.txt was created.")
main()
