# to take input
age=int(input("please enter your age!\n"))
name=str(input("let me know your name\n"))
city=str(input("let me know your city\n"))
print(f"Your Name is",name)
print(f"your age is",age)
# to take input
print(f"your city",city)
length=int(input("please enter length\n"))
breadth=int(input("please enter breadth\n"))
area=0.5*length*breadth
print(type(length))
print(type(breadth))
print(type(area))
name=str(input("let me know your name"))
print(f"your name is",name)
locality=str(input("your city is"))
print(f"your locality is",locality)
num1=int(input("enter the num1"))
num2=int(input("enter the num2"))
sum=num1+num2
sub=num1-num2
mul=num1*num2
div=num1/num2
print("sum=",sum)
print("sub=",sub)
print("mul=",mul)
print("div=",div)


#area of triange
breadth=int(input("enter the breadth"))
height=int(input("enter the height"))
area=0.5*breadth*height
print(f"value of breadth is",breadth)
print(f"value of height is",height)
print(f"value of area is",area)
#area of square
side=int(input("enter the side"))
area=side*side
print(f"enter the side=",side)


#area of rectangle
length=int(input("enter the length"))
breadth=int(input("enter the breadth"))
rec=length*breadth
print(f"enter the length=",length)
print(f"enter the breadth=",breadth)
print(f"value of rec",rec)
#total surface area of cube
a=int(input("enter the area"))
tsa=6*a*a
print(f"value of a",a)
print(f"value of tsa=",tsa)
#perimeter of rectangle
length=int(input("enter the length"))
breadth=int(input("enter the breadth"))
rec=2*(length+breadth)
print(f"value of length=",length)
print(f"value of breadth=",breadth)
print(f"value of rec=",rec)
#area of circle=3.14*r*r
r=int(input("value of r"))
area=3.14*r*r
print(f"enter the value of r=",r)
print(f"enter the value of area=",area)
#cuboid=l*b*h
l=int(input("enter the l"))
b=int(input("enter the b"))
h=int(input("enter the h"))
cuboid=l*b*h
print(f"value of l=",l)
print(f"value of b=",b)
print(f"value of h=",h)
print(f"value of cuboid=",cuboid)
# mean 
a=int(input("enter a value"))
b=int(input("enter b value"))
c=int(input("enter c value"))
mean=(a+b+c)/3
print("mean=",mean)


#to print balance
balance=1000
balance+=500
balance-=200
print(balance)
#to print each balance
balance=2000
print(balance)
balance+=1000
print(balance)
balance-=500
print(balance)
#comparision
x=50
y=40
z=x+y
z==x+y
print("z is equal to sum",z)


#WAPP to implement simple if
age=int(input("enter your age"))
if(age>=18):
 print("you are eligible",age)
 if(age<18):
  print("you are not eligible")

print("hello")
#WAPP to implement if BILL CALCULATION
bill_total=int(input("enter total bill_total"))
pizza=200
coke=50
sauce=30
tax=20
bill_total=pizza+coke+sauce+tax
if(bill_total>=299):
    print(" free delivery is available",bill_total)
    #if(bill_total<299):
print("delivery is not available")

print("total amount",bill_total)
#WAPP GST
gst=(18/100)*bill_total
if(bill_total>=300):
    print("free deliver is available")
    if(bill_total<300):
        print("free delivery is not available")
        bill_total=bill_total+40+gst
        print(bill_total)


#WAPP to implement simple if
temp=int (input("Please give me temp........................"))
if temp >= 27:
 print("summer days",temp)

print("Have a good day")
#WAPP to implement simple if
age=int(input("give me a age"))
if age >= 30:
 print("my age",age) 

 print("my age is 20")
#WAPP to implement simple if
number=int(input("please enter number"))
if (number>=0):
  print("number is positive",number)
  if(number<0):
    print("number is negative,number")

print("hello")


                        #IF ELSE
#check weather people is eligible for vote or  not 
age=int(input("please enter your age\n"))
if(age>=18):
 print("you are eligible to vote")

else:
   print("you are not eligible to vote")

#wapp
age=int(input("please enter your age\n"))
if(age<18):
  age=age+1
  print("you are not eligible to vote",age)

else:
      print("you are not eligible to vote")
#wapp
voting_limit=18;
age=int(input("please enter your age\n"))
if(age>=18):
 print("you are eligible to vote")
else:
     Years_waited=voting_limit-age
     print("You need to wait for minimum=",Years_waited,"years")
# check weather the is in between 100 and 200
number_limit=100 and 200
num1=int(input("enter the number"))
if(num1>=100 and num1<=200):
    print("number is in between 100 and 200",num1)
else:
     print("number is not in between 100 and 200",num1)



#WAPP to calculate a total bill of a grocery shop
bill=int(input("enter the bill"))
gst=(18/100)*bill
if(bill>=300):
 print("delivery is free")
 print("total bill=",bill)
else:
      delivery=50
      print("delivery is not free")
      print("delivery charges=",delivery)
      packaging_bill=10
      hand_carry=10
      gift_wrap=10 
total=bill+gst+packaging_bill+hand_carry+gift_wrap
print("bill=",bill)
print("gst=",gst)
print("packaging_bill=",packaging_bill)
print("hand_carry=",hand_carry)
print("gift_wrap=",gift_wrap)
#WAPP to calculate salary of the employee of company X,who is having 3 differnt branches of diff payment skill
branch=int(input("enter the branch"))
basic=int(input("enter the basic pay"))
if(branch==1):
    
    hra=(20/100)*basic
    da=(10/100)*basic
    ta=(30/100)*basic
    petrol=(10/100)*basic
    city=(3/100)*basic
    salary=basic+hra+da+ta+petrol+city
elif(branch==2):
     
     hra=(2/100)*basic
     da=(4/100)*basic
     ta=(30/100)*basic
     petrol=(20/100)*basic
     city=(4/100)*basic
     salary=basic+hra+da+ta+petrol+city
elif(branch==3):
                
                hra=(1/100)*basic  
                da=(6/100)*basic
                ta=(20/100)*basic
                petrol=(10/100)*basic
                city=(3/100)*basic
                salary=basic+hra+da+ta+petrol+city
else:
     print("invalid branch number")
     print("basic pay=",basic)
     print("hra=",hra)
     print("da=",da)
     print("ta=",ta)
     print("petrol=",petrol) 
     print("city=",city)
     print("salary=",salary)


#WAPP to check weather the number is even or odd
num=int(input("enter the number"))
if(num%2==0):
    print("the number is even")
else:
    print("the number is odd")


#IF ELSE IF
marks=int(input("enter the marks"))
if(marks>=90):
 print("you got A grade=",marks)

elif(marks>=80):
     print("you got B grade=",marks)
elif(marks>=70):
    print("you got C grade=",marks)
elif(marks>=60):
     print("you got D grade=",marks)
elif(marks>=50):
   print("you got grade E=",marks)

else:
     (marks<50)
     print("fail")

#WAPP
percentage=int(input("enter the percentage"))
maths=int(input("enter your maths percentage"))
physics=int(input("enter your physics percentage"))
chemistry=int(input("enter your chemistry percentage"))
hindi=int(input("enter your hindi percentage"))
urdu=int(input("enter your urdu percentage"))
total=maths+physics+chemistry+hindi+urdu
percentage=total/5
if(percentage>=90):
 print("you got A grade=",percentage)

elif(percentage>=80):
     print("you got B grade=",percentage)
elif(percentage>=70):
    print("you got C grade=",percentage)
elif(percentage>=60):
     print("you got D grade=",percentage)
elif(percentage>=50):
   print("you got E grade=",percentage)

else:
     (percentage<50)
     print("fail")



#WAPP to calculate salary of the employee of the company X.Who is having the 4 different branches of different payment skill
branch=int(input("enter the branch"))
if(branch==1):
    basic_pay=10000
    hra=(20/100)*basic_pay
    da=(30/100)*basic_pay
    ta=(60/100)*basic_pay
    petrol=(2/100)*basic_pay
    city=(80/100)*basic_pay
    t_salary=basic_pay+hra+da+ta+petrol+city
elif(branch==2):
    basic_pay=8000
    hra=(70/100)*basic_pay
    da=(30/100)*basic_pay
    ta=(20/100)*basic_pay
    petrol=(2/100)*basic_pay
    city=(4/100)*basic_pay
    t_salary=basic_pay+hra+da+ta+petrol+city
elif(branch==3):
    basic_pay=7000
    hra=(30/100)*basic_pay
    da=(4/100)*basic_pay
    ta=(5/100)*basic_pay
    petrol=(50/100)*basic_pay
    city=(10/100)*basic_pay
    t_salary=basic_pay+hra+da+ta+petrol+city
elif(branch==4):
     basic_pay=5000
     hra=(60/100)*basic_pay
     da=(3/100)*basic_pay
     ta=(2/100)*basic_pay
     petrol=(20/100)*basic_pay
     city=(40/100)*basic_pay
     t_salary=basic_pay+hra+da+ta+petrol+city
else:

    print("invalid branch number")
print("basic pay=",basic_pay)
print("hra=",hra)
print("da=",da)
print("ta=",ta)
print("petrol=",petrol)
print("city=",city)
print(f"salary=",t_salary)


customer_type=(input("enter customer type"))
amount=int(input("enter purchase amount"))
#total_bill=int(input("enter total bill"))
if(customer_type=="VIP"):
    shipping_cost=0
    total_bill=shipping_cost+amount
    print("the total bill is=",total_bill)
elif(amount>500):
    shipping_cost=0
    total_bill=shipping_cost+amount
    print("the total bill is=",total_bill)
elif(amount<500):
    shipping_cost=2000
    total_bill=shipping_cost+amount
    print("the total bill is=",total_bill)
else:
    print("shipping cost=",shipping_cost=5000)



#IF ELSE LADDER
a=int(input("enter the a number:"))
b=int(input("enter the b number:"))
c=int(input("enter the c number:"))
d=int(input("enter the d number:"))
if(a==b and a==c and a==d):
    print("a,b,c,d are equal")
    print("all are equal",a,b,c,d,"all are greatest")
elif(b>a and b==c and b==d):
 print("b,c,d are equal")
 print("b,c,d are equal",b,c,d,"are also greatest")
elif(c>a and c>b and c==d):
 print("c,d are equal")
 print("c,d are equal",c,d,"are greatest")
elif(a>=b and a>=c and a>=d):
    print("greatest number=",a)
elif(b>=a and b>=c and b>=d):
    print("greatest number=",b)
elif(c>=a and c>=b and c>=d):
    print("greatest number=",c)
else:
     print("greatest number=",d)
     print("no is equal",a,b,c,d)



#LOOPS
a=int(input("please enter the number to print table: "))
for i in range(4,11):
    print(i*a)
    
for i  in range(0,20,2):
     print(i)
     

sum=0
for i in range(1,20):
    sum=sum+i
print(sum)

#find the sum of even number
sum=0
for i in range (0,20,2):
    sum=sum+i
    print(sum)


#odd
sum=0
for i in range(1,20,2):
    sum=sum+i
print(sum)


#print square
for i in range(1,20,2):
    print(i*i)


count = 0
s_range=int(input("enter the s range:"))
e_range=int(input("enter the e range:"))
divisible=int(input("divisible number"))
for i in range(s_range,e_range):
    if(i%divisible==0):
        count=count+1
print(count)

#WHILE LOOP
a=int(input("please enter the number to print its table: "))
i=1
while i<=20:
    print(a*i)
    i+=1



x=0
while x <= 10:
 print(" Hello world")
x=x+1

#question1
x=0
sum=0
while x<=10:
   
  x=x+1
  sum=sum+x
  print("sum of first 10 natural numbers",sum)  



#Question2
x=0
sum=0
while x<=50:
    if x%2==0:
     sum=sum+x
    x=x+2
    print("sum of first 50 even numbers",sum)


#Question3
num=int(input("Enter the number:"))
rev=0
while num>0:
   digit=num%10
   rev=rev*10+digit
   num=num//10
   print("Reversed number:",rev)



#Question 3
num=int(input("Enter the number"))
reverse_num=0
while num>0:
    remainder=num%10
    reverse_num=reverse_num*10+remainder
    num=num//10
    print(reverse_num)


#Question 4
num=int(input("Enter the number"))
while num!=1:
    if(num%2==0):
        print(num, end="-->")
        temp=num//2
        print(temp)
    else:
        num=3*num+1
        # temp=odd/2
        print(1)

#Question 
maths=int(input("Enter the maths marks"))
physics=int(input("Enter the physics marks"))
chemistry=int(input("Enter the chemistry marks"))
hindi=int(input("Enter the hindi marks"))
urdu=int(input("Enter the urdu marks"))
if(maths>35 and physics>35 and chemistry>35 and hindi>35 and urdu>35):
    print("Pass")
    print("The marks of maths is:",maths)
    print("The marks of physics is:",physics)
    print("The marks of chemistry is:",chemistry)
    print("The marks of hindi is:",hindi)
    print("The marks of urdu is:",urdu)

elif(maths<35 and physics>35 and chemistry>35 and hindi>35 and urdu>35):
    print("Failed in maths")
    print("The marks of maths is:",maths)
    print("The marks of physics is:",physics)
    print("The marks of chemistry is:",chemistry)
    print("The marks of hindi is:",hindi)
    print("The marks of urdu is:",urdu)
elif(maths>35 and physics<35 and chemistry>35 and hindi>35 and urdu>35):
    print("Failed in physics")
    print("The marks of maths is:",maths)
    print("The marks of physics is:",physics)
    print("The marks of chemistry is:",chemistry)
    print("The marks of hindi is:",hindi)
    print("The marks of urdu is:",urdu)
elif(maths>35 and physics>35 and chemistry<35 and hindi>35 and urdu>35):
    print("you failed in chemistry")
    print("The marks of maths is:",maths)
    print("The marks of physics is:",physics)
    print("The marks of chemistry is:",chemistry)
    print("The marks of hindi is:",hindi)
    print("The marks of urdu is:",urdu)
elif(maths>35 and physics>35 and chemistry>35 and hindi<35 and urdu>35):
    print("Failed in hindi")
    print("The marks of maths is:",maths)
    print("The marks of physics is:",physics)
    print("The marks of chemistry is:",chemistry)
    print("The marks of hindi is:",hindi)
    print("The marks of urdu is:",urdu)
elif(maths>35 and physics>35 and chemistry>35 and hindi>35 and urdu<35):
    print("Failed in urdu")
    print("The marks of maths is:",maths)
    print("The marks of physics is:",physics)
    print("The marks of chemistry is:",chemistry)
    print("The marks of hindi is:",hindi)
    print("The marks of urdu is:",urdu)
elif(maths<35 and physics<35 and chemistry>35 and hindi>35 and urdu>35):
    print("Failed in maths and physics")
    print("The marks of maths is:",maths)
    print("The marks of physics is:",physics)
    print("The marks of chemistry is:",chemistry)
    print("The marks of hindi is:",hindi)
    print("The marks of urdu is:",urdu)
elif(maths<35 and physics>35 and chemistry<35 and hindi>35 and urdu>35):
    print("Failed in maths and chemistry")
    print("The marks of maths is:",maths)
    print("The marks of physics is:",physics)
    print("The marks of chemistry is:",chemistry)
    print("The marks of hindi is:",hindi)
    print("The marks of urdu is:",urdu)
elif(maths<35 and physics>35 and chemistry>35 and hindi<35 and urdu>35):
    print("You failed in maths and hindi")
    print("The marks of maths is:",maths)
    print("The marks of physics is:",physics)
    print("The marks of chemistry is:",chemistry)
    print("The marks of hindi is:",hindi)
    print("The marks of urdu is:",urdu)
elif(maths<35 and physics>35 and chemistry>35 and hindi>35 and urdu<35):
    print("Failed in maths and urdu")
    print("The marks of maths is:",maths)
    print("The marks of physics is:",physics)
    print("The marks of chemistry is:",chemistry)
    print("The marks of hindi is:",hindi)
    print("The marks of urdu is:",urdu)
elif(maths<35 and physics<35 and chemistry<35 and hindi>35 and urdu>35):
    print("Failed in physics and chemistry")
    print("The marks of maths is:",maths)
    print("The marks of physics is:",physics)
    print("The marks of chemistry is:",chemistry)
    print("The marks of hindi is:",hindi)
    print("The marks of urdu is:",urdu)
elif(maths<35 and physics<35 and chemistry>35 and hindi<35 and urdu>35):
    print("Failed in physics and hindi")
    print("The marks of maths is:",maths)
    print("The marks of physics is:",physics)
    print("The marks of chemistry is:",chemistry)
    print("The marks of hindi is:",hindi)
    print("The marks of urdu is:",urdu)
elif(maths<35 and physics<35 and chemistry>35 and hindi>35 and urdu<35):
    print("Failed in physics and urdu")
    print("The marks of maths is:",maths)
    print("The marks of physics is:",physics)
    print("The marks of chemistry is:",chemistry)
    print("The marks of hindi is:",hindi)
    print("The marks of urdu is:",urdu)
elif(maths<35 and physics>35 and chemistry<35 and hindi<35 and urdu>35):
    print("Failed in chemistry and hindi")
    print("The marks of maths is:",maths)
    print("The marks of physics is:",physics)
    print("The marks of chemistry is:",chemistry)
    print("The marks of hindi is:",hindi)
    print("The marks of urdu is:",urdu)
elif(maths>35 and physics>35 and chemistry>35 and hindi<35 and urdu<35):
    print("Failed in hindi,urdu")
    print("The marks of maths is:",maths)
    print("The marks of physics is:",physics)
    print("The marks of chemistry is:",chemistry)
    print("The marks of hindi is:",hindi)
    print("The marks of urdu is:",urdu)
elif(maths<35 and physics>35 and chemistry<35 and hindi>35 and urdu<35):
    print("Failed in chemistry and urdu")
    print("The marks of maths is:",maths)
    print("The marks of physics is:",physics)
    print("The marks of chemistry is:",chemistry)
    print("The marks of hindi is:",hindi)
    print("The marks of urdu is:",urdu)
elif(maths>35 and physics<35 and chemistry<35 and hindi>35 and urdu>35):
    print("Failed in maths,physics and chemistry")
    print("The marks of maths is:",maths)
    print("The marks of physics is:",physics)
    print("The marks of chemistry is:",chemistry)
    print("The marks of hindi is:",hindi)
    print("The marks of urdu is:",urdu)
elif(maths<35 and physics<35 and chemistry>35 and hindi<35 and urdu>35):
    print("Failed in maths,physics and hindi")
    print("The marks of maths is:",maths)
    print("The marks of physics is:",physics)
    print("The marks of chemistry is:",chemistry)
    print("The marks of hindi is:",hindi)
    print("The marks of urdu is:",urdu)
elif(maths<35 and physics<35 and chemistry>35 and hindi>35 and urdu<35):
    print("Failed in maths,physics and urdu")
    print("The marks of maths is:",maths)
    print("The marks of physics is:",physics)
    print("The marks of chemistry is:",chemistry)
    print("The marks of hindi is:",hindi)
    print("The marks of urdu is:",urdu)
elif(maths<35 and physics<35 and chemistry<35 and hindi<35 and urdu>35):
    print("Failed in physics,chemistry and hindi")
    print("The marks of maths is:",maths)
    print("The marks of physics is:",physics)
    print("The marks of chemistry is:",chemistry)
    print("The marks of hindi is:",hindi)
    print("The marks of urdu is:",urdu)
elif(maths<35 and physics<35 and chemistry<35 and hindi>35 and urdu<35):
    print("Failed in physics,chemistry and urdu")
    print("The marks of maths is:",maths)
    print("The marks of physics is:",physics)
    print("The marks of chemistry is:",chemistry)
    print("The marks of hindi is:",hindi)
    print("The marks of urdu is:",urdu)
elif(maths<35 and physics>35 and chemistry<35 and hindi<35 and urdu<35):
    print("Failed in chemistry,hindi and urdu")
    print("The marks of maths is:",maths)
    print("The marks of physics is:",physics)
    print("The marks of chemistry is:",chemistry)
    print("The marks of hindi is:",hindi)
    print("The marks of urdu is:",urdu)
elif(maths<35 and physics<35 and chemistry<35 and hindi<35 and urdu>35):
    print("Failed in maths,physics,chemistry and hindi")
    print("The marks of maths is:",maths)
    print("The marks of physics is:",physics)
    print("The marks of chemistry is:",chemistry)
    print("The marks of hindi is:",hindi)
    print("The marks of urdu is:",urdu)
elif(maths<35 and physics<35 and chemistry<35 and hindi>35 and urdu<35):
    print("Failed in maths,physics,chemistry and urdu")
    print("The marks of maths is:",maths)
    print("The marks of physics is:",physics)
    print("The marks of chemistry is:",chemistry)
    print("The marks of hindi is:",hindi)
    print("The marks of urdu is:",urdu)
elif(maths<35 and physics<35 and chemistry>35 and hindi<35 and urdu<35):
    print("Failed in maths,physics,hindi and urdu")
    print("The marks of maths is:",maths)
    print("The marks of physics is:",physics)
    print("The marks of chemistry is:",chemistry)
    print("The marks of hindi is:",hindi)
    print("The marks of urdu is:",urdu)
elif(maths<35 and physics>35 and chemistry<35 and hindi<35 and urdu<35):
    print("Failed in maths,chemistry,hindi,urdu")
    print("The marks of maths is:",maths)
    print("The marks of physics is:",physics)
    print("The marks of chemistry is:",chemistry)
    print("The marks of hindi is:",hindi)
    print("The marks of urdu is:",urdu)
elif(maths>35 and physics<35 and chemistry<35 and hindi<35 and urdu<35):
    print("Failed in physics,chemistry,hindi,urdu")
    print("The marks of maths is:",maths)
    print("The marks of physics is:",physics)
    print("The marks of chemistry is:",chemistry)
    print("The marks of hindi is:",hindi)
    print("The marks of urdu is:",urdu)
elif(maths<35 and physics<35 and chemistry<35 and hindi<35 and urdu<35):
    print("Failed in maths,physics,chemistry,hindi and urdu")
    print("The marks of maths is:",maths)
    print("The marks of physics is:",physics)
    print("The marks of chemistry is:",chemistry)
    print("The marks of hindi is:",hindi)
    print("The marks of urdu is:",urdu)
else:
    (maths<35 and physics<35 and chemistry<35 and hindi<35 and urdu<35)
    print("Failed")
    print("The marks of maths is:",maths)
    print("The marks of physics is:",physics)
    print("The marks of chemistry is:",chemistry)
    print("The marks of hindi is:",hindi)
    print("The marks of urdu is:",urdu)



#Armstrong
num=int(input("Enter the number"))
Number_of_digits=len(str(num))
temp=num
digit_sum=0
while temp>0:
    digit=temp%10
    print(digit)
    digit_sum=digit_sum+digit**Number_of_digits
    print(digit_sum)
    temp=temp//10
    print(temp)
if(num==digit_sum):
    print("The number is armstrong")
else:
    print("The number is not armstrong")



#Question6
secret_number=25
attempts=5
while attempts>0:
  guess=int(input("Guess the secret number"))
  if guess==secret_number:
     print("correct guess!!")
     break
  elif guess>secret_number:
     print("Too high")
  else:
    print("too low")
    attempts=attempts-1
  if attempts == 0:
     print("game over")


#Check whether the number is pallindrom or not
num=int(input("Enter the number"))
x=num
rev=0
while num>0:
    remainder=num%10
    rev=rev*10+remainder
    num=num//10
if (rev == x):
    print("Pallindrom")
else:
    print("Not pallindrom")



#Question1: Print a sequence of number 0 to 10
for i in range(0,11):
    print(i)


#Question2: Print the table using for loop
for i in range(1,11):
    print(5,"x",i,"=",5*i)

#Question3: Print sum of numbers between 1 to 20
sum=0
for i in range(1,21):
    sum=sum+i
print(sum)


#Question4:Write a program to display all the numbers from 1 to 20 on the same line 
for i in range(1,21):
    print(i,end=" ")


#Question5: Print all the numbers from 15 down to 1 in descending order using range function
for i in range(15,0,-1):
    print(i)

#Question6: Ask the user for a number and print its table 1 to 10
num=int(input("Enter the number:"))
for i in range(1,11):
    print(num,"x",i,"=",num*i)


#Question7: calculate and print the sum of all numbers from 1 to 100
sum=0
for i in range(1,101):
    sum=sum+i
print("Sum=",sum)


#Question8: Take a positive integer n from the user and find the sum of all numbers between 1 and n
n=int(input("Enter the positive integer:"))
sum=0
for i in range(1,n+1):
    if i%2!=0:
        sum=sum+i
        print("Sum of odd numbers=",sum)


#Question9: Print all the numbers between 1 and 100 that are divisible by both 3 and 5
for i in range(1,101):
    if i%3==0 and i%5==0:
        print(i)


#Question10:Ask the user for the non negative integer and computes its factorial (n!) using a for loop
n=int(input("Enter the non negative integer:"))
fact=1
for i in range(1,n+1):
    fact=fact*i
    print("Factorial =",fact)




#Question11: Check if the number is prime 
n=int(input("Enter a number:"))
if n>1:
    for i in range(2,n):
       if n%i==0:
        print("Not a prime number")
        break
       else:
        print("Prime number")
    else:
      print("Not a prime number")


#Question12: Calculate the sum of all digits in an integer
n=int(input("Enter an integer:"))
sum=0
for i in str(n):
  sum=sum+int(i)
  print("sum of given integer:",sum)


#Question13: Print numbers from 1 to 10 skipping multiple of 3
for i in range(1,11):
  if i%3==0:
    continue
  print(i)