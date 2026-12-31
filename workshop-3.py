# problem on pattern
# 
# 
# 
# def minmax(num:list):
#     max1=num[0]
#     min1=num[0]
#     for i in range(len(num)):
#         max1=max(max1,num[i])
#         min1=min(min1,num[i])
#     return max1,min1
# print(minmax([1,2,3,4,5]))

# def sec(num:list):
#     num.sort()
#     return num[-2]
# print(sec([1,2,5,4,3]))

# def dup(num:list):
#     result=[]
#     deict={}
#     for i in range(len(num)):
#         if num[i] not in deict:
#             result.append(num[i])
#             deict[num[i]]=1
#     return result
# print(dup([1,2,3,4,4]))

# def cou(num:list):
#     pos=0
#     neg=0
#     for i in (num):
#         if i<0:
#             neg+=1
#         else:
#             pos+=1
#     return pos,neg
# num=list(map(int,input().split()))
# print(cou(num))

# for i in range(0,3):
#     for j in range(0,3):
#         print(i+1,end=" ")
#     print()


# n=int(input("enter the number of row"))
# for i in range(1,n+1):
#     for j in range(1,n+1):
#         print(i,end=" ")
#     print()

# n=int(input("enter number of row"))
# for i in range(1,n+1):
#     for j in range(1,n+1):
#         print(chr(64+i),end=" ")
#     print()

# n=int(input("enter number of row"))
# for i in range(1,n+1):
#     for j in range(1,n+1):
#         print(chr(96+i),end=" ")
#     print()

# n=int(input("enter number of row"))
# for i in range(1,n+1):
#     for j in range(1,n+1):
#         print(n+1-j,end=" ")
#     print()


# n=int(input("enter number of row"))
# for i in range(1,n+1):
#     for j in range(1,n+1):
#         print("*",end=" ")
#     print()

# n=int(input("enter number of row"))
# for i in range(1,n+1):
#     for j in range(1,1+i):
#         print("*",end=" ")
#     print()

# n=int(input("enter number of row"))
# for i in range(1,n+1):
#     for j in range(1,n+2-i):
#         print(chr(65+n-i),end=" ")
#     print()

# n=int(input("enter number of row"))
# for i in range(1,n+1):
#     for j in range(1,n+2-i):
#         print("*",end=" ")
#     print()

# n=int(input("enter number of row"))  improtant problem of triangle pratten
# for i in range(1,n+1):
#     print(" "*(n-i),end=" ")
#     for j in range(1,i+1):
#         print(i,end=" ")
#     print()

# inheritance

# class college:  parent class
#     def collegename(self):  member function of college
#         print("sipna")
# class student(college):  child class
    
#     def studentinfo(self): member function
#         print("name:om patil")
#         print("branch:IT")
# obj=student()
# obj.collegename()
# obj.studentinfo()

# def dup(num: list):
#     dict1 = {}
#     result = []

#     for i in num:
#         if i in dict1:
#             dict1[i] += 1
#         else:
#             dict1[i] = 1

#     for i in dict1:
#         if dict1[i] > 1:
#             result.append(i)

#     return result

# print(dup([1, 2, 3, 44, 44, 3]))      

# multilevel inheritance
# class college:
#     def collegename(self):
#         print("sipna")
# class studentinfo(college):
#     def studentname(self):
#         print("ompatil")
# class subj(studentinfo):
#     def subinfo(self):
#         print("sub name:cao")
# obj=subj()
# obj.collegename()
# obj.studentname()
# obj.subinfo()


# class subjectmarks:

#     math=int(input("enter paper marks of math"))
#     cao=int(input("enter marks of cao"))
#     java=int(input("enter marks of java"))
#     python=int(input("enter marks of python"))
# class practical:
#     practical1=int(input("enter marks of practical"))
# class result(subjectmarks,practical):
#     def total(self):

#         if self.math>40 and self.java>40 and self.cao>40 and self.python>40 and self.practical1>40:
#             print("pass")
#         else:
#             print("fail")
# obj=result()
# obj.total()

# class a:
#     def add(self):
#         print("a")
# class b:
#     def add(self):
#         print("b")
# class c(a,b):
#     def sub(self):
#         print("c")
# obj=c()
# obj.add()

# def func(n,num:list):
#     sum1=0
  
#     for i in range(len(num)-1):
#         sum1+= abs(num[i+1]-num[i])
#     return sum1
# print(func(5,[10,11,7,12,14]))

# import datetime
# date=datetime.datetime.now()
# print("it's now:{:%d/%m/%Y %H:%M:%S}".format(date))


# val=[1,2,33,4,5,6,7,78,7,5]
# print(val.index(2))
# print(val.index(5))
# print(val.index(4))
# print(val.index(1))

# s=[i*i for i in range(1,11)]
# print(s)
# v=[2**i for i in range(1,11)]
# print(v)

# squ={x:x*x for x in range(1,6)}  dictorinary comperihension 
# print(squ)   

# a,b=[int(x) for x in input("enter two value:").split()]
# print("product",a*b)

#replacing a string with another string
#s.replace(oldstring,newstring)
#newstring
# s=""
# s1=s.replace("diffcult","easy")
# print(s1)
# #all occurance will be replaced
# s="aaabbababbabbaaa"
# s1=s.replace("a","b")
# print(s1)
