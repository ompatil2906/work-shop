# name="ompatil"
# print(name[:])
# print(name[1:])
# print(name[:-1])
# print(name[0:6:2])
# print(name[:5])
# print(name[-2])

# name="ompaool"
# newname=""
# for i in name:
#     if i not in newname:
#         newname+=1
# print(newname)

# name="oppo"
# reverse=""
# n=len(name)
# for i in range(n-1,-1,-1):
#     reverse+=name[i]

# if reverse==name:
#     print("give string is palidrome")
# else:
#     print("string is not palidrome")

# name="oppo"
# if name==name[::-1]:
#     print("string is palidrome")
# else:
#     print("not palidrome")

# name="OOoo"
# result=name.lower()
# ovul=0
# const=0
# for i in result:
#     if i=="a" or i=="e" or i=="i" or i=="o" or i=="u":
#         ovul+=1
#     else:
#         const+=1
# print(ovul,const)

# v=['a','e','i','o','u']
# w=input("enter string")
# found=[]
# for i in w:
#     if i in v:
#         if i not in found:
#             found .append(i)
# print(found)
# print(len(found))

# a=input()

# count=0
# c=['!','@','#','$','%','&','_']
# for i in a:
#     if i in c:
#         count+=1
# print(count)


# keyword
# def info(first,last):
#     print(first)
#     print(last)
# first="om"
# last="patil"
# info(first,last)

# default aurgment
def city(city="nagpur"):
    print(city)
city('nakish')
city()
