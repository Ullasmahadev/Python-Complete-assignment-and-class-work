#short hand condition 
age=int(input("Enter your age:"))
if age>=18: print("Eligible to vote") 

a = 5
b = 10
print("A is greater") if a > b else print("B is greater")

day = "Sunday"
if day == "Saturday" or day == "Sunday":
    print("Weekend")

year = int(input("Enter a year: "))
print("Leap Year") if (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0) else print("Not a Leap Year")
#
A,B=0,1
print(A)
print(B)
i = 0
while i < 10:
    C = A + B
    print(C)
    A = B
    B = C
    i += 1
