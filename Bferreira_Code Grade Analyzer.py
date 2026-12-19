#Name: Brendan Ferreira

#Assignment: Code Grade Analyzer

#Reflection:

#Share What I liked about this assignment:
"""

I liked trying to figure out this assignment on my own. So far it seems the class will get little hints or tips to help get started.
I wanted to see if I could figure it out on my own, and I was successful. It also helped that I did this assignment right after
submitting the previous one. It made the process quicker for me since it was still fresh in my mind.

"""

#Share what I struggled with:

"""

I struggled a little when setting up the if/elif/else statements intially. I was under the impression that I needed to end them with an else,
or the program would have errors. Since I finished this one early, I reached out to Joseph to give it a once over. He brought it to my attention
that since I have a raise SystemExit after the first if statement, I wouldn't need to put the lowest grade input inside of an else statement. I
did have some redundancies in my code that he pointed out also. That was me playing it safe in when interpreting the grading rubric. I didn't
want to take any creative liberties and lose points for it.

"""

#Share how I figured out how to drop the lowest grade:

"""
I had a good think about how to do this without using any of the other methods python may have available. I don't know any of the other ways anyways,
so I had no temptation. I thought the simpliest/best way would be to have python start with test one, and compare it to the other three tests. If it wasn't
the lowest, it could move to test two and so on. Each subsequent elif statement will be shorter since it's checking a different each time. Essentially
crossing them off the list until it finds the lowest test grade. This was one of the redundancies Joseph pointed out. He mentioned I should take a closer
look at that, and I spotted it pretty quickly.

"""

#Three things I learned on this assignment:
#1. I learned my program won't have an error if I don't finish with an else statement, as long as there's a raise SystemExit command succeeding it.
#2. I can use several operators to create one big condititon. It seemed odd at first since the examples I've seen so far typically only have one or two.
#   That was just one of those things on the learning curve.
#3. I'm sure python has several built in ways to drop the lowest value or finding an average. It's good to know how to do it "manually". Plus, good
#   for the critical thinking skills.

#Input:
sPerson_Name_BZF = input("Name of the person that we are calculating the test average for: ")

iTest_1_BZF = int(input ("Test 1: "))
iTest_2_BZF = int(input ("Test 2: "))
iTest_3_BZF = int(input ("Test 3: "))
iTest_4_BZF = int(input ("Test 4: "))

if iTest_1_BZF <=0 or iTest_2_BZF <=0 or iTest_3_BZF <=0 or iTest_4_BZF <=0:
    print("Test scores must be greather than 0")
    raise SystemExit

sGrade_Drop_BZF = input("Do you wish to drop the lowest grade? Y or N: ")
    
#Calculate test average:
    
if sGrade_Drop_BZF == "Y" or sGrade_Drop_BZF == "y":
    if iTest_1_BZF <= iTest_2_BZF and iTest_1_BZF <= iTest_3_BZF and iTest_1_BZF <= iTest_4_BZF:
        fGrade_Average_BZF = (iTest_2_BZF + iTest_3_BZF + iTest_4_BZF)/3
        
    elif iTest_2_BZF <= iTest_3_BZF and iTest_2_BZF <= iTest_4_BZF:
        fGrade_Average_BZF = (iTest_1_BZF + iTest_3_BZF + iTest_4_BZF)/3
        
    elif iTest_3_BZF <= iTest_4_BZF:
        fGrade_Average_BZF = (iTest_1_BZF + iTest_2_BZF + iTest_4_BZF)/3
        
    else:
        fGrade_Average_BZF = (iTest_1_BZF + iTest_2_BZF + iTest_3_BZF)/3

elif sGrade_Drop_BZF == "N" or sGrade_Drop_BZF == "n":
    fGrade_Average_BZF = (iTest_1_BZF + iTest_2_BZF + iTest_3_BZF + iTest_4_BZF)/4

else:
    print("Enter a Y or N to drop the lowest grade")
    raise SystemExit

#Output test average:

print (f"{sPerson_Name_BZF}'s test average is: {fGrade_Average_BZF:.1f}")

#Output letter grade for test average:

if fGrade_Average_BZF >= 97.0:
    print ("Letter grade for this average is A+")
    
elif fGrade_Average_BZF >=94.0:
    print ("Letter grade for this average is A")

elif fGrade_Average_BZF >=90.0:
    print ("Letter grade for this average is A-")
    
elif fGrade_Average_BZF >=87.0:
    print ("Letter grade for this average is B+")
    
elif fGrade_Average_BZF >=84.0:
    print ("Letter grade for this average is B")
       
elif fGrade_Average_BZF >=80.0:
    print ("Letter grade for this average is B-")
    
elif fGrade_Average_BZF >=77.0:
    print ("Letter grade for this average is C+")
    
elif fGrade_Average_BZF >=74.0:
    print ("Letter grade for this average is C")
    
elif fGrade_Average_BZF >=70.0:
    print ("Letter grade for this average is C-")
    
elif fGrade_Average_BZF >=67.0:
    print ("Letter grade for this average is D+")
    
elif fGrade_Average_BZF >=64.0:
    print ("Letter grade for this average is D")
    
elif fGrade_Average_BZF >=60.0:
    print ("Letter grade for this average is D-")

else:
    print ("Letter grade for this average is F")
