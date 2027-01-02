# 5.#stack using list
# class stack:
#     def __init__(self,data):
#         self.size=data
#         self.mylist=[]
#     def isFull(self):
#         if self.size==len(self.mylist):
#             return True
#         else:
#             return False
#     def isEmpty(self):
#         if len(self.mylist)==0:
#             return True
#         else:
#             return False
#     def push(self,value):
#         if self.isFull():
#             print("stack is full")
#         else:
#             self.mylist.append(value)
#     def pop(self):
#         if self.isEmpty():
#             print("stack is empty")
#         else:
#             self.mylist.pop()
#     def display(self):
#         if self.isEmpty():
#             print("stack is empty")
#         else:
#             print(self.mylist)
#     def peek(self):
#         if self.isEmpty():
#             print("stack is empty")
#         else:
#             print("top element",self.mylist[-1])
#     def deletestack(self):
#         if self.isEmpty():
#             print("stack is empty")
#         else:
#             print(self.mylist.clear())

    

# size=int(input("enter size of stack"))
# obj=stack(size)
# while True:
#     print("1.push")
#     print("2.pop")
#     print("3.peek")
#     print("4.isEmpty")
#     print("5.isFull")
#     print("6.Delete Stack")
#     print("7.display")
#     print("8.Exit")
#     choise=int(input("enter your choise"))
#     if choise==1:
#         value=int(input("enter value in stack"))
#         obj.push(value)
#     elif choise==3:
#         obj.peek()
#     elif choise==2:
#         obj.pop()
#     elif choise==4:
#         print(obj.isEmpty())
#     elif choise==5:
#         print(obj.isFull())
#     elif choise==6:
#         obj.deletestack()

#     elif choise==7:
#         obj.display()

# # time complexity of all function is o(1) and space complexity is o(1)

# def func(n):
#     n=str(n)
#     result=[]
#     dup=[]
#     count=0
#     for i in n:
#         if i in result:
#             if i not in dup:
#                 count+=1
#                 dup.append(i)
            
            
#         else:
#             result.append(i)

#     return count
# print(func(233344))


# import sys

# class CRUD:  
# 	def __init__(self):
# 		print("Student Management System")
# 		self.studentID=[]
# 		self.studentName=[]
# 		self.studentRollNo=[]
# 		self.studentCity=[] 
	
# 	def addStudent(self):
# 		self.studentID.append(input("Enter student ID: "))
# 		self.studentRollNo.append(input("Enter student Roll No: "))
# 		self.studentName.append(input("Enter student Name: "))
# 		self.studentCity.append(input("Enter student City: "))

# 	def showStudent(self):
# 		print("Student details are: \n")
# 		print("StudentID\tStudentRollNo\tStudentName\tStudentCity")		
# 		for x in range(60):
# 			print("-",end="")
# 		print()
# 		for i in range(len(self.studentID)):
# 			print(self.studentID[i],"\t\t",self.studentRollNo[i],"\t\t",self.studentName[i],"\t\t",self.studentCity[i])
			

# 	def updateStudent(self):
# 		newstudentID=input("Enter student ID: ")
# 		for i in range(len(self.studentID)):
# 			if newstudentID==self.studentID[i]:
# 				print("Matched Student Data Are: ")
# 				print("1 Student Roll No: ",self.studentRollNo[i],"\n2 Student Name: ",self.studentName[i],"\n3 Student City: ",self.studentCity[i],"\n4: Don't Want to Update")
# 				ch=int(input("Select Above Option To Update: "))
# 				if ch==1:
# 					self.studentRollNo.insert(i,input("Enter student Roll No: "))
# 				elif ch==2:
# 					self.studentName.insert(i,input("Enter student Name: "))
# 				elif ch==3:
# 					self.studentCity.insert(i,input("Enter student City: "))
# 				elif ch==4:
# 					pass
# 				print("Data updated...")	

# 	def deleteStudent(self):
# 		newstudentID=input("Enter student ID: ")
# 		k=0
# 		for i in self.studentID:
# 			if newstudentID==i:
# 				print("Matched Student Data Are: \n")
# 				print("1 Student Roll No: ",self.studentRollNo[k],"\n2 Student Name: ",self.studentName[k],"\n3 Student City: ",self.studentCity[k],"\n4: Don't Want to Update\n")
# 				ch=input("Do you really want to delete this record:(y/n) ")
# 				if ch=="y" or ch=="Y":
# 					del self.studentID[k]
# 					del self.studentRollNo[k]
# 					del self.studentCity[k]
# 					del self.studentName[k]
# 				else:
# 					pass
# 			k=k+1

# 	def start(self):
# 		while True:
# 			print("\n1. Add Student")
# 			print("2. Show Student")
# 			print("3. Update Student")
# 			print("4. Delete Student")
# 			print("5. Exit")
# 			ch=int(input("Select any choice"))
# 			if ch==1:
# 				self.addStudent()
# 			elif ch==2:
# 				self.showStudent()
# 			elif ch==3:
# 				self.updateStudent()
# 			elif ch==4:
# 				self.deleteStudent()
# 			elif ch==5:
# 				sys.exit()
# 			else:
# 				print("please select correct choice..!\n")

# if __name__ == '__main__':
# 	obj=CRUD()
# 	obj.start()

# class base:
#     def __init__(self):
#         print("parent calss constructor calld")
#         self.a="parshant"#public data member
#         self.__c="ashish"#private memeber
#     #creating chid class
# class derived(base):
        
#     def __init__(self):
#         base.__init__(self)
#         # print("calling private member of base class")
#         # print(self.a)
#         # print(self.__c)
# # obj1=derived()
# # print(obj1.a)
# # print(obj1.__c)
# obj2=base()
# print(obj2.a)#accessible
# print(obj2.__c)#not accessible

# class rbi:
#     def publicpolicy(self):
#         print("check the public policy of rbi")
#     def __privatepolice(self):
#         print("there is some private policy which is not accessible for public")
# class sbi(rbi):
#     def __init__(self):
#         rbi.__init__(self)
#     def callingpublicMethod(self):
#         print("\nInside chid ")
#         self.publicpolicy()
#     def callingprivatemethod(self):
#         self.__privatepolice()
# obj=sbi()
# obj.callingpublicMethod()
# obj.callingprivatemethod()
# obj.publicpolicy()
# obj.__privatepolice()
# obj2=rbi()
# obj2.publicpolicy()
# obj2.__privatepolice()

# a=int(input("enter value of a:"))
# b=int(input("enter value b"))
# try:
#     print(a/b)
# except:
#     print("can't divide by zero")

# a=int(input())
# b=int(input())
# try:
#     print(a/b)
# except ZeroDivisionError as ze:
#     print("can't divide by zero")
#     print(ze)

# try:
#     a=int(input())
#     b=int(input())
#     print(a/b)
# except ZeroDivisionError:
#     print("can't divide by zero")
# except ValueError as ve:
#     print("please enter only integer value")

# try:
#     a=int(input())
#     b=int(input())
#     print(a/b)

# except (ValueError,ZeroDivisionError):
#     print("please enter only integer value . can't divide by zero")

# try:
#     a=int(input())
#     b=int(input())
#     print(a/b)

# except (ValueError,ZeroDivisionError):
#     print("please enter only integer value . can't divide by zero")
# except:
#     print("if you are geeting other error then wait for some time")

# try:

#     a=int(input())
#     b=int(input())
#     try:
#         print(a/b)
#     except:
#         print("can't divide by zero")
# except:
#     print("enter only integer value")
# finally:
#     print("i always execute")

#python logging levels
import logging
logging.basicConfig(filename="newfile.txt",level=logging.DEBUG)
logging.debug("this indicate the debugging information")
logging.info("this indicate the improtant information")
logging.error("this indicate the error information")
logging.warning("this indicate yhe warning info")
logging.critical("this indicate for critical error")