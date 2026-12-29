# class NewClass:
#     def __init__(self):
#         print("constructor always run first")
#     def show(self):
#         print("welcome to class")
# obj=NewClass()
# obj.show()
# obj=NewClass()

# class HOD:
#     def __init__(self,name,mobile,email):
#         self.name=name
#         self.mobile=mobile
#         self.email=email
#     def show(self):
#         print("name",self.name)
#         print("maobile",self.mobile)
#         print("email",self.email)
# obj=HOD("om",938827793,"ompatil")
# obj.show()


# class new:
#     def __init__(self):
#         self.a=10
# obj1=new()
# obj2=new()
# obj3=new()
# obj2.a=20
# print(obj1.a)
# print(obj2.a)
# print(obj3.a)

# class new:
#     a=10
#     def __init__(self):
#         self.name="om"
# obj1=new()
# obj2=new()
# new.a=50
# print(obj1.a)

# class sipna:
#     college_name="hdb"
#     def __init__(self):
#         self.studentname="om"
# pr=sipna()
# ac=sipna()
# hod=sipna()
# print(pr.college_name,pr.studentname)
# print(ac.college_name,ac.studentname)
# hod.studentname="shiva"
# sipna.college_name="amt"
# print(hod.college_name,hod.studentname)
# print(pr.studentname,pr.college_name)
# print(ac.college_name,ac.studentname)



# class student:
#     @staticmethod
#     def getpersonal(firstname,lastname):
#         print("your personal detail",firstname,lastname)

#     @staticmethod
#     def contact(mob,roll):
#         print("your contact detail=",mob,roll)
# student.getpersonal("om","patil")
# student.contact(9388828,90)


# class student:
#     def __init__(self):
#         self.s_name="pershant" declaring a instance var inside method
#         self.s_roll=30
#     def getdata(self):
#         self.s_mb=288399200  declaring instance variable inside method
# obj=student()
# obj.getdata()
# del obj.s_mb
# obj.s_branch="cs"  add instance variable by using object
# print(obj.__dict__)


# def arithematic(val1:int,val2:int):
#     add=val1+val2
#     sub=val1-val2
#     mul=val1*val2
#     div=val1/val2
#     return add,sub,mul,div

# val=int(input("enter val1"))
# val2=int(input("enter val2"))
# # print(arithematic(val,val2))
# result=arithematic(val,val2)
# print(result)

# # positional argument
# def info(firstname,lastname): 
#     pass

# info("om","patil")    
# # here the left value assign to firstname and right value assign to lastname

# keyword
# def info(first,last):
#     print(first)
#     print(last)
# first="om"
# last="patil"
# info(first,last)

# default aurgment
# def city(city="nagpur"):
#     print(city)
# city('nakish')
# city()

# variable lenght aurgment
# def city(*name):
#     print(name)
# city('pune','amt','anj','nakish','akola')

# a=str(input("enter a day"))
# result=a.lower()
# weekend=["sunday","satruday"]
# if result in weekend:
#     print("a is weekend")
# else:
#     print("a is working day")

# amount=int(input("enter amount"))
# print("100 notes=",amount//100)
# print("50 notes=",(amount%100)//50)
# print("20 notes",((amount%100)%50)//20)
# print("10 notes=",(((amount%100)%50)%20)//10)
# print("5 notes=",((((amount%100)%50)%20)%10)//5)
# print("2 coins =", amount // 2)
# amount = amount % 2

# print("1 coin =", amount // 1)

s="Python is Programming Language "
print(s.lower())
print(s.upper())
print(s.swapcase())
print(s.title())
print(s.capitalize())