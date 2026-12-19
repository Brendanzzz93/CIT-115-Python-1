#Name: Brendan Ferreira

#Assignment: Compound Interest

#Reflection:

#Share What I liked about this assignment:
"""
I liked that this assignment was a litte more open ended. It made me think about what I would need
instead of having a template to refer back to. This makes me think about what it will be like to work
with customers on what they want as a finished product. A good example is I defined compound rate (N)
and duration (T) as integers. If a bank or financial institution wanted to compound the rate 1.5 times
a year for 2.5 years, I could always change those to floats.

"""
#Share What I struggled with:

"""

I struggled with some basic decisions on how to go about structuring my code. I originally had the formula
written with the input values. While that did work, it looked like it was a bit long, and a great place
for mistakes to hide. I thought by defining the values in the equation with the variables from the book, it
would make the formula easier to read. I'm not sure if this was entirely necessary, so please let me know
what your thoughts on it are Prof. C.

"""

#Explain why I needed () on the mathematical formula at the top of the instruction document:

"""

The parentheses were needed around the exponents so python knows to multiply those together before raising
that total power to the figure in the other set parentheses. With that calculated, python will perform the 'pemdas'
order of operations accordingly.

"""

#Share exaxly three things I leared from this assignment:
#1. Try different configurations to see what works the best. What's in my head might not be as clear once it's on the screen.
#2. I re-learned or brushed up on my algebraic formulas. Took me a few minutes to remember what to do with the two exponents.
#3. This assignment reinforced using algebraic formulas in a piece of code instead of just the basic operations.

#1. Input

sPrincipal_BZF = float(input("Enter the starting principal "))

sInterest_BZF = float(input("Enter the annual interest rate "))
                      
sCompound_Rate_BZF = int(input("How many times per year is the interest compounded? "))

sDuration_BZF = int(input("How many years will the account earn interest? "))

#2. Convert

fR_BZF = sInterest_BZF / 100

#3. Calculate

fP_BZF = sPrincipal_BZF
#fR_BZF is defined above (line 55)
iN_BZF = sCompound_Rate_BZF
iT_BZF = sDuration_BZF

fA_BZF = fP_BZF*(1+fR_BZF/iN_BZF)**(iN_BZF * iT_BZF)

#4. Output

print(f"At the end of {sDuration_BZF} years, you will have $ {fA_BZF:,.2f}")

