#Name: Brendan Ferreira

#Assignment: Capstone Project Banking System

#Share What I liked about this assignment:

"""
I liked the end result of this program. Tying almost all the functions together was challenging, but helped
me understand how different parts of the program can interact with one anohter.
"""
#Share What I struggled with:

"""
I struggled throughout the entirety of writing this program. Many many long days, nights, mornings were spent trying
to finish this and make sure it worked properly. I was thinking about how to fix parts of it even when I wasn't working on it.
One of the toughest parts for me was trying to make sure the progam stayed happy as I would call on different functions with
different statements. Making sure there wasn't any interference or errors that would arise as one statment called on a function vs aother.
My approach was to do this one function at a time, make sure it worked, then start on the next one. The biggest challenge by far was the output file.
More specifically getting the output to format and look correct. I had this working great without the output file, and had
to modify and tweak it multiple times to incorporate the output properly. I spent a lot of time (definitley more time than it
took to write the rest of the code) researching how to get the output to display nicely. Putting it in a function was what made
sense since both the output and the file referenced these values. The formatting of the lines and spaces took forever to figure
out and get working properly. Then I had to figure out how to not show the lines when the output is zero. This also took so much time
to figure out. In the same vein it took me a long time to figure out how to differentiate between the values being stored in transaction
history so again, they would output properly. Adding a second value to go along with the input data to signify what it was seems to work
for me.
"""

#Explain in 100-150 words what I learned this semester & how each previous
#coding assignment helped me prepare to code this project:

"""
What have I learned this semester? In short, a lot. I had no previous knowledge of python or any other programming language for that matter.
This class taught me the basics of how to write and interpret a piece of code. Some of the topics I picked up quickly, some took some time for me to understand,
and there’s other things I’m still trying to wrap my head around.  I’ll continue to become a more fluent programmer the more I do it. Like anything else one might do,
practice and repetition is the only way to improve those skills. Each programming assignment from this semester built upon the one that came prior. Learning the data types,
the basics of formatting, outputting to the screen, prompting the user for input, performing calculations, checking the input for errors, loops, lists, tuples, functions, and
finishing with string manipulation. This capstone project brought them all together to show how they can be used to create a well structured program. For me personally, I like
having the programs I did previously to use as reference material. If I started to get confused or lost in what I was doing, I would reference one of them to straighten out my thought
process. Having good reference material and a good understanding of the basics is the key to being successful in any project.
"""

#Checking user input for correct data & error handling
def promptForInput(sPrompt_BZF):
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


#Find which menu choice the user wants, while making sure they choose the correct numbers
def getMenuChoice(sPrompt_BZF):
    while True:
            
        try:
            iMenuList_BZF = int(input(sPrompt_BZF))
            if not (1<= iMenuList_BZF <= 6):
                print("***Please choose option (1-6)***")
            else:
                break
        except ValueError:
            print("***Please choose an option from the list***")
    return iMenuList_BZF

#Getting the deposit amount, labeling it as a deposit, and adding to both the balance & history

def getDeposit (fAccountBalance_BZF, fTransactionHistory_BZF):
    
    fDepositAmount_BZF = promptForInput("Enter deposit amount: ")
    
    fAccountBalance_BZF += fDepositAmount_BZF
    
    fTransactionHistory_BZF.append(("Deposit", fDepositAmount_BZF))

    return fAccountBalance_BZF

#Getting the withdrawl amount, labeling it as a withdrawl, and adding to both the balance & history

def getWithdraw(fAccountBalance_BZF, fTransactionHistory_BZF):

    fWithdrawalAmount_BZF = promptForInput("Enter withdrawal amount: ")

    if fWithdrawalAmount_BZF > fAccountBalance_BZF:
            print ("Insufficient funds :( ")

    else:
        fAccountBalance_BZF -= fWithdrawalAmount_BZF

        fTransactionHistory_BZF.append(("Withdraw", fWithdrawalAmount_BZF))

    return fAccountBalance_BZF

#The bane of my existence: generating the output for both the display and the file

def viewHistory (fTransactionHistory_BZF):
    if not fTransactionHistory_BZF:
        return " "
    sReceiptBorder_BZF = ("+--------------------------------------------------+")
    sDottedLines_BZF = [sReceiptBorder_BZF]
    
    for sTransactionType_BZF, fAmount_BZF in fTransactionHistory_BZF:
        if sTransactionType_BZF == "Deposit":
            sLine_BZF =(f"Deposit:   ${fAmount_BZF:10,.2f}")
        elif sTransactionType_BZF == "Withdraw":
             sLine_BZF = (f"Withdraw:  ${fAmount_BZF:10,.2f}")
        elif sTransactionType_BZF == "Interest":
            sLine_BZF = (f"Interest:  ${fAmount_BZF:10,.2f}")
            
        if sLine_BZF is not None:
            sDottedLines_BZF.append(f"| {sLine_BZF:<48} |")
    
    sDottedLines_BZF.append(sReceiptBorder_BZF)   
    return "\n".join(sDottedLines_BZF)
    

#Calculating the interest rate, adding it to the account balance, and saving the transaction in history    
def getInterestRate (fAccountBalance_BZF,  fTransactionHistory_BZF):
    
    fInterestRate_BZF = promptForInput("Enter interest rate: ")
      
    fConvIntRate_BZF = (fInterestRate_BZF/100)/12
        
    fInterest_BZF = fAccountBalance_BZF * fConvIntRate_BZF
   
    fAccountBalance_BZF += fInterest_BZF
    
    fTransactionHistory_BZF.append(("Interest", fInterest_BZF))

    return fAccountBalance_BZF
        
     

def main():

    fAccountBalance_BZF = 0.0

    fTransactionHistory_BZF = []
    
#I added the "~~~" on the welcome statement to help show when the program loops around again. It was more visually
#appealing to me and easier for my eyes to pick up were the beginnig was.
    menu =(   
    "~~~Welcome to B's Banking System~~~\n"
    "1.Deposit Money\n"
    "2.Withdraw Money\n"
    "3.Check Balance\n"
    "4.View Transaction History\n"
    "5.Calculate and Apply Interest\n"
    "6.Exit")

    
#Besides error handling, I kept the print functions in main. Seemed to be the cleanest & easiest to troubleshoot (I did a lot of that)
    
#I tried to keep most of the data manipulation in the functions. Some I did in main if it was specific to that menu
#item and seemed to make more sense to me to do them below. (I'm referencing the if/else statements)
    
    while True:
        print(menu)
        iMenuList_BZF = getMenuChoice ("Choose Option (1-6): ")

        if iMenuList_BZF == 1:
            fAccountBalance_BZF = getDeposit(fAccountBalance_BZF, fTransactionHistory_BZF)
            print(f"Deposit successful! New balance: ${fAccountBalance_BZF:,.2f}")
            
        elif iMenuList_BZF == 2:
            fOldBalance_BZF = fAccountBalance_BZF
            fAccountBalance_BZF = getWithdraw(fAccountBalance_BZF, fTransactionHistory_BZF)
            
            if fAccountBalance_BZF != fOldBalance_BZF:
                print(f"Withdrawal successful! New balance: ${fAccountBalance_BZF:,.2f}")
                
        elif iMenuList_BZF == 3:
            print(f"Your current balance is $ {fAccountBalance_BZF:,.2f}")
            
        elif iMenuList_BZF == 4:
            print("Transaction History: ")
            print(viewHistory (fTransactionHistory_BZF))
            
        elif iMenuList_BZF == 5:
            
            if fAccountBalance_BZF == 0:
                print("*** Account balance is 0. No interest will be calculated***")
            else:
                fAccountBalance_BZF = getInterestRate(fAccountBalance_BZF, fTransactionHistory_BZF)
                print(f"Interest applied! New Balance $ {fAccountBalance_BZF:,.2f}")
                
        elif iMenuList_BZF == 6:
             iListCount_BZF = len(fTransactionHistory_BZF)
             fileBankingSystem_BZF = open(f"BF_BankStatements.txt", "w")
             fileBankingSystem_BZF.write(
                                        "Welcome to B's Banking System\n"
                                        "Transaction History: \n"
                                        f"{viewHistory (fTransactionHistory_BZF)}\n"
                                        )
             fileBankingSystem_BZF.write(
                                         f"Number of transactions: {iListCount_BZF}\n"
                                         f"Ending balance: ${fAccountBalance_BZF:,.2f}\n"
                                         )
#I added the transaction summary, number of transactions, and ending balance to the exit menu item. I thought it was nicer to show those
#here as well, so the user would see them immediately without having to check the output file. I know the examples on the rubric don't show them,
#but I thought it was a nice addition. Hopefully it was okay that I added them.
             
             fileBankingSystem_BZF.close()
             print("~~~Transaction Summary~~~ \n"
                   f"Number of transactions: {iListCount_BZF}\n"
                   f"Ending balance: ${fAccountBalance_BZF:,.2f}\n"
                   "Thank you for using B's Bank!\n"
                   "A statement will be generated with all transactions from this session.\n"
                   "It is now safe to close the program\n"
                   "See ya!"
                   )
             break

main()
