#modules

#diff btw module ,library,package
#module-> a module in python is a single python file it consists python code
#    ---> it typically consists of functions, classes and atributes and variables that can be used in other python scripts or programes
#    ---> examples of modules include math.py,random.py or mymodule.py

#package-> a package in python is a directory containing one or more python modules and an __init__.py file
#     ---> the __init__.py file can be empty or contain initialization code for the package
#     ---> examples of package include numpy ,pandas or django

#library-> library consists of multiple modules and packages ,organized to serve a particular purpose or domain
#      --> examples of librarys such as request,numpy,pandas,and matplotlib

#Note-> every python file is a module and import is a keyword and every file is saved internally with variable name as __main___

'''def greetings(name):
    print('welcome',name)'''

'''a=int(input())
b=int(input())
print(a+b)'''

'''details={'id':[1,2,3],'names':['x','y','z'],'marks':[70,80,90]}'''


'''if __name__=='__main__':
    a=[10,20,30,40]
    a.append('code')
    print(a)
    a.extend('code')
    print(a)'''

'''def fun():
    if __name__=='__main__':
        print('this program is run as script')
    else:
        print('this program is run as module')
fun()'''

#math module
'''import math
print(math.pi)
print(math.pi*3)
print(math.sqrt(2))
print(math.pow(2,2))
print(math.log(10))
print(math.sin(30))
print(math.cos(60))
print(math.tan(45))
print(math.ceil(.1))
print(math.floor(.9))
print(math.factorial(7))'''

'''from math import pi,sqrt,log
print(pi)
print(sqrt(3))
print(log(20))'''

#sys module
'''import sys
print(sys.path)
for i in sys.path:
    print(i)

print(sys.version)'''

#os module
'''import os
print(os.path)
print(os.getcwd())
print(os.listdir())
print(os.mkdir('june 24'))
print(os.chdir('C:\\Users\\gopis\\OneDrive\\Documents'))
print(os.listdir())'''

#random module
#to generate random number in python,randing function isusedthis function is defining random module
#python defines set of functions that are used to generate or manipulate random numbers to the random modules

'''import random
a=random.sample(range(0,9),6)
print(a)'''

#randint()
'''import random
a=random.randint(0,100)
print(a)'''

#choice()
'''import random
a=[10,20,30,40,50]
b=random.choice(a)
print(b)'''

'''import random
while 1:
    input('enter the roll of dice')
    a=random.randint(1,6)
    print(a)
    op=input('roll again ?(y/n)')
    if op=='y':
        continue
    elif op=='n':
        break
    else:
        print('invalid option')'''


#calendar module
'''import calendar
yr=2026
mon=6
print(calendar.month(yr,mon))'''

'''import calendar
yr=2026
print(calendar.calendar(yr))'''

'''import calendar
year=int(input())
month=int(input())
print(calendar.month(year,month))'''

#date & time
''''from datetime import date
a=date.today()
print(a)'''

'''import datetime
a=datetime.datetime.now()
print(a)'''

'''import time
a=time.time()
print(a)'''


'''import time
a=time.time()
print(a)
b=time.localtime(a)
print(b)
print(f"today date is:{b.tm_mday}-{b.tm_mon}-{b.tm_year}")
print(f"today time is:{b.tm_hour}-{b.tm_min}-{b.tm_sec}")'''


import random,time
for i in range(10):
    a=random.randint(10,99)
    print(a)
    time.sleep(2)

