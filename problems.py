# a=[1,2,3,0,5,0,6]

# for i in a:
#     if i==0:
#         a.remove(i)
#         a.append(i)

# print(a)


# a=[1,2,3]
# b=[2,3,4]
# c=[3,4,5]
# d=[]
# for i in a:
#     if i in c and i in b:
#         if i not in d:
#             d.append(i)  
      

# print(d)

# a=[1,1,0,1,1,1,0,1,1,1,1]
# count=0
# for i in a:
#     if i==1 and i+1==1:
#         count+=1
#         i+=2
# print(count)

# a=[1,2,3,4]
# mul=1
# b=[]
# for i in a:
#     mul=mul*i
# for j in a:
#     b.append(mul//j)
# print(b)

# a=[1,2,3,4,5,6]
# k=2
# i=0
# while i<k:
#     x=a.pop(i)
#     a.insert(0,x)
#     i+=1
# print(a)
# a=[1,2,3,4,5,6,7]
# a[::2]=10,20,30,40
# print(a)
# a[1:8:2] it means starting point,ending point and increment or dec
 
# a=[1,2,3,4,5,6]
# print(a[3:0:-1])

# def func(value,values):
#     var=1
#     values[0]=44
# t=3
# v=[1,2,3]
# func(t,v)
# print(t,v[0])


# arr=[[1,2,3,4],
#      [4,5,6,7],
#      [5,6,1,2]]
# for i in range(0,3):
#     print(arr[i].pop())
# it will only use simple itreation for multiple dime list 

# def f(i,value=[]): we have used default list 
#     value.append(i)
#     print(value)
# f(1)
# f(2)
# f(4)

# a=[1,23,45,6,7,9]
# for i in range(1,6):
#     a[i-1]=a[i]
# for i in range(0,6):
# #     print(a[i],end="")

# a={(1,2):1,(2,3):2,(4,5):3}
# print(a[4,5])

# a={'a':1,'b':2,'c':3}
# print(a['a']) at a time two key value are not accessible

# fruit={}
# def func(index):
#     if index in fruit:
#         fruit[index]+=1
#     else:
#         fruit[index]=1
# func("apple")
# func("banana")
# func("Apple")
# print(len(fruit))


# arr={}
# arr[1]=1
# arr['1']=2
# arr[1.1]=4
# sum=0
# for k in arr:
#     sum+=arr[k]
# print(sum)


# my_dict={}
# my_dict[(1,2,3)]=8
# my_dict[(2,4,5)]=10
# my_dict[(4,5,6)]=12
# sum=0
# for i in my_dict:
#     sum+=my_dict[i]
# print(sum)
# print(my_dict)

# dict={'c':97,'a':98,'b':96}
# for _ in sorted(dict):
#     print(dict[_])

# var=2.3
# op=34
# m="om"
# print(id(var))
# print(id(op))
# print(id(m))  id function is used for address

# math=30
# eng=30
# py=30
# print(id(math))
# print(id(eng))

# print(int(3.14))
# print(int(True))
# print(int(10+5j))
# print(int("3.44"))

# print(float(4.22))
# print(float("4"))

# print(complex(3))
# print(complex(12.3))
# print(complex(True))
# print(complex(False))
# print(complex("4"))
# print(complex(5,-3))
# print(complex(True,False))
# print(bool())

# rstrip----->to romve space at right hand side
# lstrip----->to remove space at left at left hand side
# strip------>to remove space at both side
progra=input("enter your programming name")
pname=progra.strip()
if pname=="python":
    print(pname)
elif pname=="java":
    print(pname)
else:
    print("wrong programming lang")
