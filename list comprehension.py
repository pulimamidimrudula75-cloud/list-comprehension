#list comprehension
a=["codegnan","python","cource"]
'''b=str(a)
print(b.upper())


for i in a:
    print(i.upper(),end=" ")

#syntax
#a=[expr for var in collection/range]
a=[i.upper() for i in a]
print(a)'''


#task
'''a=[2,3,4,5,6,8,12,13]
#op:[4,9,16,25,36,64,144,169]
b=[i*i for i a]
b=[i**2 for i in a]
b=[pow(1,2) for i in a]
print(b)


a=["vij","hyd","vzg"]
b=[i.title()for i in a]
print(b)


a=[i for i in range(0,16):
    print(a)'''


'''a=[i for i in range(16)if i%2==0]
print(a)

a=[i*i for i in range(16) if 1%2==0]
print(a)'''


'''fruits=["banana","apple","kiwi","dragan","berry","mango","apple"]
b=[i for i in fruits if "a" in i]
print(b)

a=[i*i if i%2==0 else i*5 for i in range(21)]
print(a)'''


'''a=[1,2,3,4,5]
b=[5,4,3,2,1]
#op[6,6,6,6,6]
c=[a[i]+b[i] for i in range(len(a))]
print(c)'''


#function 

'''a=10
b=20
print("the sum is",a+b)
print("the diff is",a-b)
print("the product is",a*b)
a=1000
b=2000
print("the sum is",a+b)
print("the diff is",a-b)
print("the product is",a*b)


def c(a,b):
    print("the sum is",a+b)
    print("the diff is",a-b)
    print("the product is",a*b)
c(10,20)
c(100,200)
c(1000,2000)'''

'''def c(a,b):
    print("the int div is",a//b)
    print("the mod is",a%b)
    print("the powis",a**b)
c(10,20)
c(80,90)'''

'''def add(a,b):
    print(a+b)
add(4,5)

def add():
    a=int(input("a value"))
    b=int(input("b value"))
    print(a+b)
add()'''


#task

def fullname():
    fname=input("first name")
    lname=input("last name")
    print((fname+" "+lname).title())
fullname()























