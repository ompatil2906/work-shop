# in python method overloading is not possible 
# because of "missing positional aurgument"

# class arithematic:
#     def add(self,a):
#         print(a)
#     def add(self,a,b):
#         print(a+b)
#     def add(self,a,b,c):
#         print(a+b+c)
# obj=arithematic()
# obj.add(10)
# obj.add(10,20)
# obj.add(10,20,30)

# in python constructor ocerloading is not possible 
# if we define multiple constructor then the last constructor will be execute
# eg
# class arith:
#     def __init__(self):
#         print("there is no aurg")
#     def __init__(self,a):
#         print("passing no aurg")
#     def __init__(self,a,b):
#         print("passing 2 aurg")
# obj=arith()
# obj1=arith(10)
# obj2=arith(10,20)

# class deposit:
#     def __init__(self,cash):
#         self.cash=cash
#     def __add__(self,other):
#         return self.cash+other.cash
# d1=deposit(1000)
# d2=deposit(2000)
# print(d1+d2)

# print('subject marks:')
# phy=40
# math=90
# chem=70
# print("phy={} math={} chem={}".format(phy,math,chem))
# print("phy={0} math={1} chem={2}".format(phy,math,chem))
# print("phy={x} math={y} chem={z}".format(x=phy,y=math,z=chem))
# total=phy+math+chem
# print("totalmarks",f"{total}")
# print("roll no","7".zfill(6))

# n=int(input())
# k=int(input())
# arr=list(map(int,input().split()))
# count=0
# for i in range(n):
#     for j in range(i+1,n):
#         if abs(arr[j]-arr[i])==k:
#             count+=1
# print(count)
    
# class rbi:
#     def homeloan(self):
#         print("home loan rate of interest=5.7")
#     def carloan(self):
#         print("reate of interest=6.3")
# class sbi(rbi):
#     def homeloan(self):
#         print("reate of interest=10.9")
# obj=sbi()
# obj.homeloan()
# obj.carloan()


# class rbi:
#     def homeloan(self):
#         print("home loan rate of interest=5.7")
#     def carloan(self):
#         print("reate of interest=6.3")
# class sbi(rbi):
#     def homeloan(self):
#         print("reate of interest=10.9")
#         super().homeloan()  #from super method we can access parent class method in child class
# obj=sbi()
# obj.homeloan()
# obj.carloan()

#constructor overriding 
# class father:
#     def __init__(self):
#         print("i am ready to go")

# class son(father):
#     def __init__(self):
#         print("i am not coming")
#         super().__init__()  #here we use super method for calling parent class method
# obj=son()


# for i in range(1,6):
#     for j in range(5,0,-1):
#         if i==3 and j==3:
#             continue
#         print(i, " ",j)



# inside ZIP function we can use multiple range function

# for i,j in zip(range(1,6),range(5,0,-1)):
#     if i==3 and j==3:
#         continue
#     print(i," ",j)


# ABSTRACTION
# from abc import ABC, abstractmethod
# class help4code(ABC):
#     @abstractmethod # decorator
#     def tranning(self):
#         pass
#     def plac(self):
#         pass
# class ashish(help4code):
#     def tranning(self):
#         print("java")
#     def plac(self):
#         print("java fullstack")
# class prashant(help4code):
#     def tranning(self):
#         print("python")
#     def plac(self):
#         print("python backend")
# class om(help4code):
#     def tranning(self):
#         print("djngo")
#     def plac(self):
#         print("backend")

# obj1=ashish()
# obj2=om()
# obj1.tranning()
# obj1.plac()
# obj2.tranning()
# obj2.plac()

# s="Python is programming language" 
# n=len(s)
# i=0
# while i<n:
#     print(s[i],end=" ")
#     i+=1
# print("backward direction")
# i=-1
# while i>=-n:
#     print(s[i],end=" ")
#     i-=1

# write a program to accept student namr ande marks from keyboard and create a dictorinary . also display student marks by taking 
# student name as input

# n=int(input("Enter the number of student :"))
# d={}
# for i in range(n):
#     name=input("enter student nmae")
#     marks=input("enter marks")
#     d[name]=marks
# while True:
#     name=input("enter student name to get marks")
#     marks=d.get(name,-1)
#     if marks==-1:
#         print("student not found")
#     else:
#         print("marks of ",name,"are",marks)
#     option=input("do you want to fond out another student marks[yes|no]")
#     if option=="no":
#         break
# print("thanks for using our application")

# s=input("enter string")
# i=0
# print("character at even position")
# while i<len(s):
#     print(s[i],end=",")
#     i+=2
# print()
# print("character at odd position")
# i=1
# while i<len(s):
#     print(s[i],end=",")
#     i+=1

# a=[[1,2,3,4],[4,5,6,3],[44,55,332,21]]
# newlist=[]
# for i in range(3):
#     j=0
#     max=a[i][j]
#     for j in range(4):
#         c_max=a[i][j]
#         if max<c_max:
#             max=c_max
#     newlist.append(max)
# print(newlist)


import sys
def add():
    v1=int(input("enter 1 value"))
    v2=int(input("enter 2 value"))
    print("Add",v1+v2)
def sub():
    v1=int(input("enter 1 value"))
    v2=int(input("enter 2 value"))
    print("sub",v1-v2)
def mul():
    v1=int(input("enter 1 value"))
    v2=int(input("enter 2 value"))
    print("mul",v1*v2)
def div():
    v1=int(input("enter 1 value"))
    v2=int(input("enter 2 value"))
    print("div",v1/v2)

while True:
    print("1.addition")
    print("2.substraction")
    print("3.mult")
    print("4.div")
    print("5.exit")
    choise=int(input("enter your choise"))
    if choise==1:
        add()
    elif choise==2:
        sub()
    elif choise==3:
        mul()
    elif choise==4:
        div()
    else:
        sys.exit()
        

