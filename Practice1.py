name = "ayesha"
city = "faisalabad"
education = 'BSSE 7TH SEMESTER'
hobby = 'coding'
age = 21
a="5"
b="6"
c=15
d=10
e=5.0
f=2.0

#print outputs
print("hello,world")
print("my name is Ayesha")
print(name)
print(age)
print("My good name is", name)
print("I live in", city)
print("I am currently in", education)
print("I like", hobby)

#input variables
firstNumber=(int(input("enter first number:")))
secondNumber=(int(input("enter second number:")))
print(firstNumber+secondNumber)

firstNumber=(float(input("enter first number:")))
secondNumber=(float(input("enter second number:")))
print(firstNumber+secondNumber)

firstNumber=(input("enter first number:"))
secondNumber=(input("enter second number:"))
print(int(firstNumber)+int(secondNumber))

firstNumber=(input("enter first number:"))
secondNumber=(input("enter second number:"))
print(float(firstNumber)+float(secondNumber))

currentage=(int(input("My age is:")))

#operation on variables
print(int(a) + int(b))
print(c-d)
print(int(a)*d)
print("MultiplicatingofFloats",e*f)
print("Modulus of Floats",e%f)

#expense calculator
Electricity=(float(input("enter electricity bill:")))
Gas=(float(input("enter gas bill:")))
Water=(float(input("enter gas bill:")))
print("TotalExpense",(Electricity+Gas+Water))

#distance calculator
speed=(float(input("enter speed:")))
time=(float(input("enter time:")))
print("TotalDistance",(speed*time))

#age calculator
currentYear=(int(input("current year is ")))
birthYear=(int(input("birth year is ")))
currentAge= birthYear-currentYear
print("My current age is", currentAge)

#conditions
grade=(input("enter your grades:"))
if(grade == "A"):
 print("first")
elif(grade == "B"):
 print("second")
elif(grade == "C"):
 print("third")  
else:
 print("fail")