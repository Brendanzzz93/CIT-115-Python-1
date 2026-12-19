#Name: Brendan Ferreira

#Assignment: Lists and Real Estate Analyzer

#Reflection:

#Share What I liked about this assignment:

"""
I liked that this assignment was shorter and (seemingly) easier, although I still did struggle with it. It was nice to use lists
and start to shorten things up using the built in function.

"""
#Share What I struggled with:

"""
I struggled with setting up the while loop for input data and a good amount with the getMedian function. It took me a bit
of time to realize I needed nested while loops in main to get the prompt to keep asking until the user was done entering data.
Figuring out median funciton was not fun. That took a lot of research and digging into to figure it out correctly. I think part
of the reason it was probably more difficult for me than it should have been is because that function used two types of arithmetic
I haven't used before (remainder and integer division). Joseph also pointed out some redudancies that I seem to always have. I guess
it's better to have too much vs. not enough. I was calculating the list a few times in main and once in getMedian. He suggested I add an
additional parameter to that function to pass in the list length. The list length and list contents being two separate entities has tripped me
up a bunch as well. I was using the min() and max() functions to get the respective values as well. Joseph also pointed out that since the list
was sorted, I could access the first and last indexes directly instead. This way is much quicker, as the functions have to loop through the
list each time to get those values. It's always good to get a second set of eyes on something. There's always things the creator will
miss that someone else will pick up on. Especially when that individual is new to something.

"""

#What is a list and how does it work?

"""
A list is is an object that contains multiple data items. Each item that is stored in a list is called an element. Lists are mutable,
meaning their contents can be changed during a program's execution. Lists are also dynamic data structures, meaning the items may be
added to them or removed from them.

"""

#Example of how a list could be used in one of the previous projects:

"""
A list could have been useful on the grade analyzer program. Instead of prompting the user for four test grades, that program could could use
the getFloatInput fucntion from this program. The user would be prompted to enter as many or as little test scores as they needed. Then the
average could be calculated from there. This gives the code reusability no matter how many test scores need to be averaged together. 

"""



def getfloatInput(sPrompt_BZF):
    while True:
            
        try:
            fSalesPrice_BZF = float(input(sPrompt_BZF))
            if fSalesPrice_BZF <= 0:
                print("***Input must be a positive value***")
            else:
                break
        except ValueError:
            print("***Input must be a numeric value***")
    return fSalesPrice_BZF

def getMedian(sValues_BZF, iListCount_BZF):
    fMiddle_BZF = iListCount_BZF // 2

    if iListCount_BZF % 2 == 0:
        fMedian_BZF = (sValues_BZF[fMiddle_BZF] + sValues_BZF[fMiddle_BZF-1]) / 2
    else:
        fMedian_BZF = sValues_BZF[fMiddle_BZF]

    return fMedian_BZF
    
                        
def main():

    fPropertySaleValue_BZF = []

    while True:
            
        fSalesPrice_BZF = getfloatInput ("Enter property sales value: ")
        fPropertySaleValue_BZF.append(fSalesPrice_BZF)

        while True:
            sContinue_BZF = input("Enter another Value Y or N: ").strip().lower()
            if sContinue_BZF in ("y","n"):
                break
            else:
                print("***Please enter a Y or N***")
        if sContinue_BZF== "n":
            break
    fPropertySaleValue_BZF.sort()
    
    iListCount_BZF = len (fPropertySaleValue_BZF)
    
    for fTotalProp_BZF in range(iListCount_BZF):
        print(f"Property {fTotalProp_BZF+1}: $ {fPropertySaleValue_BZF[fTotalProp_BZF]:,.2f} ")
        
    print(f"Minimum:     $ {(fPropertySaleValue_BZF)[0]:,.2f}")
    print(f"Maximum:     $ {(fPropertySaleValue_BZF)[-1]:,.2f}")
    fTotal_BZF = sum(fPropertySaleValue_BZF)
    print (f"Total:       $ {fTotal_BZF:,.2f}")
    fAverage_BZF = fTotal_BZF / iListCount_BZF
    print(f"Average:     $ {fAverage_BZF:,.2f}")

    fMedian_BZF = getMedian(fPropertySaleValue_BZF, iListCount_BZF)
    print(f"Median :     $ {fMedian_BZF:,.2f}")

    fCommission_BZF = fTotal_BZF * 0.03
    print(f"Commission : $ {fCommission_BZF:,.2f}")
main()
