#IF_ELIF_ELSE CONDITIONS

#if-elif-else condition using relational operators
'''a=5
b=10
if a>b:
    print("greater")
elif a<b:
    print("lesser")
else:
    print("True")'''

'''a=5
b=10
if a>b:
    print("greater")
elif a==b:
    print("equal")
else:
    print("true")'''

'''a=5
b=10
if a>b:
    print("greater")
elif a==b:
    print("equal")
elif a<b:
    print("lesser")
else:
    print("true")'''

#if-elif-else using logical operators
'''a=8
b=9
if a<b and b<9:
    print("true")
elif a<b or b>10:
    print("true")
elif not a>b:
    print("false")
else:
    print("None")'''

# if-elif-else using identity operators
'''a=6
b=8
if type(a) is int:
    print("true")
elif type(b) is float:
    print("correct")
else:
    print("None")'''


#if-elif-else using membership operators
'''a=[1,2,3,4,5]
if 8 in a:
    print("true")
elif 5 in a:
    print("present")
else:
    print("None")'''

#MULTIPLE_IF

#multiple-if using relational operators
'''a=7
b=9
if a<b:
    print("Lesser")
if b>a:
    print("Greater")'''

'''a=7
b=9
if a==b:
    print("Equal")
if b>a:
    print("Greater")
if a<b:
    print("Lesser")'''

    
#multiple-if using logical operators
'''a=10
b=24
if a<b and b>a:
    print("True")
if a<b and b>5:
    print("Correct")
if not a>b:
    print("Right")'''

#multiple-if using identify operators:
'''a=10
b=9.8
c="ARVIND"
if type(a) is int:
    print("it is integer")
if type(b) is not int:
    print("it is float")
if type(c) is str:
    print("It is a string")'''

#multiple if using membership operators
'''a=[1,2,3,4,5,6]
if 10 in a:
    print("yes")
if 3 in a:
    print("True")
if 10 not in a:
    print("True")'''


#NESTED-IF

#nested if using relational operators
'''a=8
b=9
if a<b:
    print("True")
    if b>a:
          print("Greater")'''

'''a=4
b=9
if a>b:
    print("less")
    if b>a:
        print("greater")'''

'''a=4
b=9
if a<b:
    print("Less")
    if b<a:
        print("greater")
    elif b>a:
        print("True")'''

'''a=6
b=12
if a<b:
    print("True")
    if b==a:
        print("Equal")
    else:
            print("False")'''

'''a=2
b=4
if a>b:
    print("less")
    if b>a:
        print("greater")
else:
    print("None")'''

'''a=4
b=9
if a<b:
    print("less")
    if b>a:
        print("greater")
    elif b>a:
            print("True")
else:
    print("None")'''


'''a=6
b=10
if a==b:
    print("less")
    if b<a:
        print("greater")
    else:
        print("false")
else:
    print("True")'''
        
                

#TASKS
#1.Voting
'''age =int(input("Enter age value"))
if age>=18:
      print("Eligible to vote")
else:
    print("Not eligible to vote")'''

#2. even or odd
'''a=int(input("Enter a value"))
if a%2==0:
    print("The number is even")
else:
    print("it is odd number")'''

#3. leap year
'''a=int(input("Enter year"))
if a%4==0:
    print("it is leap year")
else:
    print("not leap year")'''

#4.vowel check
'''vowels=["a","e","i","o","u"]
word=input("Enter word")
if word in vowels:
    print("It is vowel")
else:
    print("not vowel")'''

#5.name printing
'''a=input("enter the name")
if a=="priya":
    print("Welcome priya")
else:
    print("Welcome guest")'''

'''a=input("Enter the name")
if a=="priya":
    print("welcome",a)
elif a=="nikhila":
    print("welcome",a)
elif a=="hasini":
    print("welcome",a)
elif a=="nagasri":
    print("Welcome",a)
else:
    print("Welcome guest")'''


'''name=["pavani","nikhila","nagasri","vineela"]
a=input("Enter the name")
if a in name:
    print("Welcome",a)
else:
    print("Welcome guest")'''


      


          

    
