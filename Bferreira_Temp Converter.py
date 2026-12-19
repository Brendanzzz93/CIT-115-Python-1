#Name: Brendan Ferreira

#Assignment: Temperature Converter

#Reflection:

#Share What I liked about this assignment:
'''
I liked that this assignment pushed me more than the others have thus far. It took longer to complete,
but I can tell you I have a much better understanding of if/else and if/elif/else statements now. I felt
I had a good understanding from the reading and lectures, just putting it into practice can take some
time on the first go around.

'''

#Share what I struggled with:
'''
Boy did I ever struggle with this one. I initially had this setup as an if/elif/else with three elif statments.
It worked, but it seemed wrong to me. It was a bit redundant, because I had python checking for the units and the
max temp in one statement, then doing the calculations in another statement. I looked at this for a long time,
went through the slides, the videos, and finally the book showed me what I was missing. Nesting an if/else statement in another
if/else statement. I tried nesting an if/else into the if/elif/else you see below and that was the ticket. This took
some experimenting to get right, but I got it in the end.

My original code:
if (sTemp_Type_BZF == "F" or sTemp_Type_BZF == "f") and fTemp_BZF > 212:
    print ("Temperature can not be greater than 212")
    raise SystemExit

elif (sTemp_Type_BZF == "C" or sTemp_Type_BZF== "c") and fTemp_BZF >100:
    print ("Temperature can not be greater than 100")
    raise SystemExit

elif sTemp_Type_BZF == "F" or sTemp_Type_BZF == "f":
     fCelsius = (5.0/9)*(fTemp_BZF-32)
     print (f"The Celsius equivalent is: {fCelsius:.1f}")

elif sTemp_Type_BZF == "C" or sTemp_Type_BZF == "c":
     fFahrenheit = ((9.0/5.0)* fTemp_BZF)+32
     print (f"The Fahrenheit equivalent is: {fFahrenheit:.1f}")

else:
    print("You must enter an F or C")

'''

#Explain how the if/else and if/elif/else works and how they differ. Which one did I code for this assignment?
'''
An if/else statement is basically a one or the other deal; a true or false if you will. Depending on what operators are chosen for the if statement
will depend if python executes the else statement. An if/else statement would be a good choice for a simple true/false or yes/no condition. An if/elif/else
is more suited to testing more than one condition. Seveal elif statements can follow the original if statement to meet the requirements of the programmer's
code. These being lined up instead of being nested are also easier to follow and to debug if needbe. This also makes them ideal for several conditions. My code
uses a hybrid of the two, which I feel made it as efficient as it could be.

'''

#Three things I learned on this assignment:
#1. I learned I could nest if/else inside an if/elif/else statement
#2. Gained a better understanding of the use of the operators
#3. I have a much better feel/grasp on how to use if statements now


#1. Input

print ("Brendan's Temperature Converter")

fTemp_BZF = float(input ("Enter a Temperature: "))

#Find out if the temp is in Fahrenheit or Celsius:

sTemp_Type_BZF = input("Is the Temperature F for Fahrenheit or C for Celsius? ")

#Determine if the temperature is within the allowed range,
#perform the calculations to display the result in either F or C, or
#ask the user to enter the correct values:

if sTemp_Type_BZF == "F" or sTemp_Type_BZF == "f":
    if fTemp_BZF > 212:
        print ("Temperature can not be greater than 212")
        raise SystemExit
    else:
        fCelsius = (5.0/9)*(fTemp_BZF-32)
        print (f"The Celsius equivalent is: {fCelsius:.1f}")

elif sTemp_Type_BZF == "C" or sTemp_Type_BZF== "c":
    if fTemp_BZF > 100:
        print ("Temperature can not be greater than 100")
        raise SystemExit
    else:
        fFahrenheit = ((9.0/5.0)* fTemp_BZF)+32
        print (f"The Fahrenheit equivalent is: {fFahrenheit:.1f}")

else:
    print("You must enter an F or C")
