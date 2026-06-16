#a=10
#b=0
'''try:
    print(a)
except:
    print("zero error")
finally:
    print("heyyy")'''

try:
    num= int(input("enter the number: "))
    print(10/num)
except ZeroDivisionError:
    print("dont divide by zero")
finally:
    print("type nnumber only")
    