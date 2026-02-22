#SESSIONS 3 & 4 RECAP
    #ARITHMETIC Operators
print(5+2)
print(5-2)
print(5*2)
print(5/2)
print(5//2) #Floored Quotient means 5 divided by 2 rounded down
print(5%2) #Modulo Operator means 2 goes into 5 two full times with 1 as the remainder
print(-5)
print(+5)
print(abs(5)) #Absolute Value
print(abs(-5)) #Absolute Value
print(int(5.5)) #Integer so 5.5 becomes 5. Just cuts off the decimal, does not round.
print(float(5)) #Float makes a number into a decimal so 5 becomes 5.0
print(5**2) #Exponent so 5 raised to the 2nd power
print(float(5//2)) #Float makes floored quotient 2 become 2.0.

    #BOOLEAN Operators
        #This is for truth value testing. Any object is true unless defined otherwise.
print(bool(5)) #True
print(bool(0)) #False
print(bool("Apple Pie")) #True
print(bool("")) #False
print(bool([])) #False
print(bool([1,2])) #True
print(bool(None)) #False

#What happens when you use "or"
print(True or False) #True bc Python gives the first True value
print(False or True) #True bc Python gives the first True value
print(0 or 5) #5 bc Python gives the first True value and 0 is not True
print(2 or 5) #2 bc Python gives the first True value
print(5 or 2) #5 bc Python gives the first True value

#What happens when you use "and"
print(True and False) #False bc first value is true so Python returns the second value
print(0 and 5) #0 bc first value is false so Python stops and returns the first value
print(2 and 5) #5 bc first value is true so Python returns the second value

#What happens when you use "not"
print(not True) #False
print(not False) #True
print(not 0) #True
print(not 5) #False
print(not "") #True
print(not "Apple Pie") #False

    #BITWISE Operators
        #Computer store integers as binary (011, 101, etc.). Bitwise compares them bit by bit (by each digit 0 and 1).
print(5&3) #1 bc 5 is 101 and 3 is 011. Two 1s returns a 1, anything else gets a 0.
print(5|3) #7 bc if either bit is a 1, you return a 1. This gets 111 which is 7 in binary.
print(5^3) #6 bc if they are diff bits you put 1; if they are the same, you put 0. So 110 which is 6.
print(5<<1) #10 bc you shift one digit over, adding a zero on the right. So 101 becomes 1010 which is 10 in binary.
print(5>>1) #2 bc you shift to the left one digit and lose the last digit. So 101 becomes 10 which is 2 in binary.
print(~5) #-6 bc it is this formula: ~x= -(x+1). So, -(5+1) which is -6.

    #ASSIGNMENT Operators
a1 = 5
print(a1) #5
a1 += 5
print(a1) #added 5, now 10
a1 -= 5
print(a1) #subtracted 5, now 5
a1 *= 5
print(a1) #multiplied by 5, now 25
a1 /= 5
print(a1) #divided by 5, now 5.0
a1 %= 5
print(a1) #divided by 5 and presents the remainder, now 0.0. Modular Operator (see above).
a1 //=5
print(a1) #divided by 5 and rounded down, now 0.0. Floored Quotient (see above).
a1 **=5
print(a1) #raised to the fifth power, now 0.0.
# "&=" now comparing bits (binary) so it only returns a 1 if both digits are 1. Comparing 000 (0) and 101 (5), you get 000 which is 0.
# "|=" would put a 1 if there were any 1s in the per digit comparison.
# "^=" would put a 0 for same binary digit and a 1 for different binary digit
# "<<=" would shift bits left (adds a digit)
# ">>=" would shift bits right (takes away a digit)

    #EXERCISE: Indicate the type of expression.
print(type(2)) #int
print(type(2.3)) #float
print(type(False)) #bool
print(type(None)) #NoneType
print(type(4*2)) #int
print(type(4/2)) #float bc division is always given as a decimal
print(type(3.0*1.0)) #float
print(type(~3)) #int
print(type(3|2)) #int
print(type(print("xx"))) #NoneType
#print(type(3|2.0)) #ERROR bc you can't use the bitwise operator with a float involved

    #EXERCISE: What does the next code print?
a = 6
print(a+2.0) #8.0
a /= 2
print(a) #3.0
b = 3
print(a**b) #27.0
b -= a
print(b+2) #2.0
c = a > b
print(c and a) #3.0
print(a + b +c) #4.0

print('"'"'") #prints "'
print('"',"'") #prints " ' bc the comma gave a space
print('"',"'", sep= "apple pie") #prints "apple pie' bc the apple pie became a separator
print("\"'") #print "' using an escape


#SESSIONS 5 & 6 RECAP
    #EXCEPTIONS
#There can be syntax errors with typos or runtime errors. Also, remember you need indentation after a colon.

try:
    num = input("Give me a number")
    num = int(num)
    num2= input("Give me another number")
    num2= int(num2)
    result = num/num2
    print("The division result is", result)
except ValueError:
    print("Please give me a proper number")
except ZeroDivisionError:
    print("The second number can not be zero")
except:
    print("Some other exception I did not see coming")
else:
    print("The division result is", result)

    #CONDITIONAL EXECUTION: "if" statements
#if stmt::= "if" expression ":" suite
    #("elif" expression":" suite)*
    #["else"":"suite]
num = int(input("Enter a number: "))
if num > 0:
    print("Positive")
elif num < 0:
    print("Negative")
else:
    print("Zero")
    #It evaluates the suites one-by-one until one is found true.

if num %2 == 0:
    print(num, "is an even number")
else:
    print("You got an odd number")

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
if a > b:
    print(a, ">", b)
elif a < b:
    print(a, "<", b)
else:
    print(a, "=", b)

    #ITERATIONS: "while" and "for" statements
#while stmt::= "while" expression ":" suite
    #["else" ":"suite]
n = 1
result = 0

while n < 10:
    result += n
    n += 1
print("The sum of the first 9 numbers is", result)

#for stmt ::= "for" target list "in" expression list ":" suite
    #["else" ":" suite]

result = 0
for i in range(0, 10):
    result += i
print("The sum of the first 9 numbers is", result)

result = 0
text = "1234567890"
for i in text:
    result += int(i)
print("The sum of the first 9 numbers is", result)

#use "for" when you know the number of iterations and "while" when you don't.

    #EXERCISE: What does this code print?
divisor = 3
for num in range(0, 12, 3):
    print(num/divisor)

for letter in "Ahola":
    print(letter)

num = 0
while num <= 5:
    print(num)
    num += 2
print("Out")
print(num)

num = 0
count = 0
while num <= 19:
    if num % 3 == 0:
        count += 1
        num +1
    print("Numbers divisible by 3", count)