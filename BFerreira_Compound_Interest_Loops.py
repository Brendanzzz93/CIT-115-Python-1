#Name: Brendan Ferreira

#Assignment: Compound Interest Loops

#Reflection:

#Share What I liked about this assignment:

"""

I liked that I was able to use the fucntion feature to consolidate the user input down to only a few lines of code.
This makes it more efficient, easier to troubleshoot, and easier to add additional inputs if needbe. This has been the
most challenging assignment so far for me, which I didn't necessarily love, but I did learn some new things from having to do it.

"""
#Share What I struggled with:

"""

I've spent a lot of time on this program. I've also re-written this secion just as many times. Every time I thought I found a good
soluiton, I would update my findings in here because I thought I was finished. Then I would see someting else wrong, want to try something
different, etc etc. Long and short of it is I struggled throughout with each section. Most notably with tying to streamline the user
input using the def function, and with getting the equation for the months written correctly. Joseph was a big help in bringing to light some features
of the def function I was still in the dark about. Overall this was an uphill battle, but I ended up with someting I'm content with.

"""

#Explain the similarities and differences between while and for loops:

"""

Python while and for loops are alike in that they are both controlled loops that run statements until they are false.
How they differ is in regards to how they accomplish this. A while loop is a condition-controlled loop that causes a statement(s) to
repeat as long as the condition is true. A for loop is a count-controlled loop that iterates a specific number of times.

"""

#Which type of loops did I use for this assignmnet and why?:

"""

I have three loops in total. Two while and one for. The first while loop is nested in the def function. This took me a long time to figure out.
I wanted all four user inputs to be contained in the def function. The first three inputs not being able to accept a zero and the last one able to accept a zero
was the biggest struggle. I had to do some more research on how the def fucntion works (I started this before watching the lecture on 11/18. I then altered it more after watching that. I altered further
after watching the videos on 11/20 about global variables. This solved my issue with storing values that can be used further down in the program.)
Then I started with one try/except with one nested if statement. This partially worked, as I could get a zero to work with all or none. I tired this every which way, but couldn't find
a good solution. I had Joseph look over my code and he provided some great insight. He suggested I alter my def function to compare two pieces of data, which would solve my issues with
the zero. I wasn't aware of this, so I'm glad I reached out. He also mentioned should I change my input loop to a while true to get rid of some redundancy. With those changes implemented, the
final version is what you see below. This took me a long time to figure out. Several long days worth of tinkering and Joseph's help. I used a for statement to display the months. This makes the most sense
since it's a count controlled loop dictated by the number of months the user inputs. The final while loop is to determine the goal amout if that was entered. This is the best use case
becuase we don't know how many months it will take to reach the goal. That all depends on the input varialbes. This needs to run until it reached the goal amout, so the condition
controlled loop is the right fit for the job.

"""

#How many loops in total did I code?:

"""

I have three loops in total, which I described the use case for each in detail above.

"""

#Three things I learned from this assignment:

#1: Different variable names for each statement to keep initial inputs at their original values, if that is needed.

#2: Learing a bunch about the def function, different ways to use it, how to optimize user input, and using the counter for the first time.

#3: Making sure my data is as expected before troubleshooing the equation/calculations.

#Get original deposit amount:


def getInputNumber(sPrompt1_BZF , sPrompt2_BZF):
     while True:
          try:
               fInputNumber_BZF = float(input(sPrompt1_BZF))
               if fInputNumber_BZF <=-1 and sPrompt2_BZF ==-1:
                    print("***Goal must be 0 or Greater***")
               elif fInputNumber_BZF <= sPrompt2_BZF:
                    print("***Input must be a positive value***")
               else:
                    break
          except ValueError:
               print("***Input must be a numeric value***")
                 
     return fInputNumber_BZF

def main():
     
     fDeposit_BZF = getInputNumber("What is the original deposit? (positive value) " , 0)

     fInterest_BZF = getInputNumber("What is the interest rate? (positive value) " , 0)

     fMonths_BZF = int(getInputNumber("What is the number of months? (positive value) " , 0))

     fGoal_BZF = getInputNumber("What is the goal amount? (can enter 0 but not a negative number)" , -1)

     #print(f"You Entered {fDeposit_BZF}")
     #print(f"You Entered {fInterest_BZF}")
     #print(f"You Entered {fMonths_BZF}")
     #print(f"You Entered {fMonths_BZF}")
     #print(f"You entered {iGoal_BZF}")
#^^^This was for my own sanity while testing^^^

#Convert:

     fInt_Rate_BZF = fInterest_BZF / 100

     fMonthly_Int_Rate_BZF = fInt_Rate_BZF / 12


#Calculate and display the account balance for each month:

     fCurrent_Balance_BZF = fDeposit_BZF

     for months in range (fMonths_BZF):    
     
          fMonthly_Interest_Rate_Increase_BZF = fCurrent_Balance_BZF * fMonthly_Int_Rate_BZF
         
          fCurrent_Balance_BZF += fMonthly_Interest_Rate_Increase_BZF
         
          print(f"Month : {months+1} Account balance is: $ {fCurrent_Balance_BZF :,.2f}")

#Calculate the goal amount if desired:

     fOG_Deposit_BZF = fDeposit_BZF
     
     icount_BZF = 0
     
     if fGoal_BZF >0:

          while fOG_Deposit_BZF < fGoal_BZF:
                       
               fMonthly_Interest_Rate_Increase_BZF = fOG_Deposit_BZF * fMonthly_Int_Rate_BZF
             
               fOG_Deposit_BZF += fMonthly_Interest_Rate_Increase_BZF
             
               icount_BZF +=1
             
          print(f"It will take: {icount_BZF} months to reach the goal of $ {fGoal_BZF :,.2f}")
main ()
    
